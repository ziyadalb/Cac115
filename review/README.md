# مراجعة CSC115: النصوص والدوال

صفحة مذاكرة تفاعلية لدرسي `8. Strings` و `9. Functions`: شرح بسيط، ومختبرات تتبع الكود، وأسئلة اختيار وتتبع وكتابة، واختبار تجريبي. كل شي باللمس.

افتح `index.html` من الرابط المنشور، مو من تطبيق الملفات في الآيباد: تطبيق الملفات يعرضها بدون الأجزاء التفاعلية.

## الملفات

- `src/lessons.py`: الشرح، وأسماء الأغلاط، والقاموس، وورقة الفخاخ، والمرجع.
- `src/q_strings.py` و `src/q_functions.py` و `src/q_mixed.py`: الأسئلة، وكل سؤال معه طريقة إثبات جوابه.
- `src/labs/*.cpp`: برامج مختبر الغرف.
- `src/app.js` و `src/app.css` و `src/page.html`: الصفحة.
- `tools/trace.py`: يشغّل كل برنامج تحت gdb سطر سطر ويسجّل المتغيرات.
- `tools/verify.py`: يثبت جواب كل سؤال بالمترجم.
- `tools/build.py`: يجمع كل شي في `index.html`.
- `tools/test_ui.js`: يفتح الصفحة في متصفح ويحل كل الأسئلة.

## إعادة البناء

```
python3 tools/verify.py      # g++ لازم يكون موجود
python3 tools/build.py       # gdb لازم يكون موجود
node tools/test_ui.js        # Playwright
```

لإضافة درس: أضف أفكاره في `src/lessons.py`، وأسئلته في ملف جديد يستورد `qlib`، واستورده في `tools/verify.py` و `tools/build.py`.
