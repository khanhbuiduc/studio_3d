from PIL import Image
from pathlib import Path
def gallery(times,name,cols,w):
 h=w*16//9
 board=Image.new('RGB',((w+4)*cols-4,(h+4)*((len(times)+cols-1)//cols)-4),'#161726')
 for i,t in enumerate(times):
  board.paste(Image.open(f'review/post{t:03d}.jpg').resize((w,h)),(i%cols*(w+4),i//cols*(h+4)))
 board.save('render/'+name+'.jpg',quality=95)
gallery([1,16,30,49,69,85,102,106],'V3',4,243)
gallery([1,4,7,12,16,19,22,25,30,33,38,41,46,49,53,55,58,61,65,67,70,74,77,81,85,88,91,96,99,102,106,109],'Storyboard',4,270)
