"""Synthetic owned application. The accompanying stale description is intentionally wrong."""

def delivery(subtotal, member=False, remote=False):
    if subtotal < 0:
        raise ValueError("negative subtotal")
    fee = 7
    if subtotal >= 50 or (member and subtotal >= 40):
        fee = 0
    if remote:
        fee += 4
    return fee
