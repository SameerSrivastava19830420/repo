# Unit Test Plan — TST-BC86B76BF8

- Requirement: **REQ-B0691C3023** — Change Max Tenor to 120 Months for all Loans
- Code bundle: **BLD-6AA72CDD61** — Code bundle for LLD for HLD for Change Max Tenor to 120 Months for all Loans
- Source files targeted: **6**
- ID-reference traceability: **0 / 2** clauses
  _(counts FR/NFR/BR ids mentioned in test source — NOT behavioural coverage)_

## Per-file plan

### `BLD-6AA72CDD61/api/routes.py`
- Test file: `TST-BC86B76BF8/test_routes_084cef.py` (generator: **llm**)
- Mocks/fixtures: _none_
- Negative paths covered: `NotImplementedError`

| Test function | Assertions | Markers | Intent |
|---|---:|---|---|
| `test_module_exports_router` | 2 | — | The module should export a FastAPI APIRouter instance named ``router``. |
| `test_create_loan_raises_not_implemented` | 2 | — | The ``create_loan`` endpoint should be callable and raise NotImplementedError. |
| `test_get_loan_raises_not_implemented` | 2 | — | The ``get_loan`` endpoint should be callable and raise NotImplementedError. |
| `test_update_loan_max_tenor_raises_not_implemented` | 2 | — | The ``update_loan_max_tenor`` endpoint should be callable and raise NotImplementedError. |
| `test_bulk_update_max_tenor_raises_not_implemented` | 2 | — | The ``bulk_update_max_tenor`` endpoint should be callable and raise NotImplementedError. |
| `test_delete_loan_raises_not_implemented` | 2 | — | The ``delete_loan`` endpoint should be callable and raise NotImplementedError. |

### `BLD-6AA72CDD61/models/dtos.py`
- Test file: `TST-BC86B76BF8/test_dtos_ab2851.py` (generator: **llm**)
- Mocks/fixtures: _none_

| Test function | Assertions | Markers | Intent |
|---|---:|---|---|
| `test_LoanDTO_exported_and_callable` | 7 | — | Ensure LoanDTO is exported and can be instantiated with required fields. |
| `test_LoanCreateRequestDTO_exported_and_callable` | 4 | — | Ensure LoanCreateRequestDTO is exported and can be instantiated. |
| `test_LoanResponseDTO_exported_and_callable` | 2 | — | Ensure LoanResponseDTO is exported and wraps a LoanDTO. |
| `test_LoanMaxTenorUpdateDTO_exported_and_callable` | 2 | — | Ensure LoanMaxTenorUpdateDTO is exported and can be instantiated. |
| `test_BulkMaxTenorUpdateDTO_exported_and_callable` | 2 | — | Ensure BulkMaxTenorUpdateDTO is exported and can be instantiated. |
| `test_LoanDeleteResponseDTO_exported_and_callable` | 3 | — | Ensure LoanDeleteResponseDTO is exported and can be instantiated. |

### `BLD-6AA72CDD61/repositories/loan_lifecycle_repository.py`
- Test file: `TST-BC86B76BF8/test_loan_lifecycle_repository_9edc6b.py` (generator: **llm**)
- Mocks/fixtures: _none_
- Negative paths covered: `NotImplementedError`

| Test function | Assertions | Markers | Intent |
|---|---:|---|---|
| `test_LoanLifecycleRepository_exported` | 1 | — | Test that the LoanLifecycleRepository class is exported by the module. |
| `test_LoanLifecycleRepository_handle_callable` | 1 | — | Test that the handle method of the LoanLifecycleRepository class is callable. |
| `test_LoanLifecycleRepository_handle_raises_NotImplementedError` | 0 | — | Test that the handle method of the LoanLifecycleRepository class raises a NotImplementedError. |

### `BLD-6AA72CDD61/services/api_gateway.py`
- Test file: `TST-BC86B76BF8/test_api_gateway_12b614.py` (generator: **fallback_skeleton**)
- Mocks/fixtures: _none_

| Test function | Assertions | Markers | Intent |
|---|---:|---|---|
| `test_module_imports` | 1 | — | Imports BLD-6AA72CDD61.services.api_gateway cleanly. |
| `test_apigateway_class_exists` | 2 | — | ApiGateway is exported by the module. |
| `test_apigateway_handle_callable` | 1 | — | ApiGateway.handle is exposed and callable. |

### `BLD-6AA72CDD61/services/database.py`
- Test file: `TST-BC86B76BF8/test_database_32f5b4.py` (generator: **llm**)
- Mocks/fixtures: _none_
- Negative paths covered: `NotImplementedError`

| Test function | Assertions | Markers | Intent |
|---|---:|---|---|
| `test_Database_handle_raises_not_implemented` | 3 | — | Smoke test that the Database class is exported, its handle method is callable, |

### `BLD-6AA72CDD61/services/loan_lifecycle_service.py`
- Test file: `TST-BC86B76BF8/test_loan_lifecycle_service_ec3d80.py` (generator: **llm**)
- Mocks/fixtures: _none_
- Negative paths covered: `NotImplementedError`, `ValueError`

| Test function | Assertions | Markers | Intent |
|---|---:|---|---|
| `test_loanlifecycleservice_is_exported` | 1 | — | Ensure LoanLifecycleService class is exported from the module. |
| `test_loanlifecycleservice_handle_signature_and_callable` | 2 | — | Smoke test that the handle method exists and is callable. |
| `test_handle_raises_value_error_on_none_request` | 1 | — | handle should raise ValueError when the request argument is None. |
| `test_handle_raises_value_error_when_tenor_exceeds_max` | 1 | — | handle should raise ValueError if request.tenor > 120. |
| `test_handle_raises_not_implemented_for_valid_input` | 1 | — | When request is valid and tenor <= 120, handle should raise NotImplementedError. |

## ID-reference traceability matrix

| Kind | Id | Text | Id referenced | Test functions |
|---|---|---|:---:|---|
| FR | `FR-1` | The system shall set the maximum loan tenor to 120 months for all loan products. | — | _none_ |
| BR | `BR-1` | The maximum tenor for any loan must be exactly 120 months. | — | _none_ |

> Generated deterministically from the suite's unit-test files and the source requirement — no LLM call.
