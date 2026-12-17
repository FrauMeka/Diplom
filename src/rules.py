
def check_rules(text):

    text = text.lower()

    # Basic SQL injection indicators
    sql_rules = [
        "union select",
        "or 1=1",
        "drop table",
        "or '1'='1"
    ]

    # Basic XSS indicators
    xss_rules = [
        "<script",
        "javascript:",
        "onerror=",
        "onload="
    ]

    for rule in sql_rules:
        if rule in text:
            return "SQLi"

    for rule in xss_rules:
        if rule in text:
            return "XSS"

    return "Benign"
