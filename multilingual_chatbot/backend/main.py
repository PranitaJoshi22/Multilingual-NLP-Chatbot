import fastapi
from .nlp.language_detect import detect_language
from .nlp.translate import translate_text
from .nlp.intent_classifier import classify_intent
from .nlp.responses import get_response

app = fastapi.FastAPI()

@app.post("/chat")
def chat(message: str):
    user_lang = detect_language(message)

    if user_lang != "en":
        message_en = translate_text(message, user_lang, "en")
    else:
        message_en = message

    intent = classify_intent(message_en)
    response_en = get_response(intent)

    if user_lang != "en":
        response = translate_text(response_en, "en", user_lang)
    else:
        response = response_en

    return {
        "language": user_lang,
        "response": response
    }
