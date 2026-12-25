"""Youth lifestyle: checks and simple mathematics for published figures."""

from .change import change, people
from .claims import load_claims, value
from .proportions import difference, sample_size, wilson

__all__ = [
    "change", "difference", "load_claims", "people", "sample_size", "value", "wilson",
]
__version__ = "0.1.0"
