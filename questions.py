"""
نظام الأسئلة التوضيحية الذكي
يُستخدم لتمييز الأمراض المتشابهة في الأعراض
"""

# أسئلة لكل زوج من الأمراض المتشابهة
FOLLOWUP_QUESTIONS = {

    frozenset({"Influenza", "COVID-19"}): [
        {
            "symptom_if_yes": "loss_of_smell",
            "question_ar": "هل فقدت حاسة الشم أو التذوق؟",
            "question_en": "Have you lost your sense of smell or taste?",
            "yes_bias": {"COVID-19": 0.25},
            "no_bias": {"Influenza": 0.15},
        },
        {
            "symptom_if_yes": "body_pain",
            "question_ar": "هل عندك آلام شديدة في الجسم والعضلات؟",
            "question_en": "Do you have severe body or muscle aches?",
            "yes_bias": {"Influenza": 0.20},
            "no_bias": {"COVID-19": 0.10},
        },
    ],

    frozenset({"Migraine", "Influenza"}): [
        {
            "symptom_if_yes": "light_sensitivity",
            "question_ar": "هل تشعر بحساسية شديدة للضوء مع الصداع؟",
            "question_en": "Do you have severe sensitivity to light with the headache?",
            "yes_bias": {"Migraine": 0.25},
            "no_bias": {"Influenza": 0.15},
        },
        {
            "symptom_if_yes": "nausea",
            "question_ar": "هل الصداع مصحوب بغثيان أو قيء؟",
            "question_en": "Is the headache accompanied by nausea or vomiting?",
            "yes_bias": {"Migraine": 0.20},
            "no_bias": {"Influenza": 0.10},
        },
    ],

    frozenset({"Migraine", "COVID-19"}): [
        {
            "symptom_if_yes": "loss_of_smell",
            "question_ar": "هل فقدت حاسة الشم مؤخراً؟",
            "question_en": "Have you recently lost your sense of smell?",
            "yes_bias": {"COVID-19": 0.30},
            "no_bias": {"Migraine": 0.20},
        },
    ],

    frozenset({"Common Cold", "Influenza"}): [
        {
            "symptom_if_yes": "fever",
            "question_ar": "هل عندك حرارة مرتفعة (أكثر من 38.5)؟",
            "question_en": "Do you have a high fever (above 38.5°C)?",
            "yes_bias": {"Influenza": 0.25},
            "no_bias": {"Common Cold": 0.20},
        },
        {
            "symptom_if_yes": "body_pain",
            "question_ar": "هل تشعر بآلام شديدة في الجسم؟",
            "question_en": "Do you have severe body aches?",
            "yes_bias": {"Influenza": 0.20},
            "no_bias": {"Common Cold": 0.15},
        },
    ],

    frozenset({"Common Cold", "Allergy"}): [
        {
            "symptom_if_yes": "fever",
            "question_ar": "هل عندك حرارة؟",
            "question_en": "Do you have a fever?",
            "yes_bias": {"Common Cold": 0.25},
            "no_bias": {"Allergy": 0.20},
        },
        {
            "symptom_if_yes": "itching",
            "question_ar": "هل تشعر بحكة في العينين أو الأنف؟",
            "question_en": "Do you have itchy eyes or nose?",
            "yes_bias": {"Allergy": 0.25},
            "no_bias": {"Common Cold": 0.15},
        },
    ],

    frozenset({"Strep Throat", "Common Cold"}): [
        {
            "symptom_if_yes": "difficulty_swallowing",
            "question_ar": "هل تشعر بألم شديد عند البلع؟",
            "question_en": "Do you have severe pain when swallowing?",
            "yes_bias": {"Strep Throat": 0.25},
            "no_bias": {"Common Cold": 0.15},
        },
        {
            "symptom_if_yes": "runny_nose",
            "question_ar": "هل عندك سيلان في الأنف؟",
            "question_en": "Do you have a runny nose?",
            "yes_bias": {"Common Cold": 0.20},
            "no_bias": {"Strep Throat": 0.15},
        },
    ],

    frozenset({"Food Poisoning", "Gastritis"}): [
        {
            "symptom_if_yes": "vomiting",
            "question_ar": "هل بدأت الأعراض فجأة بعد الأكل؟",
            "question_en": "Did symptoms start suddenly after eating?",
            "yes_bias": {"Food Poisoning": 0.25},
            "no_bias": {"Gastritis": 0.20},
        },
        {
            "symptom_if_yes": "diarrhea",
            "question_ar": "هل عندك إسهال؟",
            "question_en": "Do you have diarrhea?",
            "yes_bias": {"Food Poisoning": 0.25},
            "no_bias": {"Gastritis": 0.15},
        },
    ],

    frozenset({"Urinary Tract Infection", "Gastritis"}): [
        {
            "symptom_if_yes": "burning_urination",
            "question_ar": "هل تشعر بحرقة عند التبول؟",
            "question_en": "Do you feel burning when urinating?",
            "yes_bias": {"Urinary Tract Infection": 0.35},
            "no_bias": {"Gastritis": 0.25},
        },
    ],

    frozenset({"Heart Disease", "Influenza"}): [
        {
            "symptom_if_yes": "chest_pain",
            "question_ar": "هل تشعر بألم أو ضغط في الصدر؟",
            "question_en": "Do you feel pain or pressure in your chest?",
            "yes_bias": {"Heart Disease": 0.35},
            "no_bias": {"Influenza": 0.20},
        },
    ],

    frozenset({"Diabetes", "Urinary Tract Infection"}): [
        {
            "symptom_if_yes": "excessive_thirst",
            "question_ar": "هل تشعر بعطش شديد بشكل مستمر؟",
            "question_en": "Do you feel constantly and excessively thirsty?",
            "yes_bias": {"Diabetes": 0.30},
            "no_bias": {"Urinary Tract Infection": 0.20},
        },
    ],
}

# أسئلة عامة لتوضيح الأعراض الغامضة
GENERAL_QUESTIONS = {
    "fever": {
        "question_ar": "كم تقريباً درجة الحرارة؟ (خفيفة/متوسطة/شديدة)",
        "question_en": "How severe is the fever? (mild/moderate/high)",
    },
    "headache": {
        "question_ar": "أين مكان الصداع؟ (كامل الرأس/جانب واحد/الجبهة؟)",
        "question_en": "Where is the headache located? (whole head/one side/forehead?)",
    },
    "stomach_pain": {
        "question_ar": "هل الألم في أعلى أم أسفل البطن؟",
        "question_en": "Is the pain in the upper or lower abdomen?",
    },
}


def get_followup_questions(disease1: str, disease2: str) -> list:
    """إرجاع أسئلة التوضيح بين مرضين"""
    key = frozenset({disease1, disease2})
    return FOLLOWUP_QUESTIONS.get(key, [])


def apply_bias(scores: dict, question_data: dict, answer_yes: bool) -> dict:
    """تطبيق تحيز الإجابة على الاحتمالات"""
    bias = question_data["yes_bias"] if answer_yes else question_data["no_bias"]
    for disease, adjustment in bias.items():
        if disease in scores:
            scores[disease] += adjustment
    return scores
