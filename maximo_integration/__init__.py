"""Core package for the Maximo integration runtime."""

from .config import MaximoConfig, SourcePoint, DestinationPoint
from .client import MaximoClient
from .transformer import XSLTTransformer

__all__ = [
    "MaximoConfig",
    "SourcePoint",
    "DestinationPoint",
    "MaximoClient",
    "XSLTTransformer",
]