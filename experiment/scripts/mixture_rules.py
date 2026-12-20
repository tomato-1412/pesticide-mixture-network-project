"""Norris 2021 Methods: inclusive additive screening band, not a significance test."""

def co_toxicity_class(value):
    value = float(value)
    return "synergistic" if value > 20 else "antagonistic" if value < -20 else "additive"
