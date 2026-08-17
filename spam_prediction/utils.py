def validate_texts(texts):
    if not isinstance(texts, list):
        return False
    if len(texts) == 0:
        return False
    for t in texts:
        if not isinstance(t, str):
            return False
        if len(t.strip()) == 0:
            return False
    return True
