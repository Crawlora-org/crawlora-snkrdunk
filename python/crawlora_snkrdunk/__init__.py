"""Typed SNKRDUNK client for the Crawlora hosted API."""

from .platform import SNKRDUNKClient, AsyncSNKRDUNKClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = SNKRDUNKClient
AsyncClient = AsyncSNKRDUNKClient
__version__ = '0.1.0'
DISPLAY_NAME = 'SNKRDUNK'
PLATFORM = 'snkrdunk'
CONTRACT_REVISION = 'sha256:b0ba81a847914331ed7bec7eada25fa157b68d4647b0dd591f48f6d62feb7406'

__all__ = [
    "SNKRDUNKClient", "AsyncSNKRDUNKClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
