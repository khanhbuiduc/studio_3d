from pathlib import Path
import csv,json,soundfile as sf,numpy as np
from scipy.signal import butter,sosfilt
root=Path(__file__).resolve().parents[1]
rows=list(csv.reader((root/'story.tsv').open(),delimiter='|'))
length=94;sr=48000
titles=['Chiếc bánh còn nóng','Tiệm Đồng Hồ','Một miếng duy nhất','Món quà chưa đến','Ngày bố về sớm','Mẩu giấy năm xưa','Ăn giúp con']
starts=[0,13.7,27,40.5,55,72,84]
def stamp(t):
 n=int(round(1000*t))
 return f'00:{n//60000:02d}:{n//1000%60:02d},{n%1000:03d}'
def clock(t):return stamp(t)[3:-2].replace(',','.')
intro="""# Đơn hàng trễ mười năm

**Phim hoạt hình dọc · 94 giây · 7 phần · 27 cảnh**

Một cậu bé đặt cho bố chiếc bánh bằng tiền trong heo đất. Tiệm giữ đơn suốt mười năm. Đến đúng hôm bố mất việc, cậu nhận lại cả chiếc bánh lẫn một cách rất trẻ con để bố chịu ăn.

**Luật của tiệm** — Người mua chọn món. Chiếc đồng hồ của tiệm chọn lúc người nhận cần món quà nhất.

**Diễn xuất** — Bố nói “Bố ăn ở chỗ làm rồi” hai lần. Lần đầu bố nói nhanh như đang dỗ con, lần sau ngập ngừng, tránh ánh mắt Nam. Giữ nguyên trục máy, tay đặt trên lưng ghế ở cả hai lần. Khi Nam nói “con ăn không hết”, cậu không nhìn bố mà chăm chú chia bánh.

**Nhịp màu** — Hiện tại xanh mưa, hồi tưởng vàng mật ong. Ánh đèn bàn ấm lại khi hộp bánh mở ra. Giữ âm thanh mộc ở đoạn bố báo mất việc.

**Giọng đọc thử** — Thiện Minh kể chuyện, Hải Đăng đọc Nam lớn, Phạm Tuyên đọc người giao hàng, Thanh Bình đọc bố, Trúc Ly đọc lời trong mảnh giấy của Nam nhỏ. Vai Nam nhỏ dùng giọng nữ đọc thay.

"""
lines=[intro];cues=[];timing=[];dialogue=np.zeros(sr*length);score=np.zeros_like(dialogue);fx=np.zeros_like(dialogue)
rng=np.random.default_rng(122)
def note(t,n,amp=.04,dur=1.4,arr=score):
 idx=round(t*sr)
 x=np.arange(min(int(dur*sr),len(arr)-idx))/sr
 ph=x*2*np.pi*440*2**((n-69)/12)
 arr[idx:idx+len(x)]+=amp*(np.sin(ph)+.23*np.sin(ph*2.003)+.07*np.sin(ph*3.035))*np.minimum(1,x*180)*np.exp(-5.7*x/dur)
def sound(t,d,v,hz):
 i=round(t*sr)
 x=np.arange(round(sr*d))/sr
 noise=sosfilt(butter(3,hz,fs=sr,output='sos'),rng.standard_normal(len(x)))
 fx[i:i+len(x)]+=noise*v*np.exp(-3*x/d)*np.minimum(1,x*215)
for i,(a,role,text,action,foley) in enumerate(rows):
 a=float(a);b=float(rows[i+1][0]) if i+1<len(rows) else length
 assert a<b and round(a*30)==a*30
 if a in starts:
  part=starts.index(a)+1
  lines.append(f'\n## {part}. {titles[part-1]}\n\n| Thời gian | Hình và diễn xuất | Lời | Âm thanh |\n|---|---|---|---|')
 lines.append(f'| {clock(a)}–{clock(b)} | {action} | **{role}** {text} | {foley} |')
 span=0
 if text:
  w,h=sf.read(root/'audio'/f'{i:02}.wav')
  assert h==sr and w.ndim==1
  idx=round((a+.12)*sr)
  span=len(w)/sr
  assert span<=b-a-.17,(i,span,b-a)
  rms=np.sqrt(np.mean(w*w))
  w*=min(.78/max(abs(w)),.126/max(.001,rms))
  dialogue[idx:idx+len(w)]+=w
  words=text.split()
  groups=max(1,round(len(words)/4))
  for j in range(groups):
   left=round(j*len(words)/groups);right=round((j+1)*len(words)/groups)
   beg=a+.12+span*left/len(words);end=a+.12+span*right/len(words)
   if j+1==groups:end=min(b-.03,end+.16)
   cues.append((beg,end,' '.join(words[left:right])))
 timing.append([part,i+1,int(round(a*30))+1,int(round(b*30)),a,b,role,text,round(span,2),round(b-a-span,2),action,foley])
