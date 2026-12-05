from threat_scoring import *

def analyze_event(action):

    if action == "modified":
        score = MODIFIED_SCORE

    elif action == "renamed":
        score = RENAMED_SCORE

    elif action == "deleted":
        score = DELETED_SCORE

    else:
        score = 0

    severity = get_severity(score)

    return score, severity


def analyze_multiple_files():

    score = MULTIPLE_FILES_SCORE
    severity = "CRITICAL"

    return score, severity