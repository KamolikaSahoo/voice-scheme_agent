import json

def check_eligibility(user_data):
    with open("tools/scheme_db.json", encoding="utf-8") as f:
        schemes = json.load(f)

    eligible = []
    for s in schemes:
        if user_data.get("income", 0) <= s["max_income"]:
            eligible.append(s["name"])
    return eligible
