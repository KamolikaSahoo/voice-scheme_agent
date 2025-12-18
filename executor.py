from tools.eligibility import check_eligibility

def execute(steps, memory):
    if "check_eligibility" in steps:
        return check_eligibility(memory.data)
    return "कृपया अपनी उम्र और आय बताएं"
