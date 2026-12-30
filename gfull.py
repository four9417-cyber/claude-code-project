import json,math
R='full/project/'
def gear(cx,cy,r,n,fill,hole,stroke='none',sw=0):
    p=[]
    for i in range(n):
        for d,k in((-.30,.80),(-.20,1),(.20,1),(.30,.80)):
            a=2*math.pi*(i+d)/n; p.append(f'{cx+r*k*math.cos(a):.0f} {cy+r*k*math.sin(a):.0f}')
    s=f'stroke="{stroke}" stroke-width="{sw}"'
    return f'<path d="M{" L".join(p)}Z" fill="{fill}" {s}/><circle cx="{cx}" cy="{cy}" r="{r*.42:.0f}" fill="{hole}" {s}/>'
# illustrations, 460x560
def art(k,c,d):
    sky=f'<rect width="460" height="560" fill="#CFE6F2"/>'
    dark='<rect width="460" height="560" fill="#13222E"/>'
    if k=='true1': b=sky+'<circle cx="360" cy="100" r="44" fill="#F9D777"/><path d="M0 330 H190 L150 380 Q90 450 0 460Z" fill="#4E9DBD"/><path d="M0 460 Q90 450 150 380 L190 330 H460 V560 H0Z" fill="#D8C49C"/><path d="M0 452 Q86 440 144 374 L188 322 H250" fill="none" stroke="#20303A" stroke-width="9"/>'+f'<rect x="226" y="190" width="196" height="142" fill="#F7F9FA"/><rect x="214" y="172" width="220" height="24" fill="{c}"/><rect x="250" y="226" width="46" height="40" fill="#7FB4CC"/><rect x="314" y="226" width="46" height="40" fill="#7FB4CC"/><rect x="372" y="256" width="34" height="76" fill="{d}"/>'
    if k=='true2': b=dark+''.join(f'<rect x="{x}" y="60" width="180" height="440" rx="8" fill="#2B3F4E"/>'+''.join(f'<rect x="{x+16}" y="{y}" width="148" height="40" rx="4" fill="#0C161E"/><circle cx="{x+34}" cy="{y+20}" r="7" fill="#5BE08B"/><circle cx="{x+56}" cy="{y+20}" r="7" fill="#F9D777"/><path d="M{x+80} {y+20} H{x+150}" stroke="#6E8798" stroke-width="6"/>' for y in range(82,480,58)) for x in(36,244))+'<path d="M126 470 C126 545 334 545 334 470" fill="none" stroke="#F5A33B" stroke-width="8"/>'
    if k=='osit1': b=sky+f'<path d="M0 440 H460 V560 H0Z" fill="#8DB97B"/><rect x="50" y="170" width="360" height="280" fill="#F7F9FA"/><rect x="36" y="146" width="388" height="30" fill="{c}"/>'+''.join(f'<rect x="{x}" y="{y}" width="50" height="44" fill="#7FB4CC"/>' for x in(76,152,258,334) for y in(204,278))+f'<rect x="196" y="352" width="68" height="98" fill="{d}"/><circle cx="36" cy="410" r="44" fill="#5F9550"/><circle cx="430" cy="414" r="40" fill="#5F9550"/>'
    if k=='osit2': b='<rect width="460" height="560" fill="#E3E9ED"/><rect y="420" width="460" height="140" fill="#B98B5E"/>'+f'<rect x="40" y="130" width="380" height="250" rx="16" fill="#33485A"/><rect x="62" y="156" width="230" height="190" rx="6" fill="#0D1B18"/><path d="M62 251 H292 M177 156 V346" stroke="#2F5C4C" stroke-width="3"/><path d="M62 251 Q91 170 120 251 T177 251 T234 251 T292 251" fill="none" stroke="#6DF0A4" stroke-width="7"/><circle cx="340" cy="190" r="24" fill="{c}"/><circle cx="340" cy="260" r="24" fill="#DCE4EA"/><circle cx="340" cy="328" r="16" fill="#F9D777"/><rect x="110" y="446" width="190" height="66" rx="6" fill="#1F7A4C"/><rect x="180" y="460" width="50" height="38" fill="#16222B"/><path d="M330 360 Q440 430 250 470" fill="none" stroke="#20303A" stroke-width="7"/>'
    if k=='nbtc1': b=sky+f'<path d="M0 440 Q230 380 460 440 V560 H0Z" fill="#8DB97B"/><path d="M230 90 L140 450 M230 90 L320 450 M206 190 H254 M184 280 H276 M162 370 H298 M206 190 L276 280 M254 190 L184 280 M184 280 L298 370 M276 280 L162 370" stroke="{d}" stroke-width="11" fill="none"/><circle cx="230" cy="86" r="17" fill="{c}"/><path d="M180 40 Q150 86 180 132 M280 40 Q310 86 280 132 M140 14 Q88 86 140 158 M320 14 Q372 86 320 158" stroke="{c}" stroke-width="10" fill="none"/>'
    if k=='nbtc2': b=dark+f'<rect x="34" y="110" width="392" height="300" rx="16" fill="#2B3F4E"/><rect x="56" y="134" width="348" height="222" fill="#081218"/><path d="M56 208 H404 M56 282 H404 M143 134 V356 M230 134 V356 M317 134 V356" stroke="#24404C" stroke-width="3"/><path d="M56 334 L96 326 L116 334 L136 220 L156 332 L200 326 L222 334 L244 160 L266 334 L306 328 L324 270 L342 334 L404 328" fill="none" stroke="#F9D777" stroke-width="7"/><circle cx="90" cy="384" r="12" fill="{c}"/><circle cx="130" cy="384" r="12" fill="#5BE08B"/><rect x="190" y="410" width="80" height="60" fill="#2B3F4E"/><rect x="130" y="466" width="200" height="22" rx="8" fill="#51697A"/>'
    return b
