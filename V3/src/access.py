 if kind=='P':
  for side in [-1,1]:face(dark,(side*.097,-.52,-.178),(.23,.07,.086),-1,side*.15)
  face('ffffff',(0,0,.76),(1.36,1.12,.38),.13)
  face(red,(0,-.48,.594),(1.35,.64,.11),.04)
  face(gold,(0,-.57,.78),(.22,.06,.21),.025,pi/4)
 if kind=='D':
  piece(red,(.267,-.34,1.5),(.19,.04,.061))
  piece(red,(.267,-.34,1.5),(.061,.04,.19))
  for side in [-1,1]:
   for j in range(18):
    a=j*pi/9
    face(dark,(side*.223+.183*sin(a),-.55,-.016+.173*cos(a)),(.043,.032,.083),.01,pi/2-a)
 if kind in 'MG':
  face(gold,(.47,-.503,.36),(.16,.07,.16),-1)
  for side in [-1,1]:face(gold,(side*.56,-.32,-.3),(.1,.1,.16),-1)
 if kind in 'PND':
  for j in range(3):piece(dark,(0,-.339,1.41-.22*j),(.075,.05,.075),-1)
 return p,rig.skeleton(p,parts),eyes,drops,brows,mouth,lip
