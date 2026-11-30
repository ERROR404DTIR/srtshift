import re, argparse, sys

def process(text, offset_ms=0):
 p=re.compile(r'(?m)^(\d{2}):(\d{2}):(\d{2}),(\d{3}) --> (\d{2}):(\d{2}):(\d{2}),(\d{3})$')
 def f(m):
  v=list(map(int,m.groups()))
  def ms(x): return ((x[0]*60+x[1])*60+x[2])*1000+x[3]
  def fmt(n):
   n=max(0,n); h,r=divmod(n,3600000); mi,r=divmod(r,60000); s,mm=divmod(r,1000); return f'{h:02}:{mi:02}:{s:02},{mm:03}'
  a=ms(v[:4])+offset_ms; b=ms(v[4:])+offset_ms
  if b<a: raise ValueError('cue ends before it starts')
  return fmt(a)+' --> '+fmt(b)
 return p.sub(f,text)

def main():
 ap=argparse.ArgumentParser(description='Shift SRT cue timing'); ap.add_argument('file'); ap.add_argument('--offset-ms',type=int,default=0); a=ap.parse_args()
 try: open(a.file,'w',encoding='utf-8').write(process(open(a.file,encoding='utf-8').read(),a.offset_ms))
 except (OSError,ValueError) as e: print(f'error: {e}',file=sys.stderr); return 2
 return 0
if __name__=='__main__': raise SystemExit(main())
