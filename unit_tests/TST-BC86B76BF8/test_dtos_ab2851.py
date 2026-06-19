import importlib
import pytest

module = importlib.import_module("BLD-6AA72CDD61.models.dtos")


def test_LoanDTO_exported_and_callable():
    """Ensure LoanDTO is exported and can be instantiated with required fields."""
    assert hasattr(module, "LoanDTO")
    LoanDTO = getattr(module, "LoanDTO")
    # Instantiate with minimal required data
    instance = LoanDTO(
        loan_id="loan123",
        principal_amount=100000,
        tenor_months=12,
        max_tenor_months=120,
        created_timestamp="2023-01-01T00:00:00Z",
        status="ACTIVE",
    )
    # Verify fields are set correctly
    assert instance.loan_id == "loan123"
    assert instance.principal_amount == 100000
    assert instance.tenor_months == 12
    assert instance.max_tenor_months == 120
    assert instance.created_timestamp == "2023-01-01T00:00:00Z"
    assert instance.status == "ACTIVE"


def test_LoanCreateRequestDTO_exported_and_callable():
    """Ensure LoanCreateRequestDTO is exported and can be instantiated."""
    assert hasattr(module, "LoanCreateRequestDTO")
    LoanCreateRequestDTO = getattr(module, "LoanCreateRequestDTO")
    instance = LoanCreateRequestDTO(
        principal_amount=50000,
        tenor_months=24,
        interest_rate_percent=5,
    )
    assert instance.principal_amount == 50000
    assert instance.tenor_months == 24
    assert instance.interest_rate_percent == 5


def test_LoanResponseDTO_exported_and_callable():
    """Ensure LoanResponseDTO is exported and wraps a LoanDTO."""
    assert hasattr(module, "LoanResponseDTO")
    LoanResponseDTO = getattr(module, "LoanResponseDTO")
    # Reuse LoanDTO from the module
    LoanDTO = getattr(module, "LoanDTO")
    loan = LoanDTO(
        loan_id="loan456",
        principal_amount=200000,
        tenor_months=36,
        max_tenor_months=120,
        created_timestamp="2023-02-01T00:00:00Z",
        status="ACTIVE",
    )
    response = LoanResponseDTO(loan=loan)
    assert response.loan == loan


def test_LoanMaxTenorUpdateDTO_exported_and_callable():
    """Ensure LoanMaxTenorUpdateDTO is exported and can be instantiated."""
    assert hasattr(module, "LoanMaxTenorUpdateDTO")
    LoanMaxTenorUpdateDTO = getattr(module, "LoanMaxTenorUpdateDTO")
    instance = LoanMaxTenorUpdateDTO(max_tenor_months=120)
    assert instance.max_tenor_months == 120


def test_BulkMaxTenorUpdateDTO_exported_and_callable():
    """Ensure BulkMaxTenorUpdateDTO is exported and can be instantiated."""
    assert hasattr(module, "BulkMaxTenorUpdateDTO")
    BulkMaxTenorUpdateDTO = getattr(module, "BulkMaxTenorUpdateDTO")
    instance = BulkMaxTenorUpdateDTO(max_tenor_months=120)
    assert instance.max_tenor_months == 120


def test_LoanDeleteResponseDTO_exported_and_callable():
    """Ensure LoanDeleteResponseDTO is exported and can be instantiated."""
    assert hasattr(module, "LoanDeleteResponseDTO")
    LoanDeleteResponseDTO = getattr(module, "LoanDeleteResponseDTO")
    instance = LoanDeleteResponseDTO(loan_id="loan789", deleted=True)
    assert instance.loan_id == "loan789"
    assert instance.deleted is True