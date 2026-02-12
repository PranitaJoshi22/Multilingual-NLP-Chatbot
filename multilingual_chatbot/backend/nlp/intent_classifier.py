def classify_intent(text):
    text = text.lower()

    if "admission" in text:
        return "admission"
    elif "fee" in text or "fees" in text or "cost" in text or "charge" in text or "tuition" in text:
        return "fees"
    elif "exam" in text:
        return "exam"
    elif "placement" in text:
        return "placement"
    elif "hostel" in text:
        return "hostel"
    else:
        return "unknown"
