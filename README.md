# 🩺 AI Symptom Checker — مدقق الأعراض الذكي

مشروع جامعي: نظام ذكاء اصطناعي لتحليل الأعراض الطبية باللغتين العربية والإنجليزية.

---

## 🚀 طريقة التشغيل (3 خطوات بس)

### 1. تثبيت المكتبات
```bash
pip install -r requirements.txt
```

### 2. تشغيل الخادم
```bash
python app.py
```

### 3. فتح الواجهة
افتح ملف `frontend/index.html` في المتصفح

---

## 📁 هيكل المشروع

```
ai-symptom-chat/
│
├── app.py              ← الخادم (Flask API)
├── model.py            ← نموذج الذكاء الاصطناعي
├── data.py             ← بيانات الأمراض والتفسيرات
├── utils.py            ← معالجة النصوص (عربي/إنجليزي)
├── questions.py        ← نظام الأسئلة التوضيحية
├── dataset.csv         ← بيانات التدريب
├── requirements.txt    ← المكتبات المطلوبة
│
└── frontend/
    └── index.html      ← واجهة الشات
```

---

## 🧠 كيف يعمل النظام؟

1. المستخدم يكتب أعراضه (عربي أو إنجليزي)
2. النظام يستخرج الأعراض المعروفة
3. موديل ML يحلل ويقترح أقرب 3 أمراض
4. لو الأمراض متشابهة → يسأل أسئلة توضيحية
5. بعد الإجابة → يعطي التشخيص الأدق

---

## 🔧 التقنيات المستخدمة

| الجزء | التقنية |
|-------|---------|
| Backend | Python + Flask |
| ML Model | Scikit-learn (TF-IDF + Logistic Regression) |
| Frontend | HTML + CSS + JavaScript |
| Data | Pandas + NumPy |
| Bilingual | Custom Arabic/English Mapping |

---

## 🌍 الأمراض المدعومة

- Influenza (الإنفلونزا)
- COVID-19
- Migraine (الصداع النصفي)
- Common Cold (الزكام)
- Strep Throat (التهاب الحلق البكتيري)
- Food Poisoning (التسمم الغذائي)
- Gastritis (التهاب المعدة)
- Urinary Tract Infection (التهاب المسالك البولية)
- Heart Disease (أمراض القلب)
- Allergy (الحساسية)
- Arthritis (التهاب المفاصل)
- Diabetes (السكري)

---

## ⚠️ تنبيه مهم

هذا النظام للأغراض التعليمية فقط وليس بديلاً عن الاستشارة الطبية.
يرجى دائماً مراجعة طبيب متخصص.

---

## 📝 أمثلة للتجربة

**بالعربي:**
- "عندي حرارة وصداع وإرهاق"
- "ألم في الحلق وصعوبة بلع"
- "غثيان وقيء وإسهال"
- "حرقة عند التبول وتكرار التبول"

**بالإنجليزي:**
- "fever, cough, and loss of smell"
- "severe headache with nausea and light sensitivity"
- "burning urination and frequent urination"
- "itching and skin rash and sneezing"
