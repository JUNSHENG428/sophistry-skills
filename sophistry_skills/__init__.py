"""Core package for the sophistry skills project."""

from .detector import DetectionReport, MatchResult, SophistryDetector, SophistryRule

__all__ = [
    "DetectionReport",
    "MatchResult",
    "SophistryDetector",
    "SophistryRule",
]

__version__ = "1.1.0"
