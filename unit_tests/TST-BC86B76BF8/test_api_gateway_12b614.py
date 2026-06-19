"""Auto-generated smoke tests — deterministic fallback (LLM unavailable)."""
import importlib
import pytest


def test_module_imports():
    """Imports BLD-6AA72CDD61.services.api_gateway cleanly."""
    mod = importlib.import_module('BLD-6AA72CDD61.services.api_gateway')
    assert mod is not None


def test_apigateway_class_exists():
    """ApiGateway is exported by the module."""
    mod = importlib.import_module('BLD-6AA72CDD61.services.api_gateway')
    assert hasattr(mod, 'ApiGateway'), 'ApiGateway' + ' not exported'
    cls = getattr(mod, 'ApiGateway')
    assert isinstance(cls, type)

def test_apigateway_handle_callable():
    """ApiGateway.handle is exposed and callable."""
    mod = importlib.import_module('BLD-6AA72CDD61.services.api_gateway')
    cls = getattr(mod, 'ApiGateway')
    assert callable(getattr(cls, 'handle', None))
