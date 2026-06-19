import importlib
import pytest

module = importlib.import_module("BLD-6AA72CDD61.api.routes")


def test_module_exports_router():
    """The module should export a FastAPI APIRouter instance named ``router``."""
    assert hasattr(module, "router"), "router not exported"
    router = getattr(module, "router")
    # Basic sanity: router should have the attribute 'routes' (list of routes)
    assert hasattr(router, "routes"), "router does not appear to be a FastAPI APIRouter"


@pytest.mark.asyncio
async def test_create_loan_raises_not_implemented():
    """The ``create_loan`` endpoint should be callable and raise NotImplementedError."""
    assert hasattr(module, "create_loan")
    func = getattr(module, "create_loan")
    assert callable(func), "create_loan is not callable"
    with pytest.raises(NotImplementedError):
        await func(request={})


@pytest.mark.asyncio
async def test_get_loan_raises_not_implemented():
    """The ``get_loan`` endpoint should be callable and raise NotImplementedError."""
    assert hasattr(module, "get_loan")
    func = getattr(module, "get_loan")
    assert callable(func), "get_loan is not callable"
    with pytest.raises(NotImplementedError):
        await func(loanId="dummy")


@pytest.mark.asyncio
async def test_update_loan_max_tenor_raises_not_implemented():
    """The ``update_loan_max_tenor`` endpoint should be callable and raise NotImplementedError."""
    assert hasattr(module, "update_loan_max_tenor")
    func = getattr(module, "update_loan_max_tenor")
    assert callable(func), "update_loan_max_tenor is not callable"
    with pytest.raises(NotImplementedError):
        await func(loanId="dummy", request={})


@pytest.mark.asyncio
async def test_bulk_update_max_tenor_raises_not_implemented():
    """The ``bulk_update_max_tenor`` endpoint should be callable and raise NotImplementedError."""
    assert hasattr(module, "bulk_update_max_tenor")
    func = getattr(module, "bulk_update_max_tenor")
    assert callable(func), "bulk_update_max_tenor is not callable"
    with pytest.raises(NotImplementedError):
        await func()


@pytest.mark.asyncio
async def test_delete_loan_raises_not_implemented():
    """The ``delete_loan`` endpoint should be callable and raise NotImplementedError."""
    assert hasattr(module, "delete_loan")
    func = getattr(module, "delete_loan")
    assert callable(func), "delete_loan is not callable"
    with pytest.raises(NotImplementedError):
        await func(loanId="dummy")