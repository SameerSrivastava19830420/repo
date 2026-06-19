"""MySQL database storing loan records.

This module defines the ``Database`` class, which serves as the primary
entry point for interacting with the MySQL persistence layer. The concrete
implementation details are intentionally left abstract; callers should
provide a configured request object that the ``handle`` method can process.
"""

from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


class Database:
    """MySQL database storing loan records.

    Primary entry point — refine after LLM is configured.
    """

    def handle(self, request: Any) -> Any:
        """Process a database request.

        Args:
            request: An opaque request object representing a database operation.

        Returns:
            The result of the database operation.

        Raises:
            NotImplementedError: If the method is invoked without a concrete
                implementation.
        """
        logger.debug("Database.handle called with request: %s", request)
        raise NotImplementedError(
            "Database.handle must be implemented to process MySQL requests."
        )