const fs=require('fs'),{chromium}=require('playwright'),P=require('pptxgenjs');
const D=JSON.parse(fs.readFileSync('cv/d.json')),u=x=>x/144;
(async()=>{
const b=await chromium.launch(),pg=await b.newPage({viewport:{width:1920,height:1080}});
const shot=async(svg,f,w,h)=>{await pg.setViewportSize({width:w,height:h});await pg.setContent(`<body style="margin:0;background:transparent">${svg.replace('class="bg"','style="position:absolute;left:0;top:0"')}`);await pg.screenshot({path:f,omitBackground:true})};
for(const k in D.bg)await shot(D.bg[k],`cv/bg-${k}.png`,1920,/height="320"/.test(D.bg[k])?340:1080);
for(const k in D.pics)await shot(D.pics[k],`cv/pic-${k}.png`,516,616);
await b.close();
const p=new P();p.layout='LAYOUT_WIDE';p.title='สถานประกอบการที่ต้องการร่วมงานด้วย';
const H='Pridi',B='K2D',L=s=>s.split('<br>').map(x=>x.replace(/<[^>]+>/g,''));
const T=(s,t,x,y,w,h,px,o={})=>s.addText(t,{x:u(x),y:u(y),w:u(w),h:u(h),fontSize:px/2,fontFace:B,color:'1D2429',margin:0,valign:'top',isTextBox:true,lang:'th-TH',...o});
const slide=(k,dark)=>{const s=p.addSlide();s.background={color:dark?'0B0C0D':'FDFDFD'};const h=/height="320"/.test(D.bg[k])?340:1080;s.addImage({path:`cv/bg-${k}.png`,x:0,y:0,w:u(1920),h:u(h)});s.addNotes(D.notes[k]);return s};
let s=slide('cover',1);
T(s,'สถานประกอบการที่ต้องการ\nร่วมงานด้วย',108,400,1500,250,88,{fontFace:H,bold:true,color:'F6F7F7'});
T(s,'โดย\nนายสมปราชณ์ ปรียานนท์\nวิศวกรรมอิเล็กทรอนิกส์ ชั้นปีที่ 3',900,840,920,180,40,{align:'right',bold:true,color:'16191B'});
s=slide('list',1);
T(s,'สถานประกอบการที่สนใจ',108,96,1300,120,80,{fontFace:H,bold:true,color:'F6F7F7'});
D.C.forEach((q,i)=>{const x=[166,730,1294][i],c=q.c.slice(1),[a,z]=L(q.box);
s.addShape('roundRect',{x:u(x),y:u(280),w:u(460),h:u(600),fill:{color:c},rectRadius:u(52)});
s.addShape('rect',{x:u(x+56),y:u(332),w:u(348),h:u(300),fill:{color:'FDFDFD'}});
T(s,a,x+56,400,348,90,68,{fontFace:H,bold:true,color:c,align:'center'});T(s,z,x+56,505,348,50,30,{fontFace:H,color:c,align:'center'});
T(s,L(q.cap).join('\n'),x+20,660,420,130,42,{fontFace:H,color:'FDFDFD',align:'center'})});
let n=0;
for(const q of D.C){const c=q.c.slice(1),[a,z]=L(q.logo);
const mk=(suf,pic)=>{n++;const s=slide(q.i+suf);
T(s,a,30,58,370,70,52,{fontFace:H,bold:true,color:c,align:'center'});T(s,z,30,128,370,44,26,{fontFace:H,color:c,align:'center'});
T(s,q.name,480,44,1230,100,62,{fontFace:H,color:'FDFDFD'});T(s,String(n),1722,44,198,110,84,{fontFace:H,bold:true,color:'FDFDFD',align:'center'});
s.addImage({path:`cv/pic-${q.i}${pic}.png`,x:u(84),y:u(330),w:u(516),h:u(616),altText:q.alt[pic-1]});return s};
const bl=(arr,gap=2)=>arr.map(t=>({text:L(t).join(' '),options:{bullet:{indent:16},breakLine:true,paraSpaceAfter:gap}}));
const hd=t=>({text:t,options:{bold:true,breakLine:true,paraSpaceBefore:8}}),pl=t=>({text:t,options:{breakLine:true}});
s=mk('-1',1);T(s,[pl(L(q.intro).join(' ')),...bl(q.it),hd('สถานที่ตั้ง'),...bl(q.loc)],668,330,1170,660,36);
T(s,'ที่มา: '+q.src,668,1012,1170,40,24,{color:'56626A'});
s=mk('-2',2);T(s,q.i=='true'?'ตำแหน่งที่มีความสนใจในบริษัทนี้':'ตำแหน่งที่มีความสนใจในหน่วยงานนี้',668,285,1040,66,46,{fontFace:H,bold:true});
T(s,[pl(q.pos),hd('หน้าที่การทำงาน'),...bl(q.du,0),hd('ความสามารถที่จำเป็น'),...bl(q.sk,0)],668,358,1170,640,34);
T(s,'หน้าที่และความสามารถเป็นลักษณะงานทั่วไปของตำแหน่ง',668,1020,1170,40,24,{color:'56626A'});
s=mk('-3',1);T(s,'สิ่งที่ทำให้สนใจจะไปฝึกสหกิจศึกษา',668,400,1170,70,46,{fontFace:H,bold:true});T(s,bl(q.why,9),668,500,1170,400,36);}
await p.writeFile({fileName:'cv/slides.pptx'});
})()
