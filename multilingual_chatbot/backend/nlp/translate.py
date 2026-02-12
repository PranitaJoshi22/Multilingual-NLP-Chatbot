from googletrans import Translator

translator = Translator()

def translate_text(text, src, dest):
    return translator.translate(text, src=src, dest=dest).text
