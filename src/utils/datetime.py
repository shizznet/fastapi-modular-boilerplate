import datetime


def utcnow() -> datetime.datetime:
    """
    Returns the current UTC time with tzinfo set,
    as opposed to datetime.utcnow(), which returns a naive datetime.
    """
    return datetime.datetime.now(datetime.timezone.utc)
