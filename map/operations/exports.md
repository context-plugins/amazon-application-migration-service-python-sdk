<!-- Generated file — do not edit; regenerated with the SDK. -->

# Exports — operations

Accessor: `client.exports` · Source: `amazon_application_migration_service/apis/exports.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.exports.list_export_errors

- **Route**: `POST /ListExportErrors`
- **Auth**: `sigv4`
- **Signature**: `def list_export_errors(*, body: ListExportErrorsRequest | ListExportErrorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListExportErrorsResponse`
- **Returns (raw)**: `ApiResult[ListExportErrorsResponse, ListExportErrorsErrorBody]`
- **Error**: `ListExportErrorsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListExportErrorsRequest` | `amazon_application_migration_service/models/list_export_errors_request.py` |
| `ListExportErrorsRequestDict` | `amazon_application_migration_service/models/list_export_errors_request.py` |
| `ListExportErrorsResponse` | `amazon_application_migration_service/models/list_export_errors_response.py` |
| `ListExportErrorsErrorBody` | `amazon_application_migration_service/errors/list_export_errors_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |

