<!-- Generated file — do not edit; regenerated with the SDK. -->

# Applications — operations

Accessor: `client.applications` · Source: `amazon_application_migration_service/apis/applications.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.applications.archive_application

- **Route**: `POST /ArchiveApplication`
- **Auth**: `sigv4`
- **Signature**: `def archive_application(*, body: ArchiveApplicationRequest | ArchiveApplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Application`
- **Returns (raw)**: `ApiResult[Application, ArchiveApplicationErrorBody]`
- **Error**: `ArchiveApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArchiveApplicationRequest` | `amazon_application_migration_service/models/archive_application_request.py` |
| `ArchiveApplicationRequestDict` | `amazon_application_migration_service/models/archive_application_request.py` |
| `Application` | `amazon_application_migration_service/models/application.py` |
| `ArchiveApplicationErrorBody` | `amazon_application_migration_service/errors/archive_application_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.applications.associate_source_servers

- **Route**: `POST /AssociateSourceServers`
- **Auth**: `sigv4`
- **Signature**: `def associate_source_servers(*, body: AssociateSourceServersRequest | AssociateSourceServersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateSourceServersErrorBody]`
- **Error**: `AssociateSourceServersErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssociateSourceServersRequest` | `amazon_application_migration_service/models/associate_source_servers_request.py` |
| `AssociateSourceServersRequestDict` | `amazon_application_migration_service/models/associate_source_servers_request.py` |
| `AssociateSourceServersErrorBody` | `amazon_application_migration_service/errors/associate_source_servers_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.applications.create_application

- **Route**: `POST /CreateApplication`
- **Auth**: `sigv4`
- **Signature**: `def create_application(*, body: CreateApplicationRequest | CreateApplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Application`
- **Returns (raw)**: `ApiResult[Application, CreateApplicationErrorBody]`
- **Error**: `CreateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateApplicationRequest` | `amazon_application_migration_service/models/create_application_request.py` |
| `CreateApplicationRequestDict` | `amazon_application_migration_service/models/create_application_request.py` |
| `Application` | `amazon_application_migration_service/models/application.py` |
| `CreateApplicationErrorBody` | `amazon_application_migration_service/errors/create_application_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.applications.delete_application

- **Route**: `POST /DeleteApplication`
- **Auth**: `sigv4`
- **Signature**: `def delete_application(*, body: DeleteApplicationRequest | DeleteApplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteApplicationErrorBody]`
- **Error**: `DeleteApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApplicationRequest` | `amazon_application_migration_service/models/delete_application_request.py` |
| `DeleteApplicationRequestDict` | `amazon_application_migration_service/models/delete_application_request.py` |
| `DeleteApplicationErrorBody` | `amazon_application_migration_service/errors/delete_application_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.applications.disassociate_source_servers

- **Route**: `POST /DisassociateSourceServers`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_source_servers(*, body: DisassociateSourceServersRequest | DisassociateSourceServersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateSourceServersErrorBody]`
- **Error**: `DisassociateSourceServersErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateSourceServersRequest` | `amazon_application_migration_service/models/disassociate_source_servers_request.py` |
| `DisassociateSourceServersRequestDict` | `amazon_application_migration_service/models/disassociate_source_servers_request.py` |
| `DisassociateSourceServersErrorBody` | `amazon_application_migration_service/errors/disassociate_source_servers_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.applications.list_applications

- **Route**: `POST /ListApplications`
- **Auth**: `sigv4`
- **Signature**: `def list_applications(*, body: ListApplicationsRequest | ListApplicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListApplicationsResponse`
- **Returns (raw)**: `ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]`
- **Error**: `ListApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListApplicationsRequest` | `amazon_application_migration_service/models/list_applications_request.py` |
| `ListApplicationsRequestDict` | `amazon_application_migration_service/models/list_applications_request.py` |
| `ListApplicationsResponse` | `amazon_application_migration_service/models/list_applications_response.py` |
| `ListApplicationsErrorBody` | `amazon_application_migration_service/errors/list_applications_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |

### client.applications.unarchive_application

- **Route**: `POST /UnarchiveApplication`
- **Auth**: `sigv4`
- **Signature**: `def unarchive_application(*, body: UnarchiveApplicationRequest | UnarchiveApplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Application`
- **Returns (raw)**: `ApiResult[Application, UnarchiveApplicationErrorBody]`
- **Error**: `UnarchiveApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UnarchiveApplicationRequest` | `amazon_application_migration_service/models/unarchive_application_request.py` |
| `UnarchiveApplicationRequestDict` | `amazon_application_migration_service/models/unarchive_application_request.py` |
| `Application` | `amazon_application_migration_service/models/application.py` |
| `UnarchiveApplicationErrorBody` | `amazon_application_migration_service/errors/unarchive_application_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.applications.update_application

- **Route**: `POST /UpdateApplication`
- **Auth**: `sigv4`
- **Signature**: `def update_application(*, body: UpdateApplicationRequest | UpdateApplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Application`
- **Returns (raw)**: `ApiResult[Application, UpdateApplicationErrorBody]`
- **Error**: `UpdateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateApplicationRequest` | `amazon_application_migration_service/models/update_application_request.py` |
| `UpdateApplicationRequestDict` | `amazon_application_migration_service/models/update_application_request.py` |
| `Application` | `amazon_application_migration_service/models/application.py` |
| `UpdateApplicationErrorBody` | `amazon_application_migration_service/errors/update_application_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

