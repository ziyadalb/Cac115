# مراجعة فاينل CSC115

صفحة مذاكرة تفاعلية لدروس `6. Repetition` و `7. Arrays` و `8. Strings` و `9. Functions` و `10. OOP`: شرح بسيط، ومختبرات تتبع الكود، وأسئلة اختيار وتتبع وكتابة، واختبار تجريبي. كل شي باللمس.

افتح `index.html` من الرابط المنشور، مو من تطبيق الملفات في الآيباد: تطبيق الملفات يعرضها بدون الأجزاء التفاعلية.

## الملفات

- `src/ideas_loops.py` و `src/ideas_arrays.py` و `src/ideas_core.py` (قبل تبدأ والنصوص والدوال) و `src/ideas_oop.py`: الشرح. كل فكرة خطوات، وكل خطوة نقطة وحدة. أنواع البلوكات مكتوبة في أول `ideas_core.py`.
- `src/lessons.py` و `src/lessons_loops.py` و `src/lessons_arrays.py` و `src/lessons_oop.py`: أسماء الأغلاط، والقاموس، وورقة الفخاخ، والمرجع، وعناوين المختبرات.
- `src/q_loops.py` و `src/q_arrays.py` و `src/q_strings.py` و `src/q_functions.py` و `src/q_oop.py` و `src/q_mixed.py`: الأسئلة، وكل سؤال معه طريقة إثبات جوابه.
- `src/labs/*.cpp`: برامج مختبر الغرف. و `src/laps_data.py`: برامج مختبر اللوب (الجدول اللي يتعبى صف صف).
- `tools/laps.py`: يحوّل تتبع gdb لخطوات الجدول، ويوقف البناء لو قيمة أو شرط أو مخرج ما طابق التشغيل الحقيقي.
- `src/app.js` و `src/app.css` و `src/page.html`: الصفحة. والرسومات في `src/figs.js`.
- `tools/trace.py`: يشغّل كل برنامج تحت gdb سطر سطر ويسجّل المتغيرات، والـobjects بصناديقها، وعلى أي object تشتغل كل دالة.
- `tools/verify.py`: يثبت جواب كل سؤال بالمترجم، ومعه كل مخرج وكل سطر «صح أو غلط» في الشرح، ويتأكد إن الأجوبة الصح موزعة على a و b و c و d.
- مكان الجواب الصح يتوزع وقت البناء (`arrange` في `src/qlib.py`)، فاكتب الصح أي مكان في الملف. وأسئلة الاختبارات تبقى بترتيب الورقة.
- `marks` في سؤال الكتابة: درجة لكل نقطة في قائمة التصحيح. والتوزيع تقديري.
- `tools/build.py`: يجمع كل شي في `index.html`.
- `tools/test_ui.js`: يفتح كل خطوة في الصفحة على أربع مقاسات، ويحل كل الأسئلة والاختبار التجريبي.

## إعادة البناء

```
python3 tools/verify.py      # g++ لازم يكون موجود
python3 tools/build.py       # gdb لازم يكون موجود
node tools/test_ui.js        # Playwright
```

لإضافة درس: أضف أفكاره في ملف `src/ideas_*.py` واربطه في `src/lessons.py`، وأسئلته في ملف جديد يستورد `qlib`، واستورده في `tools/verify.py` و `tools/build.py`، وأضف سطره في `CHAPS` أول `src/app.js`.
