responses = {
    "admission": "Admissions start in June. Visit the college office for details.",
    "fees": "The fee structure is available on the official website.",
    "exam": "Exams are conducted at the end of each semester.",
    "placement": "Our placement cell supports final year students.",
    "hostel": "Hostel facilities are available for boys and girls.",
    "unknown": "Sorry, I could not understand your question."
}

def get_response(intent):
    return responses[intent]
