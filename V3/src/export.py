from pathlib import Path
import json
cut=[0,15,28,45,63,80,98,110]
titles=['Quy luật giao thừa','Chú giao pizza','Điều ước của An','Một năm hạnh phúc','Biến cố','Cái ôm cuối cùng','Người ở lại']
actions=[
'Đồng hồ trên tháp giữa phố tuyết.','Hai người chạy tìm nhau trước thời khắc giao thừa.','Vòng sáng khóa hai người trong cái ôm.','Đổi mùa, hai người vẫn cùng nhau đi biển.',
'Nam nhận pizza ở cửa.','Nam ngã vào chú giao pizza, hộp bánh văng ra.','Chú ngồi học bên Nam.','Cả hai chải răng cùng nhau.',
'An đứng trước cửa sổ rồi nhìn xuống.','Mẹ trực quầy cửa hàng.','An ngủ gật bên mâm cơm.','Ngày 31 tháng 12 được khoanh đỏ.',
'Kim giây chạm mốc 12.','An ôm mẹ, phép màu xuất hiện.','Hai mẹ con nấu ăn.','Mẹ chạy theo xe đạp của con.','Cả hai nhảy dưới mưa.','Mẹ đọc truyện bên giường.',
'Mẹ ho và đánh rơi cốc trà.','Mẹ nằm trên giường bệnh.','Bác sĩ cúi xuống bên An ngoài hành lang.','Lại đến ngày 31 tháng 12.','An gạt nước mắt và ngẩng lên.',
'An nhìn đồng hồ.','An dang tay về phía mẹ.','Đếm ngược trên mặt đồng hồ.','An ôm mẹ trên giường bệnh.','Vòng sáng đã tắt. Hình tối dần.',
'An ôm chiếc khăn của mẹ.','Bóng mẹ hiện dần sau lưng con.','Cắt sang hai bóng người ngắm pháo hoa.','Hiện câu kết.']
lines=[l.strip().split('|') for l in open('story.txt')]
assert len(lines)==len(actions)
def stamp(t):
 ms=round(1000*t)
 return f'00:{ms//60000:02d}:{ms//1000%60:02d},{ms%1000:03d}'
def time(t):return f'{t//60:02d}:{t%60:02d}'
with open('Kich-ban.md','w') as out:
 print('# Người cuối cùng bạn ôm\n\nBản dựng V3 · 110 giây · 9:16',file=out)
 for j,((a,s),visual) in enumerate(zip(lines,actions)):
  a=int(a);b=int(lines[j+1][0]) if j+1<len(lines) else 110
  if a in cut:print(f'\n## {cut.index(a)+1}. {titles[cut.index(a)]}\n\n| Mốc | Hình ảnh | Lời kể |\n|---|---|---|',file=out)
  print(f'| {time(a)}–{time(b)} | {visual} | {s} |',file=out)
 print('\n*Có những cái ôm kéo dài hơn cả một đời người.*',file=out)
with open('render/Loi-ke.srt','w') as out:
 for i,(a,b,words) in enumerate(json.load(open('audio/cues.json')),1):
  print(f"{i}\n{stamp(a)} --> {stamp(min(b,108.57))}\n{' '.join(words)}\n",file=out)
 print(f'{i+1}\n00:01:48,570 --> 00:01:50,000\nCó những cái ôm\nkéo dài hơn cả một đời người.\n',file=out)
