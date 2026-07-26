"""Perplexity.ai conversation history extractor."""

from importlib.metadata import distribution

_distribution = distribution(__package__ or __name__.split(".")[0])
__version__ = _distribution.version