def frame(k,c,d,alt):
    return f'<svg aria-label="{alt}" width="516" height="616" viewBox="-28 -28 516 616" style="position:absolute;left:84px;top:330px"><defs><clipPath id="c"><rect width="460" height="560" rx="44"/></clipPath></defs><rect x="-28" y="-28" width="516" height="616" rx="64" fill="{c}"/><g clip-path="url(#c)">{art(k,c,d)}</g></svg>'
css='''
section{background:#FDFDFD;color:#1D2429;font-family:'K2D',Tahoma,sans-serif;font-size:36px;line-height:1.42;box-sizing:border-box}
section.black{background:#0B0C0D;color:#F6F7F7}
h1,h2,h3,.badge,.logo{font-family:'Pridi',Tahoma,sans-serif;margin:0}
p{margin:0}
.bg{position:absolute;left:0;top:0}
.name{position:absolute;left:480px;top:48px;width:1230px;font-size:62px;line-height:1.3;font-weight:500;color:#FDFDFD}
.badge{position:absolute;left:1722px;top:48px;width:198px;text-align:center;font-size:84px;line-height:1.2;font-weight:700;color:#FDFDFD}
.logo{position:absolute;left:30px;top:62px;width:370px;text-align:center;font-size:52px;line-height:1.15;font-weight:700}
.logo span{font-size:26px;font-weight:500}
.body{position:absolute;left:668px;width:1170px}
.body h3{font-size:46px;line-height:1.35;font-weight:600;margin-bottom:12px}
.lab{font-weight:600}
.body ul{margin:4px 0 0;padding-left:50px}
.body li{margin-bottom:4px}
.gap{margin-top:26px}
.why li{margin-bottom:18px}
.src{position:absolute;left:668px;top:1012px;width:1170px;font-size:24px;line-height:1.4;color:#56626A}
.pick{position:absolute;top:280px;width:460px;height:600px;box-sizing:border-box;border-radius:52px;padding:52px 56px;color:#FDFDFD}
.pick .box{width:348px;height:300px;box-sizing:border-box;background:#FDFDFD;padding-top:86px;text-align:center;font-family:'Pridi',Tahoma,sans-serif;font-size:68px;font-weight:700;line-height:1.2}
.pick .box span{font-size:30px;font-weight:500}
.pick .cap{margin-top:28px;text-align:center;font-family:'Pridi',Tahoma,sans-serif;font-size:42px;line-height:1.35;font-weight:500}
'''
S={}
def add(i,cls,b,n): S[i]=f'<section id="{i}"{cls}>\n{b}\n<aside>{n}</aside>\n</section>\n'
chip='<rect width="360" height="300" fill="#12301F"/><path d="M0 60 H110 V120 M0 240 H130 V180 M360 50 H250 V110 M360 220 H240 V190 M180 0 V90 M180 300 V200" stroke="#C99A3B" stroke-width="9" fill="none"/><rect x="100" y="90" width="160" height="115" rx="8" fill="#0D1216"/><circle cx="122" cy="112" r="8" fill="#6B7780"/>'
wave='<rect width="360" height="300" fill="#0C2738"/><path d="M0 75 H360 M0 150 H360 M0 225 H360 M90 0 V300 M180 0 V300 M270 0 V300" stroke="#1E4A62" stroke-width="3"/><path d="M0 150 Q45 20 90 150 T180 150 T270 150 T360 150" stroke="#62D8F2" stroke-width="10" fill="none"/>'
fib='<rect width="360" height="300" fill="#1C1230"/>'+''.join(f'<path d="M-10 {y} C140 {y} 160 {40+i*38} 330 {40+i*38}" stroke="{c}" stroke-width="9" fill="none"/><circle cx="330" cy="{40+i*38}" r="12" fill="#FFF3CF"/>' for i,(y,c) in enumerate([(120,'#F5A33B'),(134,'#F2647A'),(148,'#62D8F2'),(162,'#5BE08B'),(176,'#B48CF2'),(190,'#F9D777')]))
ph=lambda a,x,y,r:f'<g transform="translate({x} {y}) rotate({r})"><rect x="-6" y="10" width="400" height="345" fill="#4C5052"/><rect width="392" height="338" fill="#F4F4F2"/><g transform="translate(16 14)">{a}</g></g>'
add('cover',' class="black"',f'<svg class="bg" data-alt="decorative" width="1920" height="1080" viewBox="0 0 1920 1080">{gear(1620,20,190,12,"#B9BDBF","#0B0C0D")}{gear(1885,230,150,10,"#8F9496","#0B0C0D")}{ph(chip,60,30,-9)}{ph(wave,500,-40,4)}{ph(fib,930,-20,-3)}<path d="M0 690 Q420 830 900 690 T1920 690 V1080 H0Z" fill="#55585A"/><path d="M0 720 Q420 860 900 720 T1920 720 V1080 H0Z" fill="#FDFDFD"/>{gear(190,960,120,12,"none","none","#A9AFB2",4)}{gear(400,930,95,10,"none","none","#A9AFB2",4)}{gear(570,1010,75,9,"none","none","#A9AFB2",4)}</svg><h1 style="position:absolute;left:108px;top:400px;width:1500px;font-size:88px;line-height:1.4;font-weight:600">สถานประกอบการที่ต้องการ<br>ร่วมงานด้วย</h1><p style="position:absolute;left:900px;top:840px;width:920px;text-align:right;font-size:40px;line-height:1.4;font-weight:600;color:#16191B">โดย<br>นายสมปราชณ์ ปรียานนท์<br>วิศวกรรมอิเล็กทรอนิกส์ ชั้นปีที่ 3</p>','สวัสดีครับ ผมนายสมปราชณ์ ปรียานนท์ ขอนำเสนอสถานประกอบการที่ต้องการร่วมงานด้วย')
C=[
dict(i='true',c='#D0182B',d='#8E0D1B',l='#F7A8A8',name='TRUE Internet Corporation',logo='TRUE<br><span>Internet Corporation</span>',cap='TRUE Internet<br>Corporation',box='TRUE<br><span>Internet</span>',
 intro='บริษัท ทรู อินเทอร์เน็ต คอร์ปอเรชั่น จำกัด เป็นองค์กรขนาดใหญ่<br>ทุนจดทะเบียน 9,600 ล้านบาท ให้บริการอินเทอร์เน็ตและสื่อสารข้อมูล<br>บริการหลักได้แก่',
 it=['อินเทอร์เน็ตความเร็วสูง : สำหรับบ้านและธุรกิจ','สื่อสารข้อมูล : โซลูชันสำหรับองค์กร','เคเบิลใต้น้ำ SJC2 : เชื่อมต่อระหว่างประเทศ'],
 loc=['Submarine Cable Landing Station Songkhla จ.สงขลา<br>(ที่อยู่ละเอียดต้องสอบถามบริษัท)','สำนักงานใหญ่ : ถ.รัชดาภิเษก เขตห้วยขวาง กรุงเทพฯ'],
 pos='ดูแลระบบสถานีเคเบิลใต้น้ำ',du=['เฝ้าดูการทำงานของระบบเคเบิลใต้น้ำ','ตรวจเช็กอุปกรณ์รับส่งสัญญาณ','ตรวจเช็กไฟสำรอง แบตเตอรี่ และเครื่องกำเนิดไฟฟ้า','บันทึกผลและแจ้งเหตุขัดข้อง'],
 sk=['มีความรู้ด้านไฟฟ้าและอิเล็กทรอนิกส์','เข้าใจพื้นฐานใยแก้วนำแสง','ใช้เครื่องมือวัดทางไฟฟ้าได้','ทำงานกับไฟฟ้าอย่างปลอดภัย'],
 why=['ได้เรียนรู้ระบบสื่อสารผ่านใยแก้วนำแสง','ได้นำพื้นฐานไฟฟ้าจาก ปวช. มาใช้ในงานจริง','ได้ฝึกแก้ปัญหากับระบบที่ใช้งานจริง','ทำโครงงานเตือนอุณหภูมิและความชื้นด้วย ESP32 ได้'],src='data.creden.co; submarinenetworks.com',alt=('ภาพวาดสถานีเคเบิลใต้น้ำริมทะเล','ภาพวาดตู้อุปกรณ์สื่อสารและสายใยแก้วนำแสง')),
dict(i='osit',c='#0B66AE',d='#083F78',l='#7FD3EC',name='OSIT ม.สงขลานครินทร์',logo='OSIT<br><span>ม.สงขลานครินทร์</span>',cap='OSIT<br>ม.สงขลานครินทร์',box='OSIT<br><span>PSU</span>',
 intro='สำนักเครื่องมือวิทยาศาสตร์และการทดสอบ (OSIT)<br>เป็นหน่วยงานระดับสำนักในมหาวิทยาลัยสงขลานครินทร์<br>เริ่มจากศูนย์บำรุงรักษาเครื่องมือ ปี 2528 บริการหลักได้แก่',
 it=['งานทดสอบ : ทดสอบและวิเคราะห์ตัวอย่าง','งานเครื่องมือ : ให้ใช้เครื่องมือวิทยาศาสตร์','งานซ่อมบำรุง : ซ่อมและดูแลเครื่องมือ','งานอบรม : สอนการใช้และบำรุงรักษาเครื่องมือ'],
 loc=['ชั้น 1 อาคารบริหารวิชาการรวม ม.สงขลานครินทร์<br>อ.หาดใหญ่ จ.สงขลา'],
 pos='ซ่อมบำรุงเครื่องมือวิทยาศาสตร์',du=['ตรวจหาสาเหตุอาการเสียของเครื่องมือ','ซ่อมและเปลี่ยนอะไหล่','บำรุงรักษาเครื่องมือตามรอบ','ทดสอบเครื่องและบันทึกผล'],
 sk=['อ่านวงจรและ Datasheet ได้','ใช้มัลติมิเตอร์และออสซิลโลสโคปได้','บัดกรีอุปกรณ์อิเล็กทรอนิกส์ได้','มีความละเอียดรอบคอบ'],
 why=['ได้ฝึกตรวจซ่อม ซึ่งเป็นทักษะที่ต้องพัฒนา','ได้ใช้เครื่องมือวัดให้คล่องขึ้น','ได้รู้จักเครื่องมือวิทยาศาสตร์หลายชนิด','เป็นหน่วยงานของรัฐ ตรงกับเป้าหมายอาชีพ'],src='osit.psu.ac.th',alt=('ภาพวาดอาคารสำนักงาน','ภาพวาดออสซิลโลสโคปและแผงวงจร')),
dict(i='nbtc',c='#6B3FC4',d='#43208F',l='#D9A8F0',name='สำนักงาน กสทช. ภาค 4',logo='กสทช.<br><span>ภาค 4 สงขลา</span>',cap='สำนักงาน กสทช.<br>ภาค 4',box='กสทช.<br><span>NBTC</span>',
 intro='สำนักงาน กสทช. ภาค 4 เป็นสำนักงานส่วนภูมิภาคของรัฐ<br>ที่กำกับดูแลวิทยุ โทรทัศน์ และโทรคมนาคม<br>เขตสงขลาดูแล 5 จังหวัด งานหลักได้แก่',
 it=['กำกับดูแล : การใช้คลื่นความถี่ในพื้นที่','ตรวจสอบ : ค้นหาและแก้ปัญหาสัญญาณรบกวน'],
 loc=['เลขที่ 89/1 หมู่ 1 ต.ทุ่งตำเสา อ.หาดใหญ่ จ.สงขลา 90115'],
 pos='ตรวจสอบคลื่นความถี่',du=['วัดและตรวจสอบคลื่นความถี่','หาแหล่งสัญญาณรบกวน','ออกตรวจสอบในพื้นที่','จัดทำรายงานผลการตรวจ'],
 sk=['มีพื้นฐานระบบสื่อสารไร้สาย','ใช้เครื่องมือวัดสัญญาณได้','วิเคราะห์ข้อมูลได้','สื่อสารและทำงานเป็นทีมได้'],
 why=['ได้เรียนรู้ระบบสื่อสารไร้สาย','ได้ฝึกวัดและวิเคราะห์สัญญาณ','ได้เห็นการทำงานในพื้นที่จริง','เป็นหน่วยงานของรัฐ ตรงกับเป้าหมายอาชีพ'],src='region4.nbtc.go.th; nbtc.go.th',alt=('ภาพวาดเสาส่งสัญญาณวิทยุ','ภาพวาดเครื่องวิเคราะห์สเปกตรัมคลื่นความถี่'))]
