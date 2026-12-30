from PIL import Image
import glob,sys
a=Image.new('RGB',(1050,746))
for i,f in enumerate(sorted(glob.glob(sys.argv[1]))[:10]):
 a.paste(Image.open(f).resize((210,373)),(i%5*210,i//5*373))
a.save('review/grid.jpg',quality=94)
