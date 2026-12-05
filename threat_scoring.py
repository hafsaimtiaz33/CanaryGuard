MODIFIED_SCORE = 20
RENAMED_SCORE = 40
DELETED_SCORE = 60
MULTIPLE_FILES_SCORE = 100


def get_severity(score):

    if score <= 30:
        return "LOW"

    elif score <= 60:
        return "MEDIUM"

    elif score <= 80:
        return "HIGH"

    else:
        return "CRITICAL"