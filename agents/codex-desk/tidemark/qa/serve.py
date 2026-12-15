from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
from functools import partial
class TestFolder(SimpleHTTPRequestHandler):
 def log_message(self,*a): pass
 def end_headers(self):
  self.send_header("Cache-Control","public,max-age=600")
  super().end_headers()
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(TestFolder,directory='public'))
Thread(target=srv.serve_forever,daemon=True).start()
base='http://127.0.0.1:%d/'%srv.server_port
