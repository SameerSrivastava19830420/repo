from __future__ import annotations
from typing import Optional, Any
from pydantic import BaseModel, Field

class LoanDTO(BaseModel):
    """Represents a loan entity as stored and retrieved from the system."""
    loan_id: str = Field(..., description="Unique identifier of the loan.")
    principal_amount: int = Field(..., description="Original amount of the loan in the smallest currency unit.")
    tenor_months: int = Field(..., description="Current tenor of the loan in months.")
    max_tenor_months: int = Field(..., description="Maximum allowed tenor for the loan. Business rule enforces this to be 120.")
    interest_rate_percent: Optional[int] = Field(None, description="Annual interest rate expressed as a percentage.")
    created_timestamp: str = Field(..., description="Date‑time when the loan record was created.")
    updated_timestamp: Optional[str] = Field(None, description="Date‑time of the last update to the loan record.")
    status: str = Field(..., description="Current lifecycle status of the loan (e.g., ACTIVE, CLOSED).")

class LoanCreateRequestDTO(BaseModel):
    """Payload for creating a new loan via POST /api/loans."""
    principal_amount: int = Field(..., description="Requested loan amount in the smallest currency unit.")
    tenor_months: int = Field(..., description="Requested tenor in months. Must not exceed 120.")
    interest_rate_percent: Optional[int] = Field(None, description="Desired annual interest rate as a percentage.")

class LoanResponseDTO(BaseModel):
    """Standard response object returned by GET /api/loans/{loanId}."""
    loan: LoanDTO = Field(..., description="The loan details.")

class LoanMaxTenorUpdateDTO(BaseModel):
    """Payload for updating the max tenor of a specific loan via PATCH /api/loans/{loanId}/max-tenor."""
    max_tenor_months: int = Field(..., description="New maximum tenor value. Business rule forces this to 120.")

class BulkMaxTenorUpdateDTO(BaseModel):
    """Payload for updating max tenor for all loans via PUT /api/loans/max-tenor."""
    max_tenor_months: int = Field(..., description="New maximum tenor to apply to every loan. Must be 120 as per requirement.")

class LoanDeleteResponseDTO(BaseModel):
    """Response returned after successful DELETE /api/loans/{loanId}."""
    loan_id: str = Field(..., description="Identifier of the loan that was deleted.")
    deleted: bool = Field(..., description="Indicates successful deletion.")