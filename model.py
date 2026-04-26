from typing import Dict, List, Optional, Tuple
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelEncoder
from data import DISEASE_EXPLANATIONS

# أعراض أساسية لكل مرض (لازم تكون موجودة عشان المرض يكون محتمل)
CRITICAL_SYMPTOMS = {
    "Urinary Tract Infection": ["burning_urination", "frequent_urination", "painful_urination"],
    "Migraine": ["headache", "severe_headache"],
    "COVID-19": ["fever", "cough", "loss_of_smell"],
    "Heart Disease": ["chest_pain", "chest_tightness"],
    "Arthritis": ["joint_pain"],
    "Diabetes": ["excessive_thirst", "frequent_urination", "blurred_vision"],
    "Allergy": ["itching", "rash", "sneezing"],
}

# الحد الأدنى للعرَض الأساسي (لازم يكون موجود واحد على الأقل)
MINIMUM_MATCH = {
    "Urinary Tract Infection": 1,
    "Migraine": 1,
    "Heart Disease": 1,
    "Diabetes": 2,
}


class DiseaseSymptomModel:
    def __init__(self):
        self.pipeline = Pipeline([
            # TF-IDF أفضل من CountVectorizer للتحليل الطبي
            ("vectorizer", TfidfVectorizer(
                ngram_range=(1, 2),
                min_df=1,
                sublinear_tf=True
            )),
            ("classifier", LogisticRegression(
                max_iter=2000,
                C=1.5,
                class_weight='balanced',
                solver='lbfgs',
            ))
        ])
        self.dataset: Optional[pd.DataFrame] = None
        self.disease_symptom_map: Dict[str, List[str]] = {}
        self.is_trained = False

    def train(self, dataframe: pd.DataFrame) -> None:
        self.dataset = dataframe.copy()
        self.pipeline.fit(self.dataset["symptoms"], self.dataset["disease"])
        self._build_disease_symptom_map()
        self.is_trained = True
        print(f"✅ Model trained on {len(dataframe)} records, {dataframe['disease'].nunique()} diseases.")

    def _build_disease_symptom_map(self) -> None:
        mapping: Dict[str, set] = {}
        for _, row in self.dataset.iterrows():
            symptoms = set(row["symptoms"].split())
            mapping.setdefault(row["disease"], set()).update(symptoms)
        self.disease_symptom_map = {k: sorted(v) for k, v in mapping.items()}

    def predict_top_diseases(self, normalized_text: str, top_k: int = 3) -> List[Dict]:
        if not self.is_trained:
            raise RuntimeError("Model not trained yet!")

        raw_probs = self.pipeline.predict_proba([normalized_text])[0]
        classes = self.pipeline.classes_
        input_symptoms = set(normalized_text.split())

        adjusted = []

        for disease, prob in zip(classes, raw_probs):
            disease_symptoms = set(self.disease_symptom_map.get(disease, []))
            matched = input_symptoms.intersection(disease_symptoms)

            # ❌ عقوبة لو مفيش أعراض متطابقة
            if len(matched) == 0:
                prob *= 0.2

            # ⚠️ عقوبة طفيفة لو تطابق واحد بس
            elif len(matched) == 1:
                prob *= 0.6

            # ✅ مكافأة لو تطابق كتير
            elif len(matched) >= 3:
                prob *= 1.3

            # ❌ عقوبة شديدة لو مفيش أعراض أساسية
            required = CRITICAL_SYMPTOMS.get(disease, [])
            if required:
                has_critical = any(sym in input_symptoms for sym in required)
                if not has_critical:
                    prob *= 0.15

            # ❌ عقوبة لو مش وصل الحد الأدنى
            min_req = MINIMUM_MATCH.get(disease, 0)
            if min_req > 0 and len(matched) < min_req:
                prob *= 0.3

            adjusted.append((disease, prob, matched))

        # تطبيع الاحتمالات
        total = sum(p for _, p, _ in adjusted) or 1.0
        adjusted = [(d, p / total, m) for d, p, m in adjusted]

        # ترتيب تنازلي
        adjusted.sort(key=lambda x: x[1], reverse=True)
        top_results = adjusted[:top_k]

        predictions = []
        for disease, probability, matched in top_results:
            base_explanation = DISEASE_EXPLANATIONS.get(
                disease, "This condition matches some of your reported symptoms."
            )
            if matched:
                matched_str = ", ".join(str(s).replace("_", " ") for s in matched)
                explanation = f"{base_explanation}\n🔍 Matching symptoms: {matched_str}"
            else:
                explanation = base_explanation

            # تحديد مستوى الثقة
            if probability >= 0.5:
                confidence = "عالي / High"
            elif probability >= 0.3:
                confidence = "متوسط / Medium"
            else:
                confidence = "منخفض / Low"

            predictions.append({
                "disease": disease,
                "probability": float(probability),
                "explanation": explanation,
                "confidence": confidence,
                "matched_symptoms": list(matched),
            })

        return predictions

    def get_all_diseases(self) -> List[str]:
        return list(self.disease_symptom_map.keys())
