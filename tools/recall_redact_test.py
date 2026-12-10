"""Synthetic checks for Recall. Run with python -B tools/recall_redact_test.py."""

import base64
from contextlib import closing, nullcontext, redirect_stdout
from datetime import date, datetime
import io
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import recall


MASK = "[REDACTED]"
SEED_WORDS = ("alpha beta gamma delta echo foxtrot golf hotel india juliet kilo lima "
              "mango nectar onion plum quartz radish silver tomato violet walnut yam zebra").split()


class RedactionTests(unittest.TestCase):
    def check_cases(self, cases, *, strict=False):
        for value, expected in cases:
            with self.subTest(value=value, strict=strict):
                result = recall.redact(value, strict=strict)
                self.assertEqual(result, expected)
                self.assertEqual(recall.redact(result, strict=strict), result)

    def check_both_modes(self, cases):
        for strict in (False, True):
            self.check_cases(cases, strict=strict)

    def test_ssn_labels_and_masked(self):
        mask = '[REDACTED]'
        self.check_cases([(f'{label} {number}', f'{label} {mask}') for label, number in (
            ('SS#', '123456789'), ('Soc Sec No', '123456789'), ('Soc Sec No:', '123 45 6789'),
            ('my number is', '123456789'), ('EIN:', '123456789'), ('ITIN:', '123456789'),
            ('Tax ID:', '123456789'), ('Taxpayer ID:', '123456789'),
        )] + [('ssn 123456789 12:47', f'ssn {mask}:47'), ('see 12 123 45 6789', f'see 12 {mask}')]
                         + [(value, mask) for value in ('123 45 6789', '123-45-6789', '***-**-1234',
                                          'XXX-XX-6789', 'last 4 6789', 'last four: 6789')])

    def test_strict_ssn_noise_and_image_context(self):
        mask = '[REDACTED]'
        labels = ('SSN:', 'SSN', 'SSN', 'SSN', 'SSN', 'SSN', 'social security number', 'SSN', 'SSN')
        numbers = ('l23-45-6789', 'O23-45-6789', '123-4S-6789', '123 - 45 - 6789',
                   '123-45-\n6789', '123\n45\n6789', '1 2 3 4 5 6 7 8 9', '12З-45-6789',
                   '1 2 З 4 S 6 7 B 9')
        self.check_cases([(f'{label}{sep}{number}', f'{label}{sep}{mask}')
                          for label, sep, number in zip(labels, [' ', ' ', ' ', ' ', ' ', '\n', ' ', ' ', ' '], numbers)]
                         + [(value, mask) for value in ('123456789', '123 45 6789', '1\u200b23-45-6789',
                                                        '1\u200f23-45-67\ufeff89')], strict=True)
        for prefix in ('Social Security card ... number' + ' ' * 60, 'ssn ' + 'a' * 70 + '\n',
                       'routing details\n', 'cvv field\n'):
            self.check_cases([(prefix + '123456789; 8765 4321', prefix + mask + '; ' + mask)], strict=True)
        self.check_cases([('pin instructions\n123456789; 8765 4321', f'pin instructions\n{mask}; {mask}')], strict=True)

    def test_cards_and_adjacent_fields(self):
        mask = '[REDACTED]'
        cards = ('4111 1111\n1111 1111', '4111 1111 1111 111l', '4111 11l1 1111 1111',
                 '4111 1111 1111 llll', '4111 1111 1111 1112', '1234-5678-9012-3456',
                 '4111 1111 1111 1111 1111', '1234 567890 12345', '1234567890123')
        self.check_cases([(card, mask) for card in cards], strict=True)
        self.check_cases([(cards[5], cards[5]), (cards[6], mask)])
        for strict in (True, False):
            self.check_cases([('4111 1111 1111 1111 CVV: 123 exp 09/28',
                               f'{mask} CVV: {mask} exp {mask}'), ('CVC 1234 CID: 123', f'CVC {mask} CID: {mask}'),
                              ('4111 1111 1111 1111 exp date: 09 28', f'{mask} {mask}')], strict=strict)

    def test_bank_password_and_keys(self):
        mask = '[REDACTED]'
        cases = [('routing 021000021 account 123456789012', f'routing {mask} account {mask}')]
        cases.extend((f'{label}{value}', f'{label}{mask}') for label, value in (
            ('Routing number: ', '0210 00021'), ('ABA ', '021000021'), ('Account number ', '000123456789'),
            ('acct# ', '12345678'), ('Account: ', '1234 5678 9012'), ('IBAN ', '12345678901234567890'),
            ('password: ', 'hunter2'), ('Password: ', 'Tr0ub4dor&3'), ('my password is ', 'hunter2'),
            ('pw: ', 'hunter2'), ('pass=', 'abc123'), ('passcode: ', '123456'), ('PIN: ', '4821'),
            ('passwd: ', 'demo1'), ('pwd: ', 'demo2'), ('passphrase is ', 'demo3'),
            ('api_key=', 'abc'), ('secret: ', 'abc'), ('token: ', 'abc'),
        ))
        keys = ('eyJhbGciOi...eyJzdWIi...SflKxw...', 'Bearer abcdefghijklmnop',
                'AIzaSyA1234567890abcdefghijklmnopqrstuv', 'SG.abc.def', 'rk_live_demo', 'pk_live_demo',
                'sk_test_demo', 'Pk_TEST_demo', 'Sk-demo123', 'sk-ant-demo123', 'ghp_demo123',
                'github_pat_demo123', 'xai-demo123', 'AKIA' + 'A1' * 8, 'sbp_' + 'a1' * 20,
                'sb_secret_demo123', 'a1' * 20, 'a1' * 32,
                '-----BEGIN PRIVATE KEY-----\nsynthetic material\n-----END PRIVATE KEY-----',
                'seed phrase: alpha beta gamma delta echo foxtrot\ngolf hotel india juliet kilo lima',
                'Sk-\u200bdemo123')
        self.check_cases(cases + [(key, mask if not key.endswith('...') else mask + '...') for key in keys]
                         + [('postgres://user:pass@host/db', f'postgres://{mask}host/db')])

    def test_normal_text(self):
        for strict in (True, False):
            self.check_cases([(value, value) for value in (
                '12/09/2026', '12:47', '$1,500', 'See you after lunch.', 'the token is expired',
                'visit number 20,276', 'visit number 1234567', 'git commit a1b2c3d in prose',
                'The lab account has 20,276 visits at 12:47 on 12/09/2026.',
                'Followers 10M', '0.182.0 and 3.12.4', 'build 20261209', 'accuracy 98.6%',
                'cost $1234567.89', 'cost $123456789', 'cost 123456789.23',
                'items $123456789 and 123456789.23',
            )], strict=strict)
        counts = 'Followers 123456789 reach 987,654,321'
        spaced = 'I saw 1 2 3 4 5 6 7 8 9 things'
        self.check_cases([(counts, counts), (spaced, spaced)])
        self.check_cases([(counts, f'Followers {MASK} reach 987,654,321'),
                          (spaced, f'I saw {MASK} things')], strict=True)

    def test_paths_links_and_password_prose_survive(self):
        unchanged = (
            'research/preparedness/rounds/2026-12-09-0537-grok.md',
            'handoffs/2026-12-07-claude-code-launch-night.md',
            'session 6cacb0b9-dd02-46b4-88e9-fcea9022ace0',
            'session 12345678-1234-1234-1234-123456789012',
            'account details for session 12345678-1234-1234-1234-123456789012',
            'https://x.com/AnthropicAI/status/2127538548119339339',
            'x.com/AnthropicAI/status/2127538548119339339',
            '127.0.0.1/status/2127538548119339339',
            'status/2127538548119339339',
            'Passwords are the one chore everyone wants to hand off',
            'a password manager', 'the password reset page', 'pin instructions',
            'Basic observatory setup', 'a developer \U0001f469\u200d\U0001f4bb\r\nfinished',
            'pw hunter2', 'passwd demo1', 'pwd demo2', 'private key abc123',
            'the password is stored in the vault', 'the password was incorrect',
            'the seed phrase is in the vault', '**Key:** details', '**Pass:** all checks passed',
            '2026-12-07-claude-code-launch-night', 'wf_edec65a0-3c6',
            '2026-12-07-ReleaseNotes-claude-code-test',
            'aaaaaaaaaaa0123456789abcdefghijklm',
            'AbCdEf0123456789abcdefghijklm',
            'synthetic/AbCdEf0123456789+abcdefghijklm',
            'unknown_abc-123/DEF+456_abcdef-789=',
            'Account notes\n| Dec 01/02 | 2026 | 90/10 |',
        )
        self.check_both_modes([(value, value) for value in unchanged])

    def test_urls_only_scrub_credentials_and_sensitive_query_values(self):
        names = ('token', 'key', 'apikey', 'api_key', 'secret', 'sig', 'signature',
                 'password', 'pass', 'auth', 'code', 'access_token', 'API%5FKEY')
        prefix = 'https://example.com/sk-demo123/4111111111111111/123456789?'
        query = '&'.join(f'{name}=demo' for name in names)
        masked_query = '&'.join(f'{name}={MASK}' for name in names)
        suffix = '&other=4111111111111111&empty=#token=public'
        self.check_both_modes([
            (prefix + query + suffix, prefix + masked_query + suffix),
            ('[link](https://user:<email>/a(b)?sig=demo)',
             f'[link](https://{MASK}example.com/a(b)?sig={MASK})'),
            ('user:<email>/path?key=demo&key=second',
             f'{MASK}example.com/path?key={MASK}&key={MASK}'),
            ("https://example.com/item?token=ab'cd", f'https://example.com/item?token={MASK}'),
            ('https://example.com/item?code=  PIN: 4821', f'https://example.com/item?code=  PIN: {MASK}'),
        ])

    def test_one_time_codes(self):
        self.check_both_modes([
            ('your code is 123456', f'your code is {MASK}'),
            ('Your verification code: 123456', f'Your verification code: {MASK}'),
            ('123456 is your Apple ID code', f'{MASK} is your Apple ID code'),
            ('G-123456', f'G-{MASK}'),
            ('verification code\n123456', f'verification code\n{MASK}'),
            ('OTP 123456', f'OTP {MASK}'),
            ('2FA code 123 456', f'2FA code {MASK} {MASK}'),
            ('Unlock code 1234', f'Unlock code {MASK}'),
        ])

    def test_photo_id_numbers_and_last_four(self):
        self.check_both_modes([(label + number, label + MASK) for label, number in (
            ('Indiana DL ', '1234-56-7890'), ('Driver license no ', '1234-56-7890'),
            ('DLN ', '1234567892'), ('License # ', '123456789012'),
            ('ID card ', '1234 56 7890'), ("Driver's license ", '7234567'),
            ('Passport ', '7234567'), ('Member ID ', '7234567'), ('Policy ', '7234567'),
        )] + [('ssn ending in 1234', 'ssn ' + MASK), ('account ends in 9876', 'account ' + MASK)])

    def test_birth_dates(self):
        self.check_both_modes([(label + date, label + MASK) for label, date in (
            ('DOB ', '04/12/1985'), ('Date of birth: ', 'March 12, 1985'), ('DOB ', '1985-04-12'),
            ('Born ', '12 Mar 1985'), ('DOB: ', '04 12 1985'), ('D.O.B. ', '4.12.85'),
        )])

    def test_provider_keys_basic_auth_and_unlabeled_secrets(self):
        suffix = 'a1B2c3D4e5F6g7H8i9J0'
        prefixes = ('ghs_', 'gho_', 'ghu_', 'npm_', 'glpat-', 'hf_', 'gsk_', 'r8_', 'pplx-',
                    'nvapi-', 'tvly-', 'fc-', 'rpa_', 'whsec_', 'dop_v1_', 'ya29.')
        self.check_both_modes([(prefix + suffix, MASK) for prefix in prefixes] + [
            ('SK' + 'deadbeef' * 4, MASK), ('AC' + 'deadbeef' * 4, MASK),
            ('AbCdEf0123456789+abcdefghijklmnopqrstuvwxyz', MASK),
            ('Authorization: Basic ZGVtbzpleGFtcGxl', 'Authorization: ' + MASK),
            ('Authorization:\tBearer abc', 'Authorization:\t' + MASK),
            ('Basic ZGVtbzpleGFtcGxl', MASK),
            ('token: unknown_abc-123/DEF+456_abcdef-789=', 'token: ' + MASK),
            ('hf_' + suffix + '/synthetic=', MASK + '/synthetic='),
        ])

    def test_cut_and_wrapped_keys(self):
        self.check_both_modes([
            ('apikey ' + 'abcd' * 10, 'apikey ' + MASK),
            ('-----BEGIN RSA PRIVATE KEY-----\nMIIE syntheticonly', MASK),
            ('Bearer\nsynthetic-token', MASK),
        ])
        self.check_cases([(value, MASK) for value in (
            'sk-proj-abcdefghij\nklmnopqrstuvwxyz', 'hf_abcdefghij\nklmnopqrstuvwxyz',
            'sk- proj-abcdefghijklmnop', 'AKIA ABCD EF12 GHIJ KL34',
        )], strict=True)

    def test_password_variants(self):
        self.check_both_modes([
            ('password is "correct horse"', 'password is ' + MASK),
            ('Password: correct horse battery staple', 'Password: ' + MASK),
            ('the password for wifi is 12345678', 'the password for wifi is ' + MASK),
            ('the password [REDACTED] wifi is 12345678', 'the password [REDACTED] wifi is ' + MASK),
            ('password of home wifi is "correct horse"', 'password of home wifi is ' + MASK),
            ('login jaron / 12345678', 'login jaron / ' + MASK),
            ('passwords: abc123', 'passwords: ' + MASK),
            ('Passw0rd: abc123', 'Passw0rd: ' + MASK),
            ('pass word: abc123', 'pass word: ' + MASK),
            ('security answer: Fido', 'security answer: ' + MASK),
            ('private key: abc123', 'private key: ' + MASK),
            ('password to the home wifi network is demo1', 'password to the home wifi network is ' + MASK),
            ('password was demo1', 'password was ' + MASK),
            ('password = "correct horse" then left', 'password = ' + MASK + ' then left'),
            ('password: 123456789 two words', 'password: ' + MASK),
            ('pin\n4821', 'pin\n' + MASK),
        ])

    def test_seed_label_variants(self):
        phrase = ' '.join(SEED_WORDS[:12])
        numbered = [f'{i}. {word}' for i, word in enumerate(SEED_WORDS[:12], 1)]
        with patch.object(recall, 'bip39_words', return_value=frozenset()):
            self.check_both_modes([(value, MASK) for value in (
                'seed phrase\n' + phrase,
                'seed phrase: ' + ' '.join(item.replace('.', '') for item in numbered),
                'recovery phrase\n' + '\n'.join(numbered),
                'Recovery Phrase (12 words)\n' + phrase,
                'wallet seed\n' + phrase, 'seed: ' + phrase.replace(' ', '-'),
                '12 words: ' + phrase, 'BIP39 words ' + phrase, 'Secret Recovery Phrase: ' + phrase,
            )])
            self.check_both_modes([(phrase, phrase)])

    def test_unlabeled_seed_lists_and_wordlist(self):
        for count in (11, 12, 15, 18, 21, 24, 25):
            words = (SEED_WORDS + ['acorn'])[:count]
            expected = MASK if count in recall.SEED_LENGTHS else None
            with patch.object(recall, 'bip39_words', return_value=frozenset()):
                for lines in ('\n'.join(words), '\n'.join(f'{i}. {w}' for i, w in enumerate(words, 1))):
                    self.check_cases([(lines, expected or lines)], strict=True)
                    self.check_cases([(lines, lines)])
            with patch.object(recall, 'bip39_words', return_value=frozenset(SEED_WORDS + ['acorn'])):
                phrase = ' '.join(words)
                numbered = ' '.join(f'{i}. {word}' for i, word in enumerate(words, 1))
                self.check_both_modes([(phrase, expected or phrase),
                                       (numbered, f'1. {MASK}' if expected else numbered)])

    def test_bank_labels_and_stacked_ocr_fields(self):
        self.check_both_modes([
            ('RTN: 021000021', f'RTN: {MASK}'),
            ('Routing 021000021\nChecking 4455123456', f'Routing {MASK}\nChecking {MASK}'),
            ('Savings 12345678', f'Savings {MASK}'),
            ('Direct deposit 12345678', f'Direct deposit {MASK}'),
        ])
        stacked = 'Bank: Chase\n021000021\n4455123456'
        self.check_cases([(stacked, f'Bank: Chase\n{MASK}\n{MASK}')], strict=True)
        self.check_cases([(stacked, stacked)])

    def test_security_codes_and_bare_cvv(self):
        self.check_both_modes([
            ('card 4111 1111 1111 1111\nsecurity code\n123', f'card {MASK}\nsecurity code\n{MASK}'),
            ('Visa 4111111111111111 exp 9/2028 security code 123', f'Visa {MASK} exp {MASK} security code {MASK}'),
            ('security code: 123', f'security code: {MASK}'),
            ('CVC2 123', f'CVC2 {MASK}'),
            ('4111 1111 1111 1111 12/28 123', f'{MASK} {MASK} {MASK}'),
            ('4111 1111 1111 1111 12/28 ref 123', f'{MASK} {MASK} ref 123'),
        ])
        value = '4111 1111 1111 1111 exp 12/2028 1234'
        self.check_cases([(value, f'{MASK} exp {MASK} {MASK}')])
        self.check_cases([(value, f'{MASK} exp {MASK}')], strict=True)

    def test_glued_card_groups(self):
        self.check_both_modes([('5555５５５５ 5555 4444', MASK), ('41111111 1111 1111', MASK)])


