from googletrans import Translator, LANGUAGES

translator = Translator()

# функція перекладу тексту
def TransLate(text: str, lang: str) -> str:
    try:
        lang = lang.lower()

        if lang in LANGUAGES:
            dest = lang
        else:
            inv_map = {v.lower(): k for k, v in LANGUAGES.items()}
            if lang in inv_map:
                dest = inv_map[lang]
            else:
                return "Помилка, невідома мова"
            
        result = translator.translate(text, dest=dest)
        return result.text

    except Exception:
        return "Помилка перекладу"

# функція, яка повертає мову тексту txt і його confidence
def LangDetect(txt: str):
    try:
        detected = translator.detect(txt)
        return f"Detected(lang={detected.lang}, confidence={detected.confidence})"
    except Exception:
        return "Помилка визначення мови"

# функція, яка повертає код або назву мови
def CodeLang(lang: str) -> str:
    lang = lang.lower()

    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()
    else:
        inv_map = {v.lower(): k for k, v in LANGUAGES.items()}
        if lang in inv_map:
            return inv_map[lang]
        else:
            return f"Помилка: невідома мова '{lang}'"


txt = "Доброго дня. Як справи?"
lang = "en"

print(txt)
print(LangDetect(txt))
print(TransLate(txt, lang))
print(CodeLang("En"))
print(CodeLang("English"))