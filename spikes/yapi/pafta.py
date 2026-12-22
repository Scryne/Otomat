import sys,glob; from PIL import Image
c,g,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; F=[f for a in sys.argv[4:] for f in sorted(glob.glob(a))]
I=[Image.open(f).convert("RGB") for f in F]; h=int(I[0].height*g/I[0].width); S=Image.new("RGB",(c*g,-(-len(I)//c)*h))
for i,m in enumerate(I): S.paste(m.resize((g,h)),(i%c*g,i//c*h))
S.save(out)
