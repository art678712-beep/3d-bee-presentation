import sys; from PIL import Image
out,*N=sys.argv[1:]; W=Image.new('RGB',(4*420,len(N)*420),'#e9ecee')
for r,n in enumerate(N):
  for i in range(4):
    a=Image.open(f'/tmp/t_{n}_{i}.png').resize((420,420)); W.paste(a,(i*420,r*420),a)
W.save(out)
