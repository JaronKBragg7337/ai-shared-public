"""Read public Power Map links as iPhone Safari. Save just the checks, no page bodies."""
import sys
import time
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlsplit

from lxml import html
import requests

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from evidence import sources

ua = ('Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) '
      'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1')
report = {'started':datetime.now(timezone.utc).isoformat(), 'user_agent': ua,
          'method':'HTTPS GET. Check PDF prefix only. Read HTML title and target, no script execution.',
          'links':{}}
previous = 0
cache = {}
allowed = {urlsplit(item['url']).hostname for item in sources.values()}
allowed.add('secure.in.gov')
def fetch(url, pdf):
    global previous
    row = {'statuses':[]}
    for hop in range(5):
        parsed = urlsplit(url)
        if parsed.scheme != 'https' or parsed.hostname not in allowed or parsed.username:
            row['issue'] = 'unexpected redirect destination'
            break
        time.sleep(max(0, previous + 1.08 - time.monotonic()))
        previous = time.monotonic()
        with requests.Session() as session:
            session.trust_env = False
            with session.get(url, headers={'User-Agent':ua, 'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'}, stream=True, allow_redirects=False, timeout=14) as r:
                row['statuses'].append(r.status_code)
                if r.is_redirect:
                    url = urljoin(url, r.headers['Location'])
                    row['redirect_to'] = url.split('?')[0].split('#')[0]
                    continue
                row['mime'] = r.headers.get('Content-Type','').split(';')[0].strip().lower()
                row['disposition'] = r.headers.get('Content-Disposition','').split(';')[0].strip().lower()
                if not r.ok:
                    row['issue'] = 'HTTP error'
                    break
                if pdf:
                    data = next(r.iter_content(128), b'')
                    row['pdf_magic'] = data.startswith(b'%PDF-')
                    if not row['pdf_magic'] or row['mime'] != 'application/pdf':
                        row['issue'] = 'unexpected PDF content'
                else:
                    content = r.content
                    root = html.fromstring(content)
                    title = ' '.join(' '.join(root.xpath('//title/text()')).split())[:170]
                    row['title'] = title
                    if row['mime'] != 'text/html' or re.search('error|not found|403|404|attention required|just a moment|denied', title, re.I):
                        row['issue'] = 'check HTML'
                    row['text_size'] = len(' '.join(root.xpath('//body//text()[not(parent::script) and not(parent::style)]')).strip())
                    if 'Title_6.html' in url:
                        row['fragment_6-3-1-16'] = bool(root.xpath('//*[@id="6-3-1-16" or @name="6-3-1-16"]'))
                        if not row['fragment_6-3-1-16']:
                            row['issue'] = 'anchor absent'
                break
    else:
        row['issue'] = 'redirect limit'
    return row

for label, item in sources.items():
    url, anchor = urldefrag(item['url'])
    pdf = urlsplit(url).path.lower().endswith('.pdf') or urlsplit(url).hostname == 'forms.in.gov'
    if url not in cache:
        try:
            cache[url] = fetch(url, pdf)
        except Exception as exc:
            cache[url] = {'issue':type(exc).__name__}
    row = {'url':item['url'], 'type':'PDF' if pdf else 'HTML', **cache[url]}
    report['links'][label] = row
    print(label, row.get('statuses'), row.get('disposition'), row.get('title',''), row.get('issue',''),flush=True)
report['completed'] = datetime.now(timezone.utc).isoformat()
report['summary'] = {
    'destinations': len(cache),
    'links': len(sources),
    'PDF':sum(row['type']=='PDF' for row in report['links'].values()),
    'attachments':[k for k,row in report['links'].items() if row.get('disposition')=='attachment'],
    'issues':[k for k,row in report['links'].items() if row.get('issue')]}
(here/'iphone-links.json').write_text(json.dumps(report, indent=2)+'\n',encoding='utf8')
print(report['summary'])
