# ورشة آركون: أداة المستخدم (خاصة به)
slug: `5d55dcb6-28dc-4d0c-ba1e-c5a99d5e1c3e`. المصدر `panel/index.html`. القراءة والكتابة بأدوات claude-artifacts (`db_list`, `db_get`, `db_write` مع `ifVersion`). الملفات بـ `upload_asset`، ويُحفظ `opaque_id` في `media` و`thumb`.

## البيانات
- `items/{id}`: type (reel|post|story)، title، at (ISO بتوقيت +03:00)، status (making|ready|changing|published|dropped)، media، thumb، caption، note، url، publishedAt.
- `stats/{reel_id}`: title، posted، read، len، views، viewers، avg، likes، comments، curve[] (نسبة لكل ثانية)، history[[ساعات، مشاهدات]]، main، weak.
- `approvals/{id}`: title، detail، options[{title,detail}]، item، status (pending|approved|rejected|changes)، answer، fallback، at.
- `orders/{id}`: text، kind، ref، at، status (new|doing|done)، reply.
- `meta/state`: updated، now (كلام البزونة)، followers، credits، finding، lessons[]، jobs[{at,text}]، log[{at,text}] (آخر 12)، trigger.

- `meta/live`: at، followers. تكتبه الصفحة نفسها.

## التحديث الحي
الصفحة وهي مفتوحة تشغّل n8n `xW06RVywbFVq59jF` (قراءة فقط، Manual) كل 5 دقائق وتكتب `stats` و`meta/live`. لا تعمل والصفحة مغلقة. نقطة المنحنى = الطول ÷ 40. الريلز الجديد يُضاف وحده بعنوان من أول سطر بالوصف؛ حسّن العنوان عند المرور. لا تكتب أرقام مشاهدات داخل `finding` لأنها تتقادم. اقرأ الإصدار قبل كل كتابة في stats لأن الصفحة تكتب أيضاً.

## مع كل مهمة (تذكير، تحليل، إنتاج، أمر)
1. اقرأ `orders` بحالة new وقرارات `approvals`، ونفّذها ورد عليها. الأوامر من المستخدم نفسه، لكن أي حذف نهائي أو دفع أو نشر بيانات خاصة يُسأل عنه في المحادثة.
2. حدّث `items` (المنشور والقادم)، و`stats` بعد كل قراءة، و`jobs` لليومين القادمين.
3. حدّث `meta/state`: updated وnow وlog وcredits.
4. «نشرته» من الأداة = فحص الظهور (JjEqBXyL8P7oAZRj) ثم تحليل الريلز بعد 2.5 ساعة.
5. حزم اليوم التالي تُرفع إلى الأداة مع طلب موافقة. إذا لم يجب، يُنفَّذ `fallback`.
لا تُرفع صفحات الكتاب أو بيانات الدفع أو أي رمز إلى الأداة.
