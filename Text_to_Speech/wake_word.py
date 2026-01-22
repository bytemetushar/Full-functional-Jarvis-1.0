WAKE_WORDS = ["jarvis", "hey jarvis"]

def has_wake_word(text: str) -> bool:
    text = text.lower()
    return any(word in text for word in WAKE_WORDS)

def remove_wake_word(text: str) -> str:
    for word in WAKE_WORDS:
        text = text.replace(word, "")
    return text.strip()