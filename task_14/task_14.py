def make_counter(start: int = 0):
    if isinstance(start, bool) or not isinstance(start, int):
        raise TypeError

    value = start

    def counter():
        nonlocal value
        value += 1
        return value

    return counter