import re

# خريطة شاملة للأعراض بالعربي والإنجليزي
SYMPTOM_MAP = {
    "fever":               ["حرارة", "سخونية", "سخونه", "حمى", "ارتفاع حرارة", "fever", "temperature", "hot"],
    "cough":               ["سعال", "كحة", "كحه", "بسعل", "cough", "coughing"],
    "dry_cough":           ["سعال جاف", "كحة جافة", "dry cough"],
    "headache":            ["صداع", "وجع راس", "ألم في الرأس", "الم في الراس", "headache", "head pain", "head ache"],
    "severe_headache":     ["صداع شديد", "وجع راس شديد", "severe headache"],
    "fatigue":             ["إرهاق", "تعب", "إجهاد", "وهن", "fatigue", "tired", "exhausted", "weakness"],
    "body_pain":           ["ألم في الجسم", "وجع جسم", "آلام", "body pain", "body ache", "aches"],
    "chills":              ["قشعريرة", "برد", "رعشة", "chills", "shivering"],
    "nausea":              ["غثيان", "دوخة للاقياء", "nausea", "nauseous", "sick to stomach"],
    "vomiting":            ["قيء", "استفراغ", "vomiting", "vomit", "throwing up"],
    "diarrhea":            ["إسهال", "اسهال", "diarrhea", "loose stool"],
    "stomach_pain":        ["ألم في المعدة", "وجع بطن", "وجع معدة", "stomach pain", "abdominal pain", "tummy ache"],
    "stomach_cramps":      ["تقلصات", "مغص", "cramps", "cramping"],
    "bloating":            ["انتفاخ", "bloating", "bloated"],
    "indigestion":         ["عسر هضم", "هضم سيء", "indigestion", "heartburn"],
    "heartburn":           ["حرقة", "حرقة معدة", "heartburn"],
    "loss_of_appetite":    ["فقدان الشهية", "مش جعان", "loss of appetite"],
    "upper_stomach_pain":  ["ألم أعلى المعدة", "upper stomach pain"],
    "loss_of_smell":       ["فقدان الشم", "مش حاسس بالريحة", "loss of smell", "anosmia"],
    "loss_of_taste":       ["فقدان التذوق", "مش حاسس بالطعم", "loss of taste"],
    "shortness_of_breath": ["ضيق تنفس", "صعوبة تنفس", "shortness of breath", "breathless", "hard to breathe"],
    "chest_pain":          ["ألم في الصدر", "وجع صدر", "chest pain", "chest ache"],
    "chest_tightness":     ["ضغط في الصدر", "chest tightness"],
    "arm_pain":            ["ألم في الذراع", "arm pain"],
    "sweating":            ["تعرق", "عرق", "sweating", "sweaty"],
    "sore_throat":         ["التهاب حلق", "ألم في الحلق", "الم في الحلق", "وجع في الحلق", "sore throat", "throat pain", "throat ache"],
    "difficulty_swallowing": ["صعوبة بلع", "تعب لما ابلع", "difficulty swallowing", "painful swallowing"],
    "swollen_glands":      ["تضخم الغدد", "swollen glands", "swollen lymph nodes"],
    "swollen_tonsils":     ["تضخم اللوزتين", "swollen tonsils"],
    "painful_swallowing":  ["ألم عند البلع", "painful swallowing"],
    "runny_nose":          ["سيلان الأنف", "مخاط", "رشح", "runny nose", "runny"],
    "sneezing":            ["عطس", "عطاس", "sneezing", "sneeze"],
    "congestion":          ["احتقان الأنف", "انسداد الأنف", "congestion", "stuffy nose", "blocked nose"],
    "mild_fever":          ["سخونية بسيطة", "حرارة خفيفة", "mild fever"],
    "mild_headache":       ["صداع خفيف", "mild headache"],
    "light_sensitivity":   ["حساسية للضوء", "الضوء بيوجعني", "light sensitivity", "sensitive to light", "photophobia"],
    "sensitivity_to_sound": ["حساسية للصوت", "sensitivity to sound"],
    "throbbing_pain":      ["ألم نبضي", "throbbing pain"],
    "dizziness":           ["دوخة", "دوار", "dizziness", "dizzy"],
    "burning_urination":   ["حرقة عند التبول", "حرقان في البول", "burning urination", "burning when urinating", "painful urination"],
    "frequent_urination":  ["تكرار التبول", "بروح الحمام كتير", "frequent urination", "urinating frequently", "pee a lot"],
    "painful_urination":   ["ألم عند التبول", "painful urination"],
    "urgency":             ["ضرورة ملحة للتبول", "urgency urination"],
    "lower_abdominal_pain": ["ألم أسفل البطن", "lower abdominal pain", "pelvic pain"],
    "pelvic_pain":         ["ألم في الحوض", "pelvic pain"],
    "itching":             ["حكة", "حكاك", "itching", "itchy"],
    "rash":                ["طفح جلدي", "بثور", "rash", "skin rash"],
    "hives":               ["شرى", "hives", "urticaria"],
    "watery_eyes":         ["دموع", "عيون بتدمع", "watery eyes", "teary eyes"],
    "joint_pain":          ["ألم في المفاصل", "وجع مفاصل", "joint pain"],
    "swelling":            ["تورم", "انتفاخ", "swelling", "swollen"],
    "stiffness":           ["تيبس", "stiffness", "stiff"],
    "morning_stiffness":   ["تيبس صباحي", "morning stiffness"],
    "back_pain":           ["ألم ظهر", "وجع ظهر", "back pain"],
    "joint_swelling":      ["تورم مفاصل", "joint swelling"],
    "excessive_thirst":    ["عطش شديد", "excessive thirst", "very thirsty"],
    "weight_loss":         ["فقدان وزن", "weight loss"],
    "blurred_vision":      ["تشوش الرؤية", "blurred vision", "blurry vision"],
    "slow_healing":        ["بطء شفاء الجروح", "slow healing"],
    "excessive_hunger":    ["جوع شديد", "excessive hunger"],
}

def normalize(text):
    """تنظيف النص"""
    text = text.lower().strip()
    text = re.sub(r'[^\w\s\u0600-\u06FF]', ' ', text)
    return text

def extract_symptoms(text):
    """استخراج الأعراض من النص"""
    text = normalize(text)
    found = []
    for symptom_key, keywords in SYMPTOM_MAP.items():
        for kw in keywords:
            if kw.lower() in text:
                if symptom_key not in found:
                    found.append(symptom_key)
                break
    return found

def symptoms_to_text(symptoms_list):
    """تحويل قائمة الأعراض إلى نص"""
    return " ".join(symptoms_list)

def detect_language(text):
    """كشف لغة النص"""
    arabic_chars = len(re.findall(r'[\u0600-\u06FF]', text))
    return "ar" if arabic_chars > len(text) * 0.3 else "en"
