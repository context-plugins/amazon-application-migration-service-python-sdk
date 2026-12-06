<!-- Generated file — do not edit; regenerated with the SDK. -->

# Launch — operations

Accessor: `client.launch` · Source: `amazon_application_migration_service/apis/launch.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.launch.create_launch_configuration_template

- **Route**: `POST /CreateLaunchConfigurationTemplate`
- **Auth**: `sigv4`
- **Signature**: `def create_launch_configuration_template(*, body: CreateLaunchConfigurationTemplateRequest | CreateLaunchConfigurationTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `LaunchConfigurationTemplate`
- **Returns (raw)**: `ApiResult[LaunchConfigurationTemplate, CreateLaunchConfigurationTemplateErrorBody]`
- **Error**: `CreateLaunchConfigurationTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `AccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateLaunchConfigurationTemplateRequest` | `amazon_application_migration_service/models/create_launch_configuration_template_request.py` |
| `CreateLaunchConfigurationTemplateRequestDict` | `amazon_application_migration_service/models/create_launch_configuration_template_request.py` |
| `LaunchConfigurationTemplate` | `amazon_application_migration_service/models/launch_configuration_template.py` |
| `CreateLaunchConfigurationTemplateErrorBody` | `amazon_application_migration_service/errors/create_launch_configuration_template_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |

### client.launch.delete_launch_configuration_template

- **Route**: `POST /DeleteLaunchConfigurationTemplate`
- **Auth**: `sigv4`
- **Signature**: `def delete_launch_configuration_template(*, body: DeleteLaunchConfigurationTemplateRequest | DeleteLaunchConfigurationTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteLaunchConfigurationTemplateErrorBody]`
- **Error**: `DeleteLaunchConfigurationTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteLaunchConfigurationTemplateRequest` | `amazon_application_migration_service/models/delete_launch_configuration_template_request.py` |
| `DeleteLaunchConfigurationTemplateRequestDict` | `amazon_application_migration_service/models/delete_launch_configuration_template_request.py` |
| `DeleteLaunchConfigurationTemplateErrorBody` | `amazon_application_migration_service/errors/delete_launch_configuration_template_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.launch.describe_launch_configuration_templates

- **Route**: `POST /DescribeLaunchConfigurationTemplates`
- **Auth**: `sigv4`
- **Signature**: `def describe_launch_configuration_templates(*, body: DescribeLaunchConfigurationTemplatesRequest | DescribeLaunchConfigurationTemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeLaunchConfigurationTemplatesResponse`
- **Returns (raw)**: `ApiResult[DescribeLaunchConfigurationTemplatesResponse, DescribeLaunchConfigurationTemplatesErrorBody]`
- **Error**: `DescribeLaunchConfigurationTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeLaunchConfigurationTemplatesRequest` | `amazon_application_migration_service/models/describe_launch_configuration_templates_request.py` |
| `DescribeLaunchConfigurationTemplatesRequestDict` | `amazon_application_migration_service/models/describe_launch_configuration_templates_request.py` |
| `DescribeLaunchConfigurationTemplatesResponse` | `amazon_application_migration_service/models/describe_launch_configuration_templates_response.py` |
| `DescribeLaunchConfigurationTemplatesErrorBody` | `amazon_application_migration_service/errors/describe_launch_configuration_templates_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.launch.get_launch_configuration

- **Route**: `POST /GetLaunchConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def get_launch_configuration(*, body: GetLaunchConfigurationRequest | GetLaunchConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `LaunchConfiguration`
- **Returns (raw)**: `ApiResult[LaunchConfiguration, GetLaunchConfigurationErrorBody]`
- **Error**: `GetLaunchConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLaunchConfigurationRequest` | `amazon_application_migration_service/models/get_launch_configuration_request.py` |
| `GetLaunchConfigurationRequestDict` | `amazon_application_migration_service/models/get_launch_configuration_request.py` |
| `LaunchConfiguration` | `amazon_application_migration_service/models/launch_configuration.py` |
| `GetLaunchConfigurationErrorBody` | `amazon_application_migration_service/errors/get_launch_configuration_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.launch.update_launch_configuration

- **Route**: `POST /UpdateLaunchConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def update_launch_configuration(*, body: UpdateLaunchConfigurationRequest | UpdateLaunchConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `LaunchConfiguration`
- **Returns (raw)**: `ApiResult[LaunchConfiguration, UpdateLaunchConfigurationErrorBody]`
- **Error**: `UpdateLaunchConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateLaunchConfigurationRequest` | `amazon_application_migration_service/models/update_launch_configuration_request.py` |
| `UpdateLaunchConfigurationRequestDict` | `amazon_application_migration_service/models/update_launch_configuration_request.py` |
| `LaunchConfiguration` | `amazon_application_migration_service/models/launch_configuration.py` |
| `UpdateLaunchConfigurationErrorBody` | `amazon_application_migration_service/errors/update_launch_configuration_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.launch.update_launch_configuration_template

- **Route**: `POST /UpdateLaunchConfigurationTemplate`
- **Auth**: `sigv4`
- **Signature**: `def update_launch_configuration_template(*, body: UpdateLaunchConfigurationTemplateRequest | UpdateLaunchConfigurationTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `LaunchConfigurationTemplate`
- **Returns (raw)**: `ApiResult[LaunchConfigurationTemplate, UpdateLaunchConfigurationTemplateErrorBody]`
- **Error**: `UpdateLaunchConfigurationTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateLaunchConfigurationTemplateRequest` | `amazon_application_migration_service/models/update_launch_configuration_template_request.py` |
| `UpdateLaunchConfigurationTemplateRequestDict` | `amazon_application_migration_service/models/update_launch_configuration_template_request.py` |
| `LaunchConfigurationTemplate` | `amazon_application_migration_service/models/launch_configuration_template.py` |
| `UpdateLaunchConfigurationTemplateErrorBody` | `amazon_application_migration_service/errors/update_launch_configuration_template_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

