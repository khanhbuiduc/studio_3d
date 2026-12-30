from PIL import Image
from pathlib import Path
import sys
times=[float(x) for x in sys.argv[1:]]
im=Image.new('RGB',(5*162,288*((len(times)+4)//5)))
for i,t in enumerate(times):
 path=Path('frames/%04d.jpg'%(1+int(t*15)))
 if path.exists():im.paste(Image.open(path).resize((162,288)),(162*(i%5),288*(i//5)))
im.save('review/check.jpg',quality=94)
