<!-- Generated file — do not edit; regenerated with the SDK. -->

# Replication — operations

Accessor: `client.replication` · Source: `amazon_application_migration_service/apis/replication.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.replication.create_replication_configuration_template

- **Route**: `POST /CreateReplicationConfigurationTemplate`
- **Auth**: `sigv4`
- **Signature**: `def create_replication_configuration_template(*, body: CreateReplicationConfigurationTemplateRequest | CreateReplicationConfigurationTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ReplicationConfigurationTemplate`
- **Returns (raw)**: `ApiResult[ReplicationConfigurationTemplate, CreateReplicationConfigurationTemplateErrorBody]`
- **Error**: `CreateReplicationConfigurationTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `AccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateReplicationConfigurationTemplateRequest` | `amazon_application_migration_service/models/create_replication_configuration_template_request.py` |
| `CreateReplicationConfigurationTemplateRequestDict` | `amazon_application_migration_service/models/create_replication_configuration_template_request.py` |
| `ReplicationConfigurationTemplate` | `amazon_application_migration_service/models/replication_configuration_template.py` |
| `CreateReplicationConfigurationTemplateErrorBody` | `amazon_application_migration_service/errors/create_replication_configuration_template_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |

### client.replication.delete_replication_configuration_template

- **Route**: `POST /DeleteReplicationConfigurationTemplate`
- **Auth**: `sigv4`
- **Signature**: `def delete_replication_configuration_template(*, body: DeleteReplicationConfigurationTemplateRequest | DeleteReplicationConfigurationTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteReplicationConfigurationTemplateErrorBody]`
- **Error**: `DeleteReplicationConfigurationTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteReplicationConfigurationTemplateRequest` | `amazon_application_migration_service/models/delete_replication_configuration_template_request.py` |
| `DeleteReplicationConfigurationTemplateRequestDict` | `amazon_application_migration_service/models/delete_replication_configuration_template_request.py` |
| `DeleteReplicationConfigurationTemplateErrorBody` | `amazon_application_migration_service/errors/delete_replication_configuration_template_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.replication.describe_replication_configuration_templates

- **Route**: `POST /DescribeReplicationConfigurationTemplates`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_configuration_templates(*, body: DescribeReplicationConfigurationTemplatesRequest | DescribeReplicationConfigurationTemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeReplicationConfigurationTemplatesResponse`
- **Returns (raw)**: `ApiResult[DescribeReplicationConfigurationTemplatesResponse, DescribeReplicationConfigurationTemplatesErrorBody]`
- **Error**: `DescribeReplicationConfigurationTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeReplicationConfigurationTemplatesRequest` | `amazon_application_migration_service/models/describe_replication_configuration_templates_request.py` |
| `DescribeReplicationConfigurationTemplatesRequestDict` | `amazon_application_migration_service/models/describe_replication_configuration_templates_request.py` |
| `DescribeReplicationConfigurationTemplatesResponse` | `amazon_application_migration_service/models/describe_replication_configuration_templates_response.py` |
| `DescribeReplicationConfigurationTemplatesErrorBody` | `amazon_application_migration_service/errors/describe_replication_configuration_templates_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.replication.get_replication_configuration

- **Route**: `POST /GetReplicationConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def get_replication_configuration(*, body: GetReplicationConfigurationRequest | GetReplicationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ReplicationConfiguration`
- **Returns (raw)**: `ApiResult[ReplicationConfiguration, GetReplicationConfigurationErrorBody]`
- **Error**: `GetReplicationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetReplicationConfigurationRequest` | `amazon_application_migration_service/models/get_replication_configuration_request.py` |
| `GetReplicationConfigurationRequestDict` | `amazon_application_migration_service/models/get_replication_configuration_request.py` |
| `ReplicationConfiguration` | `amazon_application_migration_service/models/replication_configuration.py` |
| `GetReplicationConfigurationErrorBody` | `amazon_application_migration_service/errors/get_replication_configuration_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.replication.retry_data_replication

- **Route**: `POST /RetryDataReplication`
- **Auth**: `sigv4`
- **Signature**: `def retry_data_replication(*, body: RetryDataReplicationRequest | RetryDataReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SourceServer`
- **Returns (raw)**: `ApiResult[SourceServer, RetryDataReplicationErrorBody]`
- **Error**: `RetryDataReplicationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RetryDataReplicationRequest` | `amazon_application_migration_service/models/retry_data_replication_request.py` |
| `RetryDataReplicationRequestDict` | `amazon_application_migration_service/models/retry_data_replication_request.py` |
| `SourceServer` | `amazon_application_migration_service/models/source_server.py` |
| `RetryDataReplicationErrorBody` | `amazon_application_migration_service/errors/retry_data_replication_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.replication.update_replication_configuration

- **Route**: `POST /UpdateReplicationConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def update_replication_configuration(*, body: UpdateReplicationConfigurationRequest | UpdateReplicationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ReplicationConfiguration`
- **Returns (raw)**: `ApiResult[ReplicationConfiguration, UpdateReplicationConfigurationErrorBody]`
- **Error**: `UpdateReplicationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateReplicationConfigurationRequest` | `amazon_application_migration_service/models/update_replication_configuration_request.py` |
| `UpdateReplicationConfigurationRequestDict` | `amazon_application_migration_service/models/update_replication_configuration_request.py` |
| `ReplicationConfiguration` | `amazon_application_migration_service/models/replication_configuration.py` |
| `UpdateReplicationConfigurationErrorBody` | `amazon_application_migration_service/errors/update_replication_configuration_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.replication.update_replication_configuration_template

- **Route**: `POST /UpdateReplicationConfigurationTemplate`
- **Auth**: `sigv4`
- **Signature**: `def update_replication_configuration_template(*, body: UpdateReplicationConfigurationTemplateRequest | UpdateReplicationConfigurationTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ReplicationConfigurationTemplate`
- **Returns (raw)**: `ApiResult[ReplicationConfigurationTemplate, UpdateReplicationConfigurationTemplateErrorBody]`
- **Error**: `UpdateReplicationConfigurationTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateReplicationConfigurationTemplateRequest` | `amazon_application_migration_service/models/update_replication_configuration_template_request.py` |
| `UpdateReplicationConfigurationTemplateRequestDict` | `amazon_application_migration_service/models/update_replication_configuration_template_request.py` |
| `ReplicationConfigurationTemplate` | `amazon_application_migration_service/models/replication_configuration_template.py` |
| `UpdateReplicationConfigurationTemplateErrorBody` | `amazon_application_migration_service/errors/update_replication_configuration_template_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