add('list',' class="black"',f'<svg class="bg" data-alt="decorative" width="1920" height="1080" viewBox="0 0 1920 1080">{gear(1620,20,170,12,"#B9BDBF","#0B0C0D")}{gear(1885,200,135,10,"#8F9496","#0B0C0D")}<path d="M0 990 Q300 1120 800 1010 T1500 880 T1920 960 V1080 H0Z" fill="#55585A"/></svg><h2 style="position:absolute;left:108px;top:96px;width:1300px;font-size:80px;line-height:1.35;font-weight:600">สถานประกอบการที่สนใจ</h2>'+''.join(f'<div class="pick" style="left:{x}px;background:{q["c"]}"><p class="box" style="color:{q["c"]}">{q["box"]}</p><p class="cap">{q["cap"]}</p></div>' for x,q in zip((166,730,1294),C)),'ผมสนใจ 3 แห่งในสงขลา คือ ทรู อินเทอร์เน็ต สถานีเคเบิลใต้น้ำ, OSIT ของ ม.อ. และสำนักงาน กสทช. ภาค 4')
n=0
ul=lambda x:'<ul>'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
for q in C:
    c,d,l=q['c'],q['d'],q['l']
    def pg(suf,k,alt,top,body,src,note):
        global n;n+=1
        fs=' style="font-size:56px"' if 0 else ''
        add(q['i']+suf,'',f'<svg class="bg" data-alt="decorative" width="1920" height="320" viewBox="0 0 1920 320"><path d="M380 0 H1920 V236 Q1500 170 1050 220 T400 236Z" fill="{l}"/><path d="M380 0 H1920 V206 Q1500 140 1050 190 T400 206Z" fill="{c}"/><path d="M0 0 H396 L474 256 L0 330Z" fill="{d}"/><path d="M0 0 H372 L434 228 L0 296Z" fill="#FDFDFD"/><path d="M1722 0 H1920 V190 L1821 272 L1722 190Z" fill="{d}"/></svg><p class="logo" style="color:{c}">{q["logo"]}</p><h2 class="name">{q["name"]}</h2><p class="badge">{n}</p>{frame(k,c,d,alt)}<div class="body" style="top:{top}px">{body}</div>'+(f'<p class="src">{src}</p>' if src else ''),note)
    pg('-1',q['i']+'1',q['alt'][0],330,f'<p>{q["intro"]}</p>{ul(q["it"])}<p class="lab gap">สถานที่ตั้ง</p>{ul(q["loc"])}','ที่มา: '+q['src'],f'{q["name"]} '+'ให้บริการหลักคือ '+' '.join(x.split(' : ')[0] for x in q['it']))
    pg('-2',q['i']+'2',q['alt'][1],290,f'<h3>ตำแหน่งที่มีความสนใจในบริษัทนี้</h3><p>{q["pos"]}</p><p class="lab" style="margin-top:12px">หน้าที่การทำงาน</p>{ul(q["du"])}<p class="lab" style="margin-top:12px">ความสามารถที่จำเป็น</p>{ul(q["sk"])}'.replace('ในบริษัทนี้','ในบริษัทนี้' if q['i']=='true' else 'ในหน่วยงานนี้'),'หน้าที่และความสามารถเป็นลักษณะงานทั่วไปของตำแหน่ง',f'ตำแหน่งที่ผมสนใจคือ{q["pos"]} หน้าที่หลักคือ '+' '.join(q['du']))
    pg('-3',q['i']+'1',q['alt'][0],400,f'<h3 style="margin-bottom:28px">สิ่งที่ทำให้สนใจจะไปฝึกสหกิจศึกษา</h3><div class="why">{ul(q["why"])}</div>','','เหตุผลที่สนใจคือ '+' '.join(q['why'])+(' ขอบคุณครับ' if q['i']=='nbtc' else ''))