lines.append("""
## Chuẩn bị dựng

- Tạo hai phiên bản Nam với cùng một lọn tóc cam bên trái. Nam nhỏ cao ngang vai bố, Nam lớn gần bằng bố. Hai bản bố giữ chung áo khoác xám, bản lớn tuổi thêm tóc bạc hai bên mai.
- Dùng lại khung cửa và hộp bánh từ V3. Làm thêm chiếc đĩa sứt, bảng đo chiều cao, phiếu cũ, heo đất và con mèo. Chỉ cần ba không gian chính gồm cửa nhà, bàn ăn và quầy bánh.
- Trên phiếu viết **Người đặt · Nam, 8 tuổi** và **Người nhận · Bố**. Dùng chữ hậu kỳ. Giữ một nửa dưới tờ giấy bị ngón tay che cho đến giây 24.
- Mẩu giấy cuối phim phải nằm dưới nắp hộp từ cảnh đầu. Không để khán giả đọc trước giây 79. Dòng ghi tay là “Nếu bố bảo ăn rồi, anh cứ nói là con ăn không hết.”
- Bánh được chia tám miếng. Nam đưa bố hai miếng vẫn dính phô mai, giữ một miếng nhỏ. Không thêm lời kết sau “Để bố ăn giúp”.
- Bản nghe là bản thử nhịp thoại, có nhạc và một số tiếng động mô phỏng. Cột âm thanh mô tả cả những hiệu ứng dự kiến thu khi dựng phim.
""")
(root/'Kich-ban-V4.md').write_text('\n'.join(lines))
with (root/'render/Canh-quay.csv').open('w',encoding='utf-8-sig') as f:
 writer=csv.writer(f);writer.writerow(['Phần','Cảnh','Khung đầu','Khung cuối','Giây đầu','Giây cuối','Vai','Lời','Độ dài thoại','Thời gian còn lại','Hình','Âm thanh']);writer.writerows(timing)
with (root/'render/V4.srt').open('w') as f:
 for i,(a,b,text) in enumerate(cues,1):print(f'{i}\n{stamp(a)} --> {stamp(b)}\n{text}\n',file=f)
for lo,hi,step,pattern in [(1,4.7,.38,[62,69,74,78]),(7.38,26,.42,[62,69,74,78,76,69,67,71]),(27,34,.71,[59,66,71,74,73,66]),(40.5,58,.52,[55,62,71,74,57,64,69,73]),(72.6,83,.68,[59,66,71,74,73,66]),(87.9,93,.59,[62,69,74,78,76,69,74,74])]:
 for i,t in enumerate(np.arange(lo,hi,step)):
  n=pattern[i%len(pattern)]
  note(t,n,.037,step*4.4)
  if i%4==0:note(t,n-12,.034,step*5)
for t in [.04,93.14]:
 note(t,81,.055,.56,fx);note(t+.28,76,.046,.58,fx)
for t in np.arange(16.9,20.4,.49):sound(t,.045,.092,5300)
for i in range(7):
 t=41.35+i*.13;note(t,86+i%3,.061,.24,fx);sound(t,.031,.08,5600)
for t in [10.4,20.5,55.12,72.1,75.6,84.7]:sound(t,.39,.026,3600)
for t in [36.22,36.49,36.74]:note(t,33,.084,.34,fx)
for t in [31.2,68.51,90.16]:sound(t,.34,.12,530)
for name,w in [('Thoai',dialogue),('Nhac',score),('Hieu-ung',fx),('Doc-thu-V4',dialogue+score+fx)]:
 w=w.copy();w*=min(1,.92/max(abs(w)))
 sf.write(root/'render'/f'{name}.wav',w,sr)
print(len(timing),len(cues),len(dialogue)/sr)
