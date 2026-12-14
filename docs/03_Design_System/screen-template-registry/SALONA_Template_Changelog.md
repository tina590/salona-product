# SALONA Template Changelog

Version 1.0.0, 2026-12-14. Registry REG-05. Subject to final product owner approval.
References: Ch01 §6, Ch04 (Proposed), Ch05, Ch06, Ch07, Ch08, Ch09, Ch10 §8–10, §23 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 · REG-03 Tokens v1.0.0 · REG-04 Components v1.0.0 (pending approval).
Template IDs use the prefix **TP** with the brief's numbers (brief ST-01–ST-16 kept as aliases; decision SR-D01).
Application implementation and test evidence: **not available** (SR-D11). Nothing in this registry is marked passed.

| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0.0 | 2026-12-14 | First registry: 16 templates (TP-01–TP-16, brief ST-01–ST-16), universal shell, 12 anatomy regions, 6 header variants (HD-01–05 + outcome layout), 11 content types, 6 action regions, 3 density levels, 14-state matrix, 32 screen mappings, 14 journeys, 12 fictional fixtures, 8 anatomy rules. Design Center 1.6.0: section 24 Screen templates and the ScreenTemplateRegistry card; version history merged into section 17 (SR-D03). | Awaiting owner approval |

## Fixtures
Label shown everywhere they appear: **FICTIONAL TEST CONTENT — not production data**.

| ID | Fixture | Arabic | English | Tests |
|---|---|---|---|---|
| FX-01 | Long Arabic salon name | صالون لمسات الأميرة للعناية بالجمال والتجميل النسائي – فرع حي الملقا الشمالي | Lamasat Al-Amira Beauty & Women's Care Salon – North Al-Malqa Branch | Header truncation, card wrapping, 320 width |
| FX-02 | Mixed brands | صالون Blossom & Co للأظافر · منتجات L'Oréal Professionnel | Blossom & Co Nail Salon · L'Oréal Professionnel products | Bidi isolation of Latin inside Arabic (Ch08) |
| FX-03 | Price types | 80 ر.س · تبدأ من 250 ر.س · 200–350 ر.س تقريبًا · يُحدد السعر بعد الاستشارة · +50 ر.س | SAR 80 · From SAR 250 · About SAR 200–350 · Price set after consultation · +SAR 50 | Ch09 §9.1 price types; totals that are not final |
| FX-04 | Long service description | صبغة شعر كاملة بتقنية الألوان المتعددة مع حماية لفروة الرأس وعلاج مغذٍّ بعد الصبغة. تشمل الخدمة استشارة قصيرة لتحديد اللون المناسب، وقد تختلف المدة حسب طول الشعر وكثافته. | Full multi-tone hair colour with scalp protection and a nourishing after-colour treatment. Includes a short consultation to choose the shade; duration may vary with hair length and density. | Expand/collapse, three-line clamp |
| FX-05 | Missing photos | (no image) | (no image) | Image placeholder, no broken image, alt text |
| FX-06 | No reviews | 0 reviews | 0 reviews | Rating summary hidden or empty copy from Ch07 ES register |
| FX-07 | Many reviews | 4.8 · 1,248 | 4.8 · 1,248 | Number formatting, review list paging |
| FX-08 | No appointments | 0 upcoming, 0 previous | 0 upcoming, 0 previous | Bookings empty state with discovery action |
| FX-09 | Multiple bookings | 3 upcoming · 1 pending request · 5 previous | 3 upcoming · 1 pending request · 5 previous | Segment counts, status distinction |
| FX-10 | Long cancellation terms | نص تجريبي لشروط إلغاء طويلة تحددها سياسة الصالون، يُعرض قبل الالتزام ويمكن توسيعه لقراءة التفاصيل كاملة. | Sample long cancellation terms set by the salon's own policy, shown before commitment and expandable to read in full. | Terms visible before commitment (Ch06 §5.8); no invented policy |
| FX-11 | Authentication interruption | Session expires on the review step | Session expires on the review step | Re-authenticate and return to review; never auto-submit (Ch06 §5.6) |
| FX-12 | Unknown outcome | Network lost after submission | Network lost after submission | CR-SS-03 copy from Ch06 §7.13; no duplicate booking |