G="https://fonts.googleapis.com/css2?family="
P='Pridi:wght@500;600;700';K='K2D:wght@400;600'
for k,v in S.items(): open(R+f'slides/{k}.html','w').write(v)
open(R+'deck.css','w').write(css)
json.dump({"v":5,"createdOnFiles":{"v":1,"at":"2026-12-30T04:20:00Z"},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},"title":"สถานประกอบการที่ต้องการร่วมงานด้วย (แบบเต็ม)","cover":"cover","order":list(S),"sections":{"s1":{"description":"ปกและสถานประกอบการที่สนใจ","start":"cover"},"s2":{"description":"TRUE Internet Corporation","start":"true-1"},"s3":{"description":"OSIT ม.สงขลานครินทร์","start":"osit-1"},"s4":{"description":"สำนักงาน กสทช. ภาค 4","start":"nbtc-1"}},"faces":{"pridi":{"family":"Pridi","href":G+P+"&display=swap"},"k2d":{"family":"K2D","href":G+K+"&display=swap"}},"designSystems":[]},open(R+'deck.json','w'),ensure_ascii=False,indent=1)
open('prev/p.html','w').write(f'<!DOCTYPE html><html lang=th><meta charset=utf-8><link rel=stylesheet href="{G}{P}&family={K}&display=swap"><style>body{{margin:0}}section{{position:relative;width:1920px;height:1080px;overflow:hidden}}aside{{display:none}}{css}</style>'+''.join(S.values()))
