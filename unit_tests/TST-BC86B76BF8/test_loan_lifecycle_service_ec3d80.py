import importlib
import pytest

# Import the module under test dynamically
module = importlib.import_module("BLD-6AA72CDD61.services.loan_lifecycle_service")
LoanLifecycleService = getattr(module, "LoanLifecycleService", None)


def test_loanlifecycleservice_is_exported():
    """Ensure LoanLifecycleService class is exported from the module."""
    assert LoanLifecycleService is not None, "LoanLifecycleService should be defined in the module"


def test_loanlifecycleservice_handle_signature_and_callable():
    """Smoke test that the handle method exists and is callable."""
    service = LoanLifecycleService()
    assert hasattr(service, "handle"), "LoanLifecycleService should have a 'handle' method"
    assert callable(service.handle), "'handle' should be callable"


def test_handle_raises_value_error_on_none_request():
    """handle should raise ValueError when the request argument is None."""
    service = LoanLifecycleService()
    with pytest.raises(ValueError) as excinfo:
        service.handle(None)
    assert "request cannot be None" in str(excinfo.value)


def test_handle_raises_value_error_when_tenor_exceeds_max():
    """handle should raise ValueError if request.tenor > 120."""
    class DummyRequest:
        tenor = 121

    service = LoanLifecycleService()
    with pytest.raises(ValueError) as excinfo:
        service.handle(DummyRequest())
    assert "Tenor exceeds maximum" in str(excinfo.value)


def test_handle_raises_not_implemented_for_valid_input():
    """When request is valid and tenor <= 120, handle should raise NotImplementedError."""
    class DummyRequest:
        tenor = 60

    service = LoanLifecycleService()
    with pytest.raises(NotImplementedError) as excinfo:
        service.handle(DummyRequest())
    assert "not yet implemented" in str(excinfo.value)