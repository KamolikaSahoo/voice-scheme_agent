def evaluate(result, memory):
    if isinstance(result, list) and len(result) == 0:
        return "आप किसी भी योजना के लिए योग्य नहीं हैं"
    return f"आप {result[0]} योजना के लिए योग्य हैं"
