<!-- Generated file — do not edit; regenerated with the SDK. -->

# SourceServers — operations

Accessor: `client.source_servers` · Source: `amazon_application_migration_service/apis/source_servers.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.source_servers.delete_source_server

- **Route**: `POST /DeleteSourceServer`
- **Auth**: `sigv4`
- **Signature**: `def delete_source_server(*, body: DeleteSourceServerRequest | DeleteSourceServerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSourceServerErrorBody]`
- **Error**: `DeleteSourceServerErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSourceServerRequest` | `amazon_application_migration_service/models/delete_source_server_request.py` |
| `DeleteSourceServerRequestDict` | `amazon_application_migration_service/models/delete_source_server_request.py` |
| `DeleteSourceServerErrorBody` | `amazon_application_migration_service/errors/delete_source_server_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.source_servers.describe_source_servers

- **Route**: `POST /DescribeSourceServers`
- **Auth**: `sigv4`
- **Signature**: `def describe_source_servers(*, body: DescribeSourceServersRequest | DescribeSourceServersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeSourceServersResponse`
- **Returns (raw)**: `ApiResult[DescribeSourceServersResponse, DescribeSourceServersErrorBody]`
- **Error**: `DescribeSourceServersErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeSourceServersRequest` | `amazon_application_migration_service/models/describe_source_servers_request.py` |
| `DescribeSourceServersRequestDict` | `amazon_application_migration_service/models/describe_source_servers_request.py` |
| `DescribeSourceServersResponse` | `amazon_application_migration_service/models/describe_source_servers_response.py` |
| `DescribeSourceServersErrorBody` | `amazon_application_migration_service/errors/describe_source_servers_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |

### client.source_servers.disconnect_from_service

- **Route**: `POST /DisconnectFromService`
- **Auth**: `sigv4`
- **Signature**: `def disconnect_from_service(*, body: DisconnectFromServiceRequest | DisconnectFromServiceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SourceServer`
- **Returns (raw)**: `ApiResult[SourceServer, DisconnectFromServiceErrorBody]`
- **Error**: `DisconnectFromServiceErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisconnectFromServiceRequest` | `amazon_application_migration_service/models/disconnect_from_service_request.py` |
| `DisconnectFromServiceRequestDict` | `amazon_application_migration_service/models/disconnect_from_service_request.py` |
| `SourceServer` | `amazon_application_migration_service/models/source_server.py` |
| `DisconnectFromServiceErrorBody` | `amazon_application_migration_service/errors/disconnect_from_service_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.source_servers.initialize_service

- **Route**: `POST /InitializeService`
- **Auth**: `sigv4`
- **Signature**: `def initialize_service(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], InitializeServiceErrorBody]`
- **Error**: `InitializeServiceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InitializeServiceErrorBody` | `amazon_application_migration_service/errors/initialize_service_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |

### client.source_servers.mark_as_archived

- **Route**: `POST /MarkAsArchived`
- **Auth**: `sigv4`
- **Signature**: `def mark_as_archived(*, body: MarkAsArchivedRequest | MarkAsArchivedRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SourceServer`
- **Returns (raw)**: `ApiResult[SourceServer, MarkAsArchivedErrorBody]`
- **Error**: `MarkAsArchivedErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MarkAsArchivedRequest` | `amazon_application_migration_service/models/mark_as_archived_request.py` |
| `MarkAsArchivedRequestDict` | `amazon_application_migration_service/models/mark_as_archived_request.py` |
| `SourceServer` | `amazon_application_migration_service/models/source_server.py` |
| `MarkAsArchivedErrorBody` | `amazon_application_migration_service/errors/mark_as_archived_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

