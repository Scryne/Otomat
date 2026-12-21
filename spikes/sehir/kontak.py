import sys
from pathlib import Path
from PIL import Image
f=sorted(Path(sys.argv[1]).glob("*.jpg")); s=int(sys.argv[3]); a=int(sys.argv[4]) if len(sys.argv)>4 else 960; h=a*9//16
K=Image.new("RGB",(s*a,-(-len(f)//s)*h))
for i,p in enumerate(f): K.paste(Image.open(p).resize((a,h),Image.LANCZOS),(i%s*a,i//s*h))
K.save(sys.argv[2],quality=88)
