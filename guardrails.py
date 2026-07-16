import re


DENY_LIST = [
    "drop",
    "delete",
    "truncate",
    "alter",
    "shutdown",
    "insert into"
]


def validateDynamicSql(query):

    # lowercase
    cleaned = query.lower()

    # remove spaces
    cleaned = re.sub(r"\s+", " ", cleaned).strip()


    for word in DENY_LIST:

        if word in cleaned:
            return {
                "blocked": True,
                "reason": f"Dangerous SQL detected: {word}"
            }


    return {
        "blocked": False,
        "query": query
    }