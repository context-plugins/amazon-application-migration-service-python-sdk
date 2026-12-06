<!-- Generated file — do not edit; regenerated with the SDK. -->

# Waves — operations

Accessor: `client.waves` · Source: `amazon_application_migration_service/apis/waves.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.waves.associate_applications

- **Route**: `POST /AssociateApplications`
- **Auth**: `sigv4`
- **Signature**: `def associate_applications(*, body: AssociateApplicationsRequest | AssociateApplicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateApplicationsErrorBody]`
- **Error**: `AssociateApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssociateApplicationsRequest` | `amazon_application_migration_service/models/associate_applications_request.py` |
| `AssociateApplicationsRequestDict` | `amazon_application_migration_service/models/associate_applications_request.py` |
| `AssociateApplicationsErrorBody` | `amazon_application_migration_service/errors/associate_applications_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.waves.create_wave

- **Route**: `POST /CreateWave`
- **Auth**: `sigv4`
- **Signature**: `def create_wave(*, body: CreateWaveRequest | CreateWaveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Wave`
- **Returns (raw)**: `ApiResult[Wave, CreateWaveErrorBody]`
- **Error**: `CreateWaveErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateWaveRequest` | `amazon_application_migration_service/models/create_wave_request.py` |
| `CreateWaveRequestDict` | `amazon_application_migration_service/models/create_wave_request.py` |
| `Wave` | `amazon_application_migration_service/models/wave.py` |
| `CreateWaveErrorBody` | `amazon_application_migration_service/errors/create_wave_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.waves.delete_wave

- **Route**: `POST /DeleteWave`
- **Auth**: `sigv4`
- **Signature**: `def delete_wave(*, body: DeleteWaveRequest | DeleteWaveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteWaveErrorBody]`
- **Error**: `DeleteWaveErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWaveRequest` | `amazon_application_migration_service/models/delete_wave_request.py` |
| `DeleteWaveRequestDict` | `amazon_application_migration_service/models/delete_wave_request.py` |
| `DeleteWaveErrorBody` | `amazon_application_migration_service/errors/delete_wave_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.waves.list_waves

- **Route**: `POST /ListWaves`
- **Auth**: `sigv4`
- **Signature**: `def list_waves(*, body: ListWavesRequest | ListWavesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListWavesResponse`
- **Returns (raw)**: `ApiResult[ListWavesResponse, ListWavesErrorBody]`
- **Error**: `ListWavesErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWavesRequest` | `amazon_application_migration_service/models/list_waves_request.py` |
| `ListWavesRequestDict` | `amazon_application_migration_service/models/list_waves_request.py` |
| `ListWavesResponse` | `amazon_application_migration_service/models/list_waves_response.py` |
| `ListWavesErrorBody` | `amazon_application_migration_service/errors/list_waves_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |

### client.waves.update_wave

- **Route**: `POST /UpdateWave`
- **Auth**: `sigv4`
- **Signature**: `def update_wave(*, body: UpdateWaveRequest | UpdateWaveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Wave`
- **Returns (raw)**: `ApiResult[Wave, UpdateWaveErrorBody]`
- **Error**: `UpdateWaveErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateWaveRequest` | `amazon_application_migration_service/models/update_wave_request.py` |
| `UpdateWaveRequestDict` | `amazon_application_migration_service/models/update_wave_request.py` |
| `Wave` | `amazon_application_migration_service/models/wave.py` |
| `UpdateWaveErrorBody` | `amazon_application_migration_service/errors/update_wave_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

