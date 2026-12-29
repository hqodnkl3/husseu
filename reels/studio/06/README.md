# ريلز 06: بزّونة مهندسة وخافت من البورد (ريلز الكتاب نفسه)
- `new.js`: مشاهد هذا الريلز. `build.py` يدمجها مع `m.js` و`r.html` و`r.js` من `../05` (انسخها إلى مجلد العمل أولاً) ويخرج `m6.js` و`r6.html` و`r6.js`. الناتج موجود هنا جاهزاً.
- المشاهد مكتوبة بزمن الصوت الأصلي q = t*1.12، والطول 36.7 ث.
- الرسم: `node r6.js v`، وبالتوازي `node h6.js v <من> <إلى>` (4 عمليات). `h6.js` يعيد رسم الموجود.
- الصوت: `ffmpeg -i voice.mp3 -af "rubberband=tempo=1.12:formant=preserved,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120" -ar 48000 -ac 1 v.wav` ثم `python3 a6.py`، ثم loudnorm بمستوى -14 وذروة -1.5.
- غير مرفوع عمداً: صفحات الكتاب (page/sheet/self/dol/build.png)، لقطات `clip/`، والفيديو النهائي لأنه يعرض صفحات. الخطوط والغلافان في `..`، و`node_modules` (three 0.170) يُنصّب.
