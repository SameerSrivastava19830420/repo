"""FastAPI router for loan management endpoints.

Provides CRUD operations and bulk update for loan max tenor, all owned by the ApiGateway component.
"""
from fastapi import APIRouter, HTTPException

router = APIRouter()


# Owner: ApiGateway
@router.post("/api/loans", summary="Create a new loan; service will enforce max tenor of 120 months")
async def create_loan(request: dict):
    """
    Create a new loan.
    """
    raise NotImplementedError


# Owner: ApiGateway
@router.get("/api/loans/{loanId}", summary="Retrieve loan details")
async def get_loan(loanId: str):
    """
    Retrieve loan details by loanId.
    """
    raise NotImplementedError


# Owner: ApiGateway
@router.patch("/api/loans/{loanId}/max-tenor", summary="Update the max tenor for a specific loan (will be set to 120 months)")
async def update_loan_max_tenor(loanId: str, request: dict):
    """
    Update the max tenor for a specific loan.
    """
    raise NotImplementedError


# Owner: ApiGateway
@router.put("/api/loans/max-tenor", summary="Bulk update: set max tenor to 120 months for all loan products")
async def bulk_update_max_tenor():
    """
    Bulk update max tenor for all loan products.
    """
    raise NotImplementedError


# Owner: ApiGateway
@router.delete("/api/loans/{loanId}", summary="Delete a loan record")
async def delete_loan(loanId: str):
    """
    Delete a loan record by loanId.
    """
    raise NotImplementedError