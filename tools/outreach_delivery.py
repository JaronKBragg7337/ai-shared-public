"""Gmail adapter. No implicit credentials, local token files, proxies or redirects."""
import base64
from datetime import date
from http.client import HTTPSConnection
import json
import os
import re
from urllib.parse import quote, urlencode

from outreach_rules import SENDER, Refused, require


class Gmail:
    HOST = "gmail.googleapis.com"
    ROOT = "/gmail/v1/users/me/"
    INBOX = "<email>"

    def __init__(self):
        self._authorization = os.environ.get("OUTREACH_GMAIL_ACCESS_TOKEN")
        require(bool(self._authorization), "sender unavailable")

    def api(self, path, params=None, body=None):
        target = self.ROOT + path + ("?" + urlencode(params) if params else "")
        client = HTTPSConnection(self.HOST, timeout=12)
        try:
            client.request("GET" if body is None else "POST", target,
                           body=json.dumps(body).encode() if body is not None else None,
                           headers={"Authorization": "Bearer " + self._authorization,
                                    "Content-Type": "application/json"})
            response = client.getresponse()
            require(response.status == 200, "mail service failure")
            data = response.read(131073)
            require(len(data) <= 131072, "mail service failure")
            result = json.loads(data)
            require(isinstance(result, dict) and "error" not in result, "mail service failure")
            return result
        except Refused:
            raise
        except Exception as exc:
            raise Refused("mail service failure") from exc
        finally:
            client.close()

    def verify(self, now):
        profile = self.api("profile", {"fields": "emailAddress,historyId"})
        self.cursor = profile.get("historyId")
        require(isinstance(self.cursor, str) and self.cursor.isdecimal(), "inbox history unavailable")
        account = profile.get("emailAddress")
        require(account in (self.INBOX, SENDER), "unexpected sender account")
        if account == self.INBOX:
            require(now.date() < date(2027, 1, 1), "consumer alias retired")
        alias = self.api("settings/sendAs/" + quote(SENDER, safe=""),
                         {"fields": "sendAsEmail,verificationStatus,isPrimary,replyToAddress"})
        require(alias.get("sendAsEmail") == SENDER and
                (alias.get("verificationStatus") == "accepted" or
                 (account == SENDER and alias.get("isPrimary") is True)) and
                alias.get("replyToAddress") in (None, "", SENDER), "unverified sender")

    def thread_changed(self, thread, original, cursor):
        # Check additions even if a reply has since been permanently deleted.
        params = {"startHistoryId": cursor, "historyTypes": "messageAdded",
                  "maxResults": 100,
                  "fields": "history(messagesAdded(message(id,threadId))),nextPageToken,historyId"}
        for _ in range(20):
            changes = self.api("history", params)
            require(changes.get("historyId"), "inbox history unavailable")
            for record in changes.get("history", []):
                for item in record["messagesAdded"]:
                    message = item["message"]
                    if message["threadId"] == thread and message["id"] != original:
                        return True
            if not changes.get("nextPageToken"):
                return False
            params["pageToken"] = changes["nextPageToken"]
        raise Refused("inbox history incomplete")

    def replied(self, domain, thread):
        # Search all folders. Inbound from any colleague also counts. No message bodies.
        found = self.api("messages", {"q": "in:anywhere from:" + domain,
                                      "includeSpamTrash": "true", "maxResults": 1,
                                      "fields": "messages(id),nextPageToken,resultSizeEstimate"})
        if found.get("messages"):
            return True
        require(found.get("messages", []) == [] and found.get("resultSizeEstimate") == 0
                and not found.get("nextPageToken"), "inbox status unknown")
        if thread:
            require(re.fullmatch(r"[a-zA-Z0-9_-]{1,128}:[a-zA-Z0-9_-]{1,128}:[0-9]+", thread),
                    "unknown mail thread")
            thread, original, cursor = thread.split(":")
            if self.thread_changed(thread, original, cursor):
                return True
            data = self.api("threads/" + thread, {"format": "minimal",
                                                 "fields": "id,messages(id,labelIds)"})
            messages = data.get("messages")
            require(data.get("id") == thread and isinstance(messages, list) and messages,
                    "unknown mail thread")
            # Any second message, including a bounce or a reply from outside the domain,
            # closes the conversation. An unavailable original does not permit a reminder.
            if len(messages) > 1:
                return True
            require(messages[0].get("id") == original and
                    "SENT" in messages[0].get("labelIds", []), "unknown mail thread")
        return False

    def send(self, message):
        raw = base64.urlsafe_b64encode(message.as_bytes()).decode("ascii")
        response = self.api("messages/send", {"fields": "id,threadId"}, {"raw": raw})
        thread = response.get("threadId")
        require(response.get("id") and isinstance(thread, str) and
                re.fullmatch("[a-zA-Z0-9_-]{1,128}", thread), "delivery status unknown")
        return f"{thread}:{response['id']}:{self.cursor}"
