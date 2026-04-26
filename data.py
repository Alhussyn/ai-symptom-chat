import pandas as pd

def load_dataset():
    return pd.read_csv("dataset.csv")

DISEASE_EXPLANATIONS = {
    "Influenza": "عدوى فيروسية تسبب حمى، سعال، إرهاق وآلام في الجسم. Viral infection causing fever, cough, fatigue and body aches.",
    "COVID-19": "عدوى فيروسية قد تشمل حمى، سعال جاف، وفقدان حاسة الشم. Viral infection with fever, dry cough, and possible loss of smell/taste.",
    "Migraine": "صداع نبضي شديد مع غثيان وحساسية للضوء. Severe throbbing headache with nausea and light sensitivity.",
    "Common Cold": "عدوى فيروسية خفيفة تسبب سيلان الأنف والعطس. Mild viral infection causing runny nose, sneezing, and congestion.",
    "Strep Throat": "التهاب بكتيري في الحلق مع ألم وحمى. Bacterial throat infection with pain and fever.",
    "Food Poisoning": "تلوث غذائي يسبب غثيان وقيء وإسهال. Food contamination causing nausea, vomiting, and diarrhea.",
    "Gastritis": "التهاب بطانة المعدة مع ألم وحرقة. Stomach lining inflammation causing pain and heartburn.",
    "Urinary Tract Infection": "التهاب المسالك البولية مع حرقة وتكرار التبول. Urinary tract infection with burning sensation and frequent urination.",
    "Heart Disease": "مشاكل قلبية قد تظهر كألم في الصدر وضيق تنفس. Cardiac issues that may present as chest pain and shortness of breath.",
    "Allergy": "رد فعل تحسسي يسبب حكة وطفح وعطس. Allergic reaction causing itching, rash, and sneezing.",
    "Arthritis": "التهاب المفاصل مع ألم وتيبس وانتفاخ. Joint inflammation with pain, stiffness, and swelling.",
    "Diabetes": "اضطراب في مستوى السكر في الدم. Blood sugar disorder with thirst, frequent urination, and fatigue.",
}
