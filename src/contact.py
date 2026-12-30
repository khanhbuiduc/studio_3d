from PIL import Image
import glob
out=Image.new('RGB',(5*198,352))
for j,f in enumerate(sorted(glob.glob('review/f*.jpg'),key=lambda p:int(p[8:-4]))):out.paste(Image.open(f).resize((198,352)),(198*j,0))
out.save('review/storyboard.jpg',quality=95)
