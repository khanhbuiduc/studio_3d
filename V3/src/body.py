 def piece(*a):return obj(p,*a)
 head=group('Head',p,(0,0,2.18))
 def face(*a):return obj(head,*a)
 piece(shirt,(0,0,1.22),(1,.63,.99),.08)
 piece(cream,(0,0,1.66),(1.04,.7,.18),.08)
 for side in [-1,1]:
  for j in range(5):piece(cream if j%2 else gold,(.186*(j-2),side*.317,1.21),(.134,.03,.134),.01,pi/4)
 face(skin,(0,0,0),(1.15,.98,1.03),.18)
 face(hair,(0,.28,.14),(1.27,.64,1.36 if m else .95),.19)
 face(hair,(0,0,.46),(1.28,1.1,.38),.17)
 if m:face(hair,(0,.39,.76),(.71,.66,.62),-1)
 for j in range(5):
  face(hair,((j-2)*.224,-.44,.42+(.052*j if not m else .045*min(j,4-j))),(.38,.3,.34 if m else .46),.12,.55 if j<3 else -.55)
 parts=[("Head",head,"Spine")];eyes=[];drops=[];brows=[];mouth=[]
 for i in [-1,1]:
  face(hair,(i*.564,0,.12),(.16,.88,.74 if m else .46),.075)
  face('f78871',(i*.347,-.491,-.147),(.19,.028,.084),-1)
  eye=group('Blink',head,(i*.225,-.493,-.02));eyes.append(eye)
  obj(eye,dark,(0,0,0),(.143,.058,.19),-1)
  obj(eye,'ffffff',(-.023,-.029,.036),(.044,.018,.049),-1)
  brows.append(face(dark,(i*.24,-.5,.136),(.171,.032,.041),.018,i*.32))
  if not m:drops.append(face('79deff',(i*.232,-.51,-.15),(.085,.06,.17),-1))
  arm=group('Shoulder',p,(i*.63,0,1.5));side='.L' if i>0 else '.R'
  parts.append(('Arm'+side,arm,'Spine'))
  fore=group('Elbow',arm,(0,0,-.48))
  parts.append(('Elbow'+side,fore,'Arm'+side))
  obj(arm,shirt,(0,0,-.212),(.36,.44,.61),.084)
  obj(fore,shirt,(0,0,-.128),(.364,.445,.39),.07)
  obj(fore,gold,(0,0,-.201),(.37,.45,.048),.014)
  obj(fore,cream,(0,0,-.307),(.38,.46,.14))
  obj(fore,skin,(0,0,-.498),(.35,.42,.33),.096)
  leg=group('Hip',p,(i*.246,0,.82));parts.append(('Leg'+side,leg,'Spine'))
  obj(leg,'253454',(0,0,-.34),(.465,.56,.77),.055)
  obj(leg,cream,(0,-.068,-.773),(.49,.75,.073),.024)
  obj(leg,dark,(0,-.065,-.68),(.48,.74,.24),.06)
 for i in range(9):
  x=(i-4)*.026
  mouth.append(face(dark,(x,-.494,-.247),(.042,.022,.033),-1))
 lip=face('681f2f',(0,-.499,-.249),(.193,.028,.147),-1)
