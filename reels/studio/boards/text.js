// يرندر كل عبارة على الشاشة PNG شفاف 1080x1920 (تشغيل: node text.js <out>)
const {chromium}=require('playwright');const fs=require('fs');const out=process.argv[2];
const f=w=>`@font-face{font-family:A;font-weight:${w};src:url(data:font/ttf;base64,${fs.readFileSync(__dirname+'/../al'+w+'.ttf').toString('base64')})}`;
const css=[700,800,900].map(f).join('')+`*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:transparent;font-family:A;direction:rtl;position:relative}
.t{position:absolute;left:50px;right:50px;text-align:center;transform:translateY(-50%);font-weight:900;color:#fff;line-height:1.28;white-space:nowrap;-webkit-text-stroke:16px #0b0d12;paint-order:stroke fill;filter:drop-shadow(0 8px 14px rgba(0,0,0,.55))}
y{color:#ffd23a}.chips{position:absolute;left:0;right:0;display:flex;gap:18px;justify-content:center;transform:translateY(-50%)}
.chips b{background:#0f1a2b;color:#fff;font-weight:800;font-size:42px;padding:14px 26px;border-radius:18px;border:3px solid #66b9ed}
.brand{position:absolute;top:228px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:16px;background:rgba(10,16,28,.82);padding:10px 28px;border-radius:40px;color:#fff;font-weight:800;font-size:38px;white-space:nowrap}
.card{position:absolute;left:70px;right:70px;background:#0b1424;border:5px solid #66b9ed;border-radius:44px;text-align:center;color:#fff;padding:26px 20px 34px;transform:translateY(-50%)}
.card .a{font-weight:900;font-size:78px;line-height:1.35}.card .n{direction:ltr;font-weight:900;font-size:112px;line-height:1.25;color:#ffd23a;white-space:nowrap}`;
const logo='<svg width="52" height="47" viewBox="230 180 824 730"><path d="M330,835 L644,262 L954,843" fill="none" stroke="#66b9ed" stroke-width="107" stroke-linecap="round" stroke-linejoin="round"/><path d="M690,411 L658,576 L773,562 L631,817 L663,651 L548,665 Z" fill="#f5ca6b"/></svg>';
const t=(y,s,h)=>`<div class="t" style="top:${y}px;font-size:${s}px">${h}</div>`;const L=1370;
const P={
hook:t(490,114,'3 مصادر كهرباء<br><y>وگاعد بالظلمة؟!</y>'),
w1:t(L,190,'وطنية'),w2:t(L,190,'مولّد'),w3:t(L,118,'<y>طاقة شمسية</y>'),
run:t(L,140,'تركض للبورد<br><y>بنص الليل!</y>'),
e1:t(L,104,'العيب مو بالكهرباء'),e2:t(L,140,'العيب <y>بالبورد!</y>'),
a0:t(L,140,'إحنا بـ<y>أركون</y>'),a1:t(L,128,'تنطينا <y>أحمالك</y>'),a2:t(L,190,'<y>نحسبها</y>'),
a3:t(480,122,'ونصمملك بورد<br><y>على گد بيتك</y>'),
chips:`<div class="chips" style="top:1400px"><b>ترقيم</b><b>ألوان أسلاك</b><b>فحص كامل</b></div>`,
s3:t(L,210,'<y>3</y> مصادر'),s4:t(L,210,'<y>4</y> مصادر'),n:t(560,165,'والبارد<br><y>منفصل</y>'),
sw:t(1440,180,'<y>يبدّل وحده</y>'),sit:t(1440,130,'وإنت ما تگوم<br><y>من مكانك!</y>'),
f1:t(L,200,'معمل؟'),f2:t(L,200,'مضخات؟'),f3:t(L,200,'محركات؟'),f4:t(L,140,'بورد السيطرة<br><y>علينا!</y>'),
i1:t(1440,110,'<y>بغداد وواسط</y><br>نجي وننصبه إلك'),d1:t(1440,110,'<y>باقي المحافظات</y><br>نوصله إلك'),
brand:`<div class="brand">${logo}<span>أركون للوحات الكهربائية</span></div>`,
card:`<div class="card" style="top:1450px"><div class="a">دز أحمالك واتساب</div><div class="n">0775 066 1620</div></div>`,
end:t(560,140,'ولا تضل<br><y>بالظلمة!</y>')};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k in P){await p.setContent(`<style>${css}</style>${P[k]}`);await p.evaluate(()=>document.fonts.ready);
const w=await p.evaluate(()=>Math.max(...[...document.querySelectorAll('.t,.chips b,.brand,.card .n')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return Math.max(1080-q.left,q.right)})));
if(w>1050)console.log('WIDE',k,w);
await p.screenshot({path:`${out}/${k}.png`,omitBackground:true})}await b.close()})();
