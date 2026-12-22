from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import os,webbrowser
os.chdir(Path(__file__).parent)
class Local(SimpleHTTPRequestHandler):
 extensions_map={'.mjs':'text/javascript'}
 def do_GET(self):
  if self.path.split('?')[0]=='/custom-box-design/studio':self.path='/custom-box-design/studio/index.html'
  if self.path.startswith('/_next/image?url=%2Flogo.png'):self.path='/logo.png'
  if self.path=='/':
   self.send_response(302)
   self.send_header('Location','/custom-box-design/studio')
   self.end_headers()
  else:super().do_GET()
if __name__=='__main__':
 server=ThreadingHTTPServer(('127.0.0.1',8158),Local)
 url='http://127.0.0.1:8158/'
 print(url,flush=True)
 import sys
 if '--no-browser' not in sys.argv:webbrowser.open(url)
 server.serve_forever()
