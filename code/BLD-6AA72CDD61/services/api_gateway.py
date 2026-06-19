"""API Gateway module exposing REST endpoints for loan operations."""

from __future__ import annotations

import logging
from typing import Any

logger = logging.getLogger(__name__)


class ApiGateway:
    """
    Expose REST endpoints for loan operations and route requests to domain services.
    """

    def __init__(self, loan_lifecycle_service: Any) -> None:
        """
        Initialize the ApiGateway with its dependent services.

        :param loan_lifecycle_service: Instance of LoanLifecycleService or compatible object.
        """
        self._loan_lifecycle_service = loan_lifecycle_service
        logger.debug("ApiGateway initialized with LoanLifecycleService: %s", loan_lifecycle_service)

    def handle(self, request: Any) -> Any:
        """
        Primary entry point — refine after LLM is configured.

        :param request: The incoming request object (e.g., a dict representing HTTP request data).
        :return: The response from the appropriate domain service.
        :raises NotImplementedError: If request routing logic is not yet implemented.
        """
        logger.debug("Handling request: %s", request)
        # Routing logic should inspect the request (method, path, auth, etc.) and delegate
        # to the appropriate method on LoanLifecycleService. This implementation is a
        # placeholder and must be replaced with concrete routing once the API contract
        # is finalized.
        raise NotImplementedError(
            "ApiGateway.handle routing logic is not implemented. "
            "Define request parsing and delegation to LoanLifecycleService."
        )