from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import uuid
import os

from data import load_dataset
from model import DiseaseSymptomModel
from utils import extract_symptoms, symptoms_to_text, detect_language
from questions import get_followup_questions, apply_bias

app = Flask(__name__)
CORS(app)

# 🔥 تحديد مسار المشروع (مهم جدًا)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# تحميل الموديل
print("🔄 Loading dataset and training model...")
dataset = load_dataset()
model = DiseaseSymptomModel()
model.train(dataset)
print("✅ Server ready!")

# تخزين الجلسات
sessions = {}

# =========================
# 🔥 الصفحة الرئيسية (حل نهائي)
# =========================
@app.route("/")
def home():
    file_path = os.path.join(BASE_DIR, "frontend", "index.html")
    return send_file(file_path)


# =========================
# 🧠 تنسيق النتائج
# =========================
def format_predictions(predictions, lang):
    if lang == "ar":
        response = "🔍 **الأمراض المحتملة:**\n\n"
        for i, p in enumerate(predictions, 1):
            pct = p['probability'] * 100
            response += f"{i}. **{p['disease']}** — {pct:.1f}% (ثقة: {p['confidence']})\n"
            response += f"   _{p['explanation']}_\n\n"
    else:
        response = "🔍 **Possible Conditions:**\n\n"
        for i, p in enumerate(predictions, 1):
            pct = p['probability'] * 100
            response += f"{i}. **{p['disease']}** — {pct:.1f}% (Confidence: {p['confidence']})\n"
            response += f"   _{p['explanation']}_\n\n"
    return response


# =========================
# ❓ سؤال توضيحي
# =========================
def get_clarifying_question(top2, lang):
    if len(top2) < 2:
        return None
    d1 = top2[0]["disease"]
    d2 = top2[1]["disease"]

    questions = get_followup_questions(d1, d2)
    if questions:
        q = questions[0]
        return {
            "question": q[f"question_{lang}"],
            "data": q,
        }
    return None


# =========================
# 💬 API
# =========================
@app.route("/chat", methods=["POST"])
def chat():
    body = request.json or {}
    user_message = body.get("message", "").strip()
    session_id = body.get("session_id", str(uuid.uuid4()))

    if not user_message:
        return jsonify({"response": "اكتب الأعراض 😅", "session_id": session_id})

    lang = detect_language(user_message)

    session = sessions.get(session_id, {
        "symptoms": [],
        "predictions": [],
        "awaiting_answer": None,
    })

    # لو فيه سؤال سابق
    if session.get("awaiting_answer"):
        q_data = session["awaiting_answer"]

        answer_yes = any(word in user_message.lower() for word in [
            "yes", "ايوه", "نعم", "اه", "ok"
        ])

        scores = {p["disease"]: p["probability"] for p in session["predictions"]}
        adjusted_scores = apply_bias(scores, q_data["data"], answer_yes)

        # normalize
        total = sum(adjusted_scores.values()) or 1
        for d in adjusted_scores:
            adjusted_scores[d] /= total

        for p in session["predictions"]:
            p["probability"] = adjusted_scores.get(p["disease"], p["probability"])

        session["predictions"].sort(key=lambda x: x["probability"], reverse=True)
        session["awaiting_answer"] = None
        sessions[session_id] = session

        top = session["predictions"][0]

        if lang == "ar":
            response = f"✅ **التشخيص الأقرب:**\n\n{top['disease']} ({top['probability']*100:.1f}%)"
        else:
            response = f"✅ **Most likely condition:**\n\n{top['disease']} ({top['probability']*100:.1f}%)"

        return jsonify({"response": response, "session_id": session_id})

    # تحليل الأعراض
    symptoms = extract_symptoms(user_message)

    if not symptoms:
        return jsonify({
            "response": "مش فاهم الأعراض 😅",
            "session_id": session_id
        })

    all_symptoms = list(set(session["symptoms"] + symptoms))
    session["symptoms"] = all_symptoms

    normalized = symptoms_to_text(all_symptoms)
    predictions = model.predict_top_diseases(normalized)

    session["predictions"] = predictions

    response = format_predictions(predictions, lang)

    # هل نسأل؟
    if len(predictions) >= 2:
        diff = abs(predictions[0]["probability"] - predictions[1]["probability"])

        if diff < 0.15:
            clarification = get_clarifying_question(predictions, lang)
            if clarification:
                session["awaiting_answer"] = clarification
                sessions[session_id] = session

                response += f"\n❓ {clarification['question']}"
                return jsonify({"response": response, "session_id": session_id})

    sessions[session_id] = session

    # تحذير
    dangerous = {"chest_pain", "shortness_of_breath"}

    if any(s in all_symptoms for s in dangerous):
        response += "\n🚨 حالة خطيرة — توجه للطبيب فورًا"
    else:
        response += "\n⚠️ هذا ليس تشخيصًا طبيًا"

    return jsonify({"response": response, "session_id": session_id})


# reset
@app.route("/reset", methods=["POST"])
def reset():
    session_id = request.json.get("session_id", "")
    sessions.pop(session_id, None)
    return jsonify({"status": "reset"})


# health
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "diseases": model.get_all_diseases()})


# run
if __name__ == "__main__":
    print("🚀 Server running...")
    app.run(debug=True, port=5000)