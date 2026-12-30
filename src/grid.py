from PIL import Image
import glob
out=Image.new('RGB',(6*198,352))
for j,f in enumerate(sorted(glob.glob('review/p*.png'))):out.paste(Image.open(f).resize((198,352)),(198*j,0))
out.save('review/grid.jpg',quality=95)