class RecallTests(unittest.TestCase):
    def setUp(self):
        self.db = self.enterContext(closing(sqlite3.connect(':memory:')))
        self.db.row_factory = sqlite3.Row
        self.db.executescript(recall.SCHEMA)
        self.counts = dict.fromkeys(('files', 'turns', 'seen', 'invalid', 'queued', 'attempted',
                                     'unavailable', 'failed', 'ocr_seconds', 'ocr_text', 'done'), 0)

    def record(self, content, **fields):
        return json.dumps(dict({'type': 'user', 'timestamp': '2026-12-09T17:00:00Z',
                               'sessionId': 'example', 'message': {'content': content}}, **fields)).encode() + b'\n'

    def index(self, content, path='sample.jsonl', offset=0, **fields):
        recall.index_line(self.db, Path(path), offset, self.record(content, **fields), self.counts)

    def test_distinct_turns_and_copied_records(self):
        for index, text in enumerate(['Mail'] * 7 + ['.'] * 5 + ['Sweet!!'] * 5 + ['back'] * 3):
            self.index(text, uuid=str(index))
            self.index(text, uuid=str(index), path='copied.jsonl', offset=120)
        self.index('Mail', uuid='0', type='assistant')
        self.assertEqual(dict(self.db.execute("SELECT body,count(*) FROM turns WHERE who='jaron' GROUP BY body")),
                         {'Mail': 7, '.': 5, 'Sweet!!': 5, 'back': 3})
        self.assertEqual(self.db.execute("SELECT count(*) FROM turns WHERE who='claude'").fetchone()[0], 1)
        parts = [{'type': 'text', 'text': 'yes'}] * 2
        self.index(parts, uuid='parts')
        self.assertEqual(self.db.execute("SELECT count(*) FROM turns WHERE body='yes'").fetchone()[0], 2)
        self.index('continue')
        self.index('continue', path='copied.jsonl')
        self.index('continue', timestamp='2026-12-09T17:01:00Z')
        self.index('continue', sessionId='other')
        self.assertEqual(self.db.execute("SELECT count(*) FROM turns WHERE body='continue'").fetchone()[0], 3)

    def test_system_records_never_queue_images(self):
        image = {'type': 'image', 'source': {'type': 'base64', 'data': base64.b64encode(b'img').decode()}}
        cases = [(prefix + ' synthetic', {}) for prefix in recall.SYSTEM_PREFIXES]
        cases.extend([('meta text', {'isMeta': True}), ('summary', {'isCompactSummary': True}),
                      ('system type', {'type': 'system'})])
        for i, (body, fields) in enumerate(cases):
            self.index([image, {'type': 'text', 'text': body}], uuid=str(i), **fields)
        self.assertEqual(dict(self.db.execute('SELECT who,count(*) FROM turns GROUP BY who')),
                         {'system': len(cases)})
        self.assertEqual(recall.image_counts(self.db), (0, 0, 0, 0))
        self.index([image, image], uuid='image record')
        self.index([image, image], uuid='image record', path='copied.jsonl')
        self.assertEqual(recall.image_counts(self.db), (2, 0, 0, 0))

    def test_dst_and_news_window(self):
        for utc, local in (
            ('2026-11-01T05:30:00Z', '2026-11-01T01:30:00-04:00'),
            ('2026-11-01T06:30:00Z', '2026-11-01T01:30:00-05:00'),
            ('2026-03-08T08:00:00Z', '2026-03-08T04:00:00-04:00'),
            ('2027-03-09T20:00:00Z', '2027-03-09T15:00:00-05:00'),
            ('2026-11-01T03:30:00Z', '2026-10-31T23:30:00-04:00'),
        ):
            self.assertEqual(recall.times(utc), (local, datetime.fromisoformat(utc).timestamp()))
        for clock, blocked in (('02:37', False), ('02:38', True), ('07:59', True), ('08:00', False)):
            self.assertEqual(recall.in_news_window(datetime.fromisoformat(f'2026-12-09T{clock}-05:00')), blocked)
        with patch.object(recall, 'in_news_window', return_value=True), patch.object(recall, 'writer') as writer:
            output = io.StringIO()
            with redirect_stdout(output):
                recall.build(SimpleNamespace(force=False))
            writer.assert_not_called()
            self.assertEqual(len(output.getvalue().splitlines()), 1)

    def test_storage_fts_and_display_scrubbing(self):
        self.index('password: examplepass', sessionId='token: examplesecret')
        row = self.db.execute('SELECT * FROM turns').fetchone()
        self.assertEqual(row['session'], 'token: [REDACTED]')
        self.assertEqual(row['body'], 'password: [REDACTED]')
        self.assertEqual(self.db.execute("SELECT count(*) FROM turn_search WHERE turn_search MATCH 'examplepass'")
                         .fetchone()[0], 0)
        self.db.execute('INSERT INTO turns(digest,who,stamp,session,moment,body) VALUES (?,?,?,?,?,?)',
                        ('legacy', 'screenshot', '2026-12-09T12:00:00-05:00', 'seed phrase: alpha beta gamma', 0,
                         'account details\n' + 'header ' * 50 + ' 1234 5678'))
        with patch.object(recall, 'read_db', side_effect=lambda: nullcontext(self.db)):
            for run, args in ((recall.search, SimpleNamespace(query='5678', since=None, who=None, limit=5, repo=False)),
                              (recall.day, SimpleNamespace(date=date(2026, 12, 9)))):
                result = io.StringIO()
                with redirect_stdout(result):
                    run(args)
                self.assertNotIn('5678', result.getvalue())
                self.assertNotIn('alpha', result.getvalue())

    def test_scrub_updates_bodies_and_rebuilds_fts(self):
        self.db.executemany('INSERT INTO turns(who,body) VALUES (?,?)', [
            ('screenshot', 'Followers 123456789'),
            ('jaron', 'Followers 123456789'),
            ('claude', 'password is "correct horse"'),
            ('claude', None),
        ])
        self.db.commit()
        self.assertEqual(recall.redaction_version(self.db), 0)
        self.assertEqual(recall.scrub_turns(self.db), 2)
        bodies = [row[0] for row in self.db.execute('SELECT body FROM turns ORDER BY id')]
        self.assertEqual(bodies, [f'Followers {MASK}', 'Followers 123456789', f'password is {MASK}', None])
        hits = list(self.db.execute("SELECT rowid FROM turn_search WHERE turn_search MATCH 'horse OR 123456789'"))
        self.assertEqual([row[0] for row in hits], [2])
        self.assertEqual(recall.scrub_turns(self.db), 0)
        recall.set_redaction_version(self.db)
        self.assertEqual(recall.redaction_version(self.db), recall.REDACTION_VERSION)

    def test_ocr_failures_and_budget(self):
        self.db.executemany("INSERT INTO images(identity,stamp,session) VALUES (?,'2026-12-09T12:00:00-05:00','test')",
                            [('invalid',), ('missing',), ('valid',)])
        timeout = subprocess.TimeoutExpired('tesseract', 120)
        for response in (None, timeout):
            self.counts['attempted'] = 0
            with patch.object(recall, 'load_image', side_effect=lambda row, _: None if row['id'] == 2 else b'image'), \
                    patch.object(recall, 'ocr', side_effect=[response, 'ssn\n123456789']):
                recall.process_images(self.db, {}, 2, float('inf'), self.counts)
        self.assertEqual(recall.image_counts(self.db), (0, 1, 1, 1))
        self.assertEqual(self.db.execute('SELECT attempts FROM images WHERE id=1').fetchone()[0], 2)
        self.assertEqual(self.db.execute('SELECT body FROM turns').fetchone()[0], 'ssn\n[REDACTED]')
        self.db.execute("INSERT INTO images(identity) VALUES ('budget')")
        self.counts['attempted'] = 0
        with patch.object(recall, 'load_image', return_value=b'image'), patch.object(recall, 'ocr', side_effect=timeout):
            recall.process_images(self.db, {}, 1, time.monotonic() + 1, self.counts)
        self.assertEqual(tuple(self.db.execute('SELECT done,attempts FROM images WHERE id=4').fetchone()), (0, 0))

    def test_changed_image_part_is_unavailable(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'example.jsonl'
            path.write_bytes(self.record(['unexpected replacement']))
            self.assertIsNone(recall.load_image({'name': 'file', 'offset': 0, 'part': 0}, {'file': path}))

    def test_tmp_sweep_and_touched_transcript(self):
        with tempfile.TemporaryDirectory() as directory:
            store = Path(directory)
            tmp = store / 'tmp'
            tmp.mkdir()
            (tmp / 'ocr-orphan.img').write_bytes(b'synthetic image')
            with patch.multiple(recall, STORE=store, TMP=tmp, DB=store / 'test.db'), recall.writer():
                self.assertEqual(list(tmp.iterdir()), [])
            path = store / 'token=synthetic.jsonl'
            path.write_bytes(self.record('Mail', uuid='first'))
            recall.scan_file(self.db, path, self.counts, float('inf'))
            self.assertNotIn('synthetic', self.db.execute('SELECT name FROM files').fetchone()[0])
            stat = path.stat()
            os.utime(path, ns=(stat.st_atime_ns, stat.st_mtime_ns + 2_000_000_000))
            with patch.object(recall, 'index_line') as index:
                recall.scan_file(self.db, path, self.counts, float('inf'))
            index.assert_not_called()
            with path.open('ab') as stream:
                stream.write(self.record('Mail', uuid='second'))
            recall.scan_file(self.db, path, self.counts, float('inf'))
            self.assertEqual(self.counts['turns'], 2)


if __name__ == '__main__':
    unittest.main(verbosity=2)
