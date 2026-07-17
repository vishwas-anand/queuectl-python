def calculate_backoff(base, attempts):
    """
    Exponential backoff
    delay = base ^ attempts
    """
    return base ** attempts