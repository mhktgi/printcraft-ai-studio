"""Local-only neural engine. Requires Pillow and official Real-ESRGAN NCNN executable/models."""
import os, pathlib, tempfile, subprocess, threading, io, json
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from PIL import Image, ImageOps
ROOT=pathlib.Path(__file__).resolve().parent
EXE=pathlib.Path(os.environ.get('REALESRGAN_EXE',str(ROOT/'realesrgan-ncnn-vulkan'))).resolve()
MODELS=pathlib.Path(os.environ.get('REALESRGAN_MODELS',str(EXE.parent/'models'))).resolve()
LOCK=threading.Lock()
Image.MAX_IMAGE_PIXELS=12_000_000
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw): super().__init__(*a,directory=str(ROOT),**kw)
 def reply(self,code,data,kind='text/plain'):
  self.send_response(code); self.send_header('Content-Type',kind); self.send_header('Cache-Control','no-store'); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data)
 def ready(self): return EXE.is_file() and (MODELS/'realesrgan-x4plus.param').is_file() and (MODELS/'realesrgan-x4plus.bin').is_file()
 def do_GET(self):
  if self.path=='/api/health': return self.reply(200,json.dumps({'ready':self.ready()}).encode(),'application/json')
  super().do_GET()
 def do_POST(self):
  if self.path!='/api/enhance': return self.reply(404,b'Not found')
  if self.headers.get('Origin') not in ('http://127.0.0.1:8765','http://localhost:8765'): return self.reply(403,b'Local origin required')
  if not self.ready(): return self.reply(503,b'Install Real-ESRGAN executable and models first')
  if not LOCK.acquire(False): return self.reply(429,b'Engine busy')
  try:
   size=int(self.headers.get('Content-Length','0'))
   if not 0<size<=30_000_000: raise ValueError('Input must be under 30 MB')
   im=ImageOps.exif_transpose(Image.open(io.BytesIO(self.rfile.read(size))))
   if im.width*im.height>6_250_000: raise ValueError('Input exceeds 6.25 MP neural limit')
   if 'A' in im.getbands() or 'transparency' in im.info: raise ValueError('Use non-generative tools for transparent artwork')
   with tempfile.TemporaryDirectory() as d:
    src=pathlib.Path(d)/'input.png'; out=pathlib.Path(d)/'output.png'; im.convert('RGB').save(src)
    subprocess.run([str(EXE),'-i',str(src),'-o',str(out),'-m',str(MODELS),'-n','realesrgan-x4plus','-s','4','-t','128','-f','png'],check=True,timeout=600,capture_output=True,cwd=EXE.parent)
    self.reply(200,out.read_bytes(),'image/png')
  except Exception as e: self.reply(422,str(e).encode())
  finally: LOCK.release()
if __name__=='__main__':
 print('Open http://127.0.0.1:8765'); ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
