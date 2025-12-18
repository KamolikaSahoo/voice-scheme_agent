def plan(user_input, memory):
    steps = []
    if not memory.get("age"):
        steps.append("ask_age")
    if not memory.get("income"):
        steps.append("ask_income")
    if not steps:
        steps.append("check_eligibility")
    return steps
