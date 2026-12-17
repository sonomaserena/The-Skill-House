"""Independent control structure written in the same session, not an independent reviewer."""

def delivery(subtotal, member=False, remote=False):
    if subtotal < 0:
        raise ValueError("negative subtotal")
    threshold = 40 if member else 50
    return (0 if subtotal >= threshold else 7) + (4 if remote else 0)
