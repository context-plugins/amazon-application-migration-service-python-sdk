<!-- Generated file — do not edit; regenerated with the SDK. -->

# LifecycleHooks — operations

Accessor: `client.lifecycle_hooks` · Source: `amazon_application_migration_service/apis/lifecycle_hooks.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lifecycle_hooks.list_source_server_actions

- **Route**: `POST /ListSourceServerActions`
- **Auth**: `sigv4`
- **Signature**: `def list_source_server_actions(*, body: ListSourceServerActionsRequest | ListSourceServerActionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListSourceServerActionsResponse`
- **Returns (raw)**: `ApiResult[ListSourceServerActionsResponse, ListSourceServerActionsErrorBody]`
- **Error**: `ListSourceServerActionsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSourceServerActionsRequest` | `amazon_application_migration_service/models/list_source_server_actions_request.py` |
| `ListSourceServerActionsRequestDict` | `amazon_application_migration_service/models/list_source_server_actions_request.py` |
| `ListSourceServerActionsResponse` | `amazon_application_migration_service/models/list_source_server_actions_response.py` |
| `ListSourceServerActionsErrorBody` | `amazon_application_migration_service/errors/list_source_server_actions_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.lifecycle_hooks.list_template_actions

- **Route**: `POST /ListTemplateActions`
- **Auth**: `sigv4`
- **Signature**: `def list_template_actions(*, body: ListTemplateActionsRequest | ListTemplateActionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListTemplateActionsResponse`
- **Returns (raw)**: `ApiResult[ListTemplateActionsResponse, ListTemplateActionsErrorBody]`
- **Error**: `ListTemplateActionsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTemplateActionsRequest` | `amazon_application_migration_service/models/list_template_actions_request.py` |
| `ListTemplateActionsRequestDict` | `amazon_application_migration_service/models/list_template_actions_request.py` |
| `ListTemplateActionsResponse` | `amazon_application_migration_service/models/list_template_actions_response.py` |
| `ListTemplateActionsErrorBody` | `amazon_application_migration_service/errors/list_template_actions_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

