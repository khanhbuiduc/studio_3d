from math import pi
def decorate(prop,obj,room,cream,gold,red):
 prop('a9382d',(0,-4,3),(13,.24,8))
 for i in range(-7,8):
  prop('87372e',(i*.62,-3.84,2.2),(.035,.08,5))
 for x in [-1.95,0,1.95]:
  prop(gold,(x,-3.7,2.82),(1.48,.16,2.17))
  prop('7e1726',(x,-3.58,2.82),(1.33,.15,2.02))
  for k in range(5):
   from math import sin,cos,pi
   prop('ffc547',(x+.28*sin(k*2*pi/5),-3.46,2.82+.28*cos(k*2*pi/5)),(.36,.13,.36),-1)
  prop(cream,(x,-3.38,2.82),(.24,.13,.24),-1)
 def lantern(x,y,z):
  prop('802433',(x,y,z+.85),(.04,.04,1.44))
  prop('ed3033',(x,y,z),(.72,.71,.88),-1)
  for sign in [-1,1]:prop(gold,(x,y,z+sign*.424),(.35,.35,.115))
  prop(gold,(x,y,z-.62),(.075,.075,.39))
  for k in range(4):
   prop('ffcc53',(x,y,z),(.73,.024,.89),-1).rotation_euler.z=k*pi/4
 for side in [-1,1]:
  lantern(side*1.91,6.32,3.71)
  lantern(-3.07,.45+side*1.56,3.59)
  lantern(side*1.61,-2.92,3.46)
 for j in range(3):
  x,y,size=[(-2.05,1.85,.64),(-2.36,1.38,.5),(-2.38,2.48,.87)][j]
  prop([red,'25897e','ec8433'][j],(x,y,size/2),(size,)*3)
  prop(gold,(x,y,size/2),(size+.03,.134,size+.03))
  prop(cream,(x,y,size/2),(.13,size+.03,size+.03))
