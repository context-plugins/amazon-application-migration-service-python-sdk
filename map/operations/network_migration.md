<!-- Generated file — do not edit; regenerated with the SDK. -->

# NetworkMigration — operations

Accessor: `client.network_migration` · Source: `amazon_application_migration_service/apis/network_migration.py` · 25 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.network_migration.create_network_migration_definition

- **Route**: `POST /network-migration/CreateNetworkMigrationDefinition`
- **Auth**: `sigv4`
- **Signature**: `def create_network_migration_definition(*, body: NetworkMigrationCreateNetworkMigrationDefinitionRequest | NetworkMigrationCreateNetworkMigrationDefinitionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `NetworkMigrationDefinition`
- **Returns (raw)**: `ApiResult[NetworkMigrationDefinition, CreateNetworkMigrationDefinitionErrorBody]`
- **Error**: `CreateNetworkMigrationDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationCreateNetworkMigrationDefinitionRequest` | `amazon_application_migration_service/models/network_migration_create_network_migration_definition_request.py` |
| `NetworkMigrationCreateNetworkMigrationDefinitionRequestDict` | `amazon_application_migration_service/models/network_migration_create_network_migration_definition_request.py` |
| `NetworkMigrationDefinition` | `amazon_application_migration_service/models/network_migration_definition.py` |
| `CreateNetworkMigrationDefinitionErrorBody` | `amazon_application_migration_service/errors/create_network_migration_definition_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |

### client.network_migration.delete_network_migration_definition

- **Route**: `POST /network-migration/DeleteNetworkMigrationDefinition`
- **Auth**: `sigv4`
- **Signature**: `def delete_network_migration_definition(*, body: NetworkMigrationDeleteNetworkMigrationDefinitionRequest | NetworkMigrationDeleteNetworkMigrationDefinitionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteNetworkMigrationDefinitionErrorBody]`
- **Error**: `DeleteNetworkMigrationDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationDeleteNetworkMigrationDefinitionRequest` | `amazon_application_migration_service/models/network_migration_delete_network_migration_definition_request.py` |
| `NetworkMigrationDeleteNetworkMigrationDefinitionRequestDict` | `amazon_application_migration_service/models/network_migration_delete_network_migration_definition_request.py` |
| `DeleteNetworkMigrationDefinitionErrorBody` | `amazon_application_migration_service/errors/delete_network_migration_definition_error.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.network_migration.get_network_migration_definition

- **Route**: `POST /network-migration/GetNetworkMigrationDefinition`
- **Auth**: `sigv4`
- **Signature**: `def get_network_migration_definition(*, body: NetworkMigrationGetNetworkMigrationDefinitionRequest | NetworkMigrationGetNetworkMigrationDefinitionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `NetworkMigrationDefinition`
- **Returns (raw)**: `ApiResult[NetworkMigrationDefinition, GetNetworkMigrationDefinitionErrorBody]`
- **Error**: `GetNetworkMigrationDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationGetNetworkMigrationDefinitionRequest` | `amazon_application_migration_service/models/network_migration_get_network_migration_definition_request.py` |
| `NetworkMigrationGetNetworkMigrationDefinitionRequestDict` | `amazon_application_migration_service/models/network_migration_get_network_migration_definition_request.py` |
| `NetworkMigrationDefinition` | `amazon_application_migration_service/models/network_migration_definition.py` |
| `GetNetworkMigrationDefinitionErrorBody` | `amazon_application_migration_service/errors/get_network_migration_definition_error.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.network_migration.get_network_migration_mapper_segment_construct

- **Route**: `POST /network-migration/GetNetworkMigrationMapperSegmentConstruct`
- **Auth**: `sigv4`
- **Signature**: `def get_network_migration_mapper_segment_construct(*, body: NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest | NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetNetworkMigrationMapperSegmentConstructResponse`
- **Returns (raw)**: `ApiResult[GetNetworkMigrationMapperSegmentConstructResponse, GetNetworkMigrationMapperSegmentConstructErrorBody]`
- **Error**: `GetNetworkMigrationMapperSegmentConstructErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest` | `amazon_application_migration_service/models/network_migration_get_network_migration_mapper_segment_construct_request.py` |
| `NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequestDict` | `amazon_application_migration_service/models/network_migration_get_network_migration_mapper_segment_construct_request.py` |
| `GetNetworkMigrationMapperSegmentConstructResponse` | `amazon_application_migration_service/models/get_network_migration_mapper_segment_construct_response.py` |
| `GetNetworkMigrationMapperSegmentConstructErrorBody` | `amazon_application_migration_service/errors/get_network_migration_mapper_segment_construct_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.network_migration.list_import_file_enrichments

- **Route**: `POST /network-migration/ListImportFileEnrichments`
- **Auth**: `sigv4`
- **Signature**: `def list_import_file_enrichments(*, body: NetworkMigrationListImportFileEnrichmentsRequest | NetworkMigrationListImportFileEnrichmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListImportFileEnrichmentsResponse`
- **Returns (raw)**: `ApiResult[ListImportFileEnrichmentsResponse, ListImportFileEnrichmentsErrorBody]`
- **Error**: `ListImportFileEnrichmentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationListImportFileEnrichmentsRequest` | `amazon_application_migration_service/models/network_migration_list_import_file_enrichments_request.py` |
| `NetworkMigrationListImportFileEnrichmentsRequestDict` | `amazon_application_migration_service/models/network_migration_list_import_file_enrichments_request.py` |
| `ListImportFileEnrichmentsResponse` | `amazon_application_migration_service/models/list_import_file_enrichments_response.py` |
| `ListImportFileEnrichmentsErrorBody` | `amazon_application_migration_service/errors/list_import_file_enrichments_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |

### client.network_migration.list_network_migration_analyses

- **Route**: `POST /network-migration/ListNetworkMigrationAnalyses`
- **Auth**: `sigv4`
- **Signature**: `def list_network_migration_analyses(*, body: NetworkMigrationListNetworkMigrationAnalysesRequest | NetworkMigrationListNetworkMigrationAnalysesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListNetworkMigrationAnalysesResponse`
- **Returns (raw)**: `ApiResult[ListNetworkMigrationAnalysesResponse, ListNetworkMigrationAnalysesErrorBody]`
- **Error**: `ListNetworkMigrationAnalysesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationListNetworkMigrationAnalysesRequest` | `amazon_application_migration_service/models/network_migration_list_network_migration_analyses_request.py` |
| `NetworkMigrationListNetworkMigrationAnalysesRequestDict` | `amazon_application_migration_service/models/network_migration_list_network_migration_analyses_request.py` |
| `ListNetworkMigrationAnalysesResponse` | `amazon_application_migration_service/models/list_network_migration_analyses_response.py` |
| `ListNetworkMigrationAnalysesErrorBody` | `amazon_application_migration_service/errors/list_network_migration_analyses_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.list_network_migration_analysis_results

- **Route**: `POST /network-migration/ListNetworkMigrationAnalysisResults`
- **Auth**: `sigv4`
- **Signature**: `def list_network_migration_analysis_results(*, body: NetworkMigrationListNetworkMigrationAnalysisResultsRequest | NetworkMigrationListNetworkMigrationAnalysisResultsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListNetworkMigrationAnalysisResultsResponse`
- **Returns (raw)**: `ApiResult[ListNetworkMigrationAnalysisResultsResponse, ListNetworkMigrationAnalysisResultsErrorBody]`
- **Error**: `ListNetworkMigrationAnalysisResultsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationListNetworkMigrationAnalysisResultsRequest` | `amazon_application_migration_service/models/network_migration_list_network_migration_analysis_results_request.py` |
| `NetworkMigrationListNetworkMigrationAnalysisResultsRequestDict` | `amazon_application_migration_service/models/network_migration_list_network_migration_analysis_results_request.py` |
| `ListNetworkMigrationAnalysisResultsResponse` | `amazon_application_migration_service/models/list_network_migration_analysis_results_response.py` |
| `ListNetworkMigrationAnalysisResultsErrorBody` | `amazon_application_migration_service/errors/list_network_migration_analysis_results_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.list_network_migration_code_generation_segments

- **Route**: `POST /network-migration/ListNetworkMigrationCodeGenerationSegments`
- **Auth**: `sigv4`
- **Signature**: `def list_network_migration_code_generation_segments(*, body: NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest | NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListNetworkMigrationCodeGenerationSegmentsResponse`
- **Returns (raw)**: `ApiResult[ListNetworkMigrationCodeGenerationSegmentsResponse, ListNetworkMigrationCodeGenerationSegmentsErrorBody]`
- **Error**: `ListNetworkMigrationCodeGenerationSegmentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest` | `amazon_application_migration_service/models/network_migration_list_network_migration_code_generation_segments_request.py` |
| `NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequestDict` | `amazon_application_migration_service/models/network_migration_list_network_migration_code_generation_segments_request.py` |
| `ListNetworkMigrationCodeGenerationSegmentsResponse` | `amazon_application_migration_service/models/list_network_migration_code_generation_segments_response.py` |
| `ListNetworkMigrationCodeGenerationSegmentsErrorBody` | `amazon_application_migration_service/errors/list_network_migration_code_generation_segments_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.list_network_migration_code_generations

- **Route**: `POST /network-migration/ListNetworkMigrationCodeGenerations`
- **Auth**: `sigv4`
- **Signature**: `def list_network_migration_code_generations(*, body: NetworkMigrationListNetworkMigrationCodeGenerationsRequest | NetworkMigrationListNetworkMigrationCodeGenerationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListNetworkMigrationCodeGenerationsResponse`
- **Returns (raw)**: `ApiResult[ListNetworkMigrationCodeGenerationsResponse, ListNetworkMigrationCodeGenerationsErrorBody]`
- **Error**: `ListNetworkMigrationCodeGenerationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationListNetworkMigrationCodeGenerationsRequest` | `amazon_application_migration_service/models/network_migration_list_network_migration_code_generations_request.py` |
| `NetworkMigrationListNetworkMigrationCodeGenerationsRequestDict` | `amazon_application_migration_service/models/network_migration_list_network_migration_code_generations_request.py` |
| `ListNetworkMigrationCodeGenerationsResponse` | `amazon_application_migration_service/models/list_network_migration_code_generations_response.py` |
| `ListNetworkMigrationCodeGenerationsErrorBody` | `amazon_application_migration_service/errors/list_network_migration_code_generations_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.list_network_migration_definitions

- **Route**: `POST /network-migration/ListNetworkMigrationDefinitions`
- **Auth**: `sigv4`
- **Signature**: `def list_network_migration_definitions(*, body: NetworkMigrationListNetworkMigrationDefinitionsRequest | NetworkMigrationListNetworkMigrationDefinitionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListNetworkMigrationDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListNetworkMigrationDefinitionsResponse, ListNetworkMigrationDefinitionsErrorBody]`
- **Error**: `ListNetworkMigrationDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationListNetworkMigrationDefinitionsRequest` | `amazon_application_migration_service/models/network_migration_list_network_migration_definitions_request.py` |
| `NetworkMigrationListNetworkMigrationDefinitionsRequestDict` | `amazon_application_migration_service/models/network_migration_list_network_migration_definitions_request.py` |
| `ListNetworkMigrationDefinitionsResponse` | `amazon_application_migration_service/models/list_network_migration_definitions_response.py` |
| `ListNetworkMigrationDefinitionsErrorBody` | `amazon_application_migration_service/errors/list_network_migration_definitions_error.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |

### client.network_migration.list_network_migration_deployed_stacks

- **Route**: `POST /network-migration/ListNetworkMigrationDeployedStacks`
- **Auth**: `sigv4`
- **Signature**: `def list_network_migration_deployed_stacks(*, body: NetworkMigrationListNetworkMigrationDeployedStacksRequest | NetworkMigrationListNetworkMigrationDeployedStacksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListNetworkMigrationDeployedStacksResponse`
- **Returns (raw)**: `ApiResult[ListNetworkMigrationDeployedStacksResponse, ListNetworkMigrationDeployedStacksErrorBody]`
- **Error**: `ListNetworkMigrationDeployedStacksErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationListNetworkMigrationDeployedStacksRequest` | `amazon_application_migration_service/models/network_migration_list_network_migration_deployed_stacks_request.py` |
| `NetworkMigrationListNetworkMigrationDeployedStacksRequestDict` | `amazon_application_migration_service/models/network_migration_list_network_migration_deployed_stacks_request.py` |
| `ListNetworkMigrationDeployedStacksResponse` | `amazon_application_migration_service/models/list_network_migration_deployed_stacks_response.py` |
| `ListNetworkMigrationDeployedStacksErrorBody` | `amazon_application_migration_service/errors/list_network_migration_deployed_stacks_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.list_network_migration_deployments

- **Route**: `POST /network-migration/ListNetworkMigrationDeployments`
- **Auth**: `sigv4`
- **Signature**: `def list_network_migration_deployments(*, body: NetworkMigrationListNetworkMigrationDeploymentsRequest | NetworkMigrationListNetworkMigrationDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListNetworkMigrationDeployerJobResponse`
- **Returns (raw)**: `ApiResult[ListNetworkMigrationDeployerJobResponse, ListNetworkMigrationDeploymentsErrorBody]`
- **Error**: `ListNetworkMigrationDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationListNetworkMigrationDeploymentsRequest` | `amazon_application_migration_service/models/network_migration_list_network_migration_deployments_request.py` |
| `NetworkMigrationListNetworkMigrationDeploymentsRequestDict` | `amazon_application_migration_service/models/network_migration_list_network_migration_deployments_request.py` |
| `ListNetworkMigrationDeployerJobResponse` | `amazon_application_migration_service/models/list_network_migration_deployer_job_response.py` |
| `ListNetworkMigrationDeploymentsErrorBody` | `amazon_application_migration_service/errors/list_network_migration_deployments_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.list_network_migration_executions

- **Route**: `POST /network-migration/ListNetworkMigrationExecutions`
- **Auth**: `sigv4`
- **Signature**: `def list_network_migration_executions(*, body: NetworkMigrationListNetworkMigrationExecutionsRequest | NetworkMigrationListNetworkMigrationExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListNetworkMigrationExecutionsResponse`
- **Returns (raw)**: `ApiResult[ListNetworkMigrationExecutionsResponse, ListNetworkMigrationExecutionsErrorBody]`
- **Error**: `ListNetworkMigrationExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationListNetworkMigrationExecutionsRequest` | `amazon_application_migration_service/models/network_migration_list_network_migration_executions_request.py` |
| `NetworkMigrationListNetworkMigrationExecutionsRequestDict` | `amazon_application_migration_service/models/network_migration_list_network_migration_executions_request.py` |
| `ListNetworkMigrationExecutionsResponse` | `amazon_application_migration_service/models/list_network_migration_executions_response.py` |
| `ListNetworkMigrationExecutionsErrorBody` | `amazon_application_migration_service/errors/list_network_migration_executions_error.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.network_migration.list_network_migration_mapper_segment_constructs

- **Route**: `POST /network-migration/ListNetworkMigrationMapperSegmentConstructs`
- **Auth**: `sigv4`
- **Signature**: `def list_network_migration_mapper_segment_constructs(*, body: NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequest | NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListNetworkMigrationMapperSegmentConstructsResponse`
- **Returns (raw)**: `ApiResult[ListNetworkMigrationMapperSegmentConstructsResponse, ListNetworkMigrationMapperSegmentConstructsErrorBody]`
- **Error**: `ListNetworkMigrationMapperSegmentConstructsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequest` | `amazon_application_migration_service/models/network_migration_list_network_migration_mapper_segment_constructs_request.py` |
| `NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequestDict` | `amazon_application_migration_service/models/network_migration_list_network_migration_mapper_segment_constructs_request.py` |
| `ListNetworkMigrationMapperSegmentConstructsResponse` | `amazon_application_migration_service/models/list_network_migration_mapper_segment_constructs_response.py` |
| `ListNetworkMigrationMapperSegmentConstructsErrorBody` | `amazon_application_migration_service/errors/list_network_migration_mapper_segment_constructs_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.list_network_migration_mapper_segments

- **Route**: `POST /network-migration/ListNetworkMigrationMapperSegments`
- **Auth**: `sigv4`
- **Signature**: `def list_network_migration_mapper_segments(*, body: NetworkMigrationListNetworkMigrationMapperSegmentsRequest | NetworkMigrationListNetworkMigrationMapperSegmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListNetworkMigrationMapperSegmentsResponse`
- **Returns (raw)**: `ApiResult[ListNetworkMigrationMapperSegmentsResponse, ListNetworkMigrationMapperSegmentsErrorBody]`
- **Error**: `ListNetworkMigrationMapperSegmentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationListNetworkMigrationMapperSegmentsRequest` | `amazon_application_migration_service/models/network_migration_list_network_migration_mapper_segments_request.py` |
| `NetworkMigrationListNetworkMigrationMapperSegmentsRequestDict` | `amazon_application_migration_service/models/network_migration_list_network_migration_mapper_segments_request.py` |
| `ListNetworkMigrationMapperSegmentsResponse` | `amazon_application_migration_service/models/list_network_migration_mapper_segments_response.py` |
| `ListNetworkMigrationMapperSegmentsErrorBody` | `amazon_application_migration_service/errors/list_network_migration_mapper_segments_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.list_network_migration_mapping_updates

- **Route**: `POST /network-migration/ListNetworkMigrationMappingUpdates`
- **Auth**: `sigv4`
- **Signature**: `def list_network_migration_mapping_updates(*, body: NetworkMigrationListNetworkMigrationMappingUpdatesRequest | NetworkMigrationListNetworkMigrationMappingUpdatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListNetworkMigrationMappingUpdatesResponse`
- **Returns (raw)**: `ApiResult[ListNetworkMigrationMappingUpdatesResponse, ListNetworkMigrationMappingUpdatesErrorBody]`
- **Error**: `ListNetworkMigrationMappingUpdatesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationListNetworkMigrationMappingUpdatesRequest` | `amazon_application_migration_service/models/network_migration_list_network_migration_mapping_updates_request.py` |
| `NetworkMigrationListNetworkMigrationMappingUpdatesRequestDict` | `amazon_application_migration_service/models/network_migration_list_network_migration_mapping_updates_request.py` |
| `ListNetworkMigrationMappingUpdatesResponse` | `amazon_application_migration_service/models/list_network_migration_mapping_updates_response.py` |
| `ListNetworkMigrationMappingUpdatesErrorBody` | `amazon_application_migration_service/errors/list_network_migration_mapping_updates_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.list_network_migration_mappings

- **Route**: `POST /network-migration/ListNetworkMigrationMappings`
- **Auth**: `sigv4`
- **Signature**: `def list_network_migration_mappings(*, body: NetworkMigrationListNetworkMigrationMappingsRequest | NetworkMigrationListNetworkMigrationMappingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListNetworkMigrationMappingsResponse`
- **Returns (raw)**: `ApiResult[ListNetworkMigrationMappingsResponse, ListNetworkMigrationMappingsErrorBody]`
- **Error**: `ListNetworkMigrationMappingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationListNetworkMigrationMappingsRequest` | `amazon_application_migration_service/models/network_migration_list_network_migration_mappings_request.py` |
| `NetworkMigrationListNetworkMigrationMappingsRequestDict` | `amazon_application_migration_service/models/network_migration_list_network_migration_mappings_request.py` |
| `ListNetworkMigrationMappingsResponse` | `amazon_application_migration_service/models/list_network_migration_mappings_response.py` |
| `ListNetworkMigrationMappingsErrorBody` | `amazon_application_migration_service/errors/list_network_migration_mappings_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.start_import_file_enrichment

- **Route**: `POST /network-migration/StartImportFileEnrichment`
- **Auth**: `sigv4`
- **Signature**: `def start_import_file_enrichment(*, body: NetworkMigrationStartImportFileEnrichmentRequest | NetworkMigrationStartImportFileEnrichmentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartImportFileEnrichmentResponse`
- **Returns (raw)**: `ApiResult[StartImportFileEnrichmentResponse, StartImportFileEnrichmentErrorBody]`
- **Error**: `StartImportFileEnrichmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationStartImportFileEnrichmentRequest` | `amazon_application_migration_service/models/network_migration_start_import_file_enrichment_request.py` |
| `NetworkMigrationStartImportFileEnrichmentRequestDict` | `amazon_application_migration_service/models/network_migration_start_import_file_enrichment_request.py` |
| `StartImportFileEnrichmentResponse` | `amazon_application_migration_service/models/start_import_file_enrichment_response.py` |
| `StartImportFileEnrichmentErrorBody` | `amazon_application_migration_service/errors/start_import_file_enrichment_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.start_network_migration_analysis

- **Route**: `POST /network-migration/StartNetworkMigrationAnalysis`
- **Auth**: `sigv4`
- **Signature**: `def start_network_migration_analysis(*, body: NetworkMigrationStartNetworkMigrationAnalysisRequest | NetworkMigrationStartNetworkMigrationAnalysisRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartNetworkMigrationAnalysisResponse`
- **Returns (raw)**: `ApiResult[StartNetworkMigrationAnalysisResponse, StartNetworkMigrationAnalysisErrorBody]`
- **Error**: `StartNetworkMigrationAnalysisErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationStartNetworkMigrationAnalysisRequest` | `amazon_application_migration_service/models/network_migration_start_network_migration_analysis_request.py` |
| `NetworkMigrationStartNetworkMigrationAnalysisRequestDict` | `amazon_application_migration_service/models/network_migration_start_network_migration_analysis_request.py` |
| `StartNetworkMigrationAnalysisResponse` | `amazon_application_migration_service/models/start_network_migration_analysis_response.py` |
| `StartNetworkMigrationAnalysisErrorBody` | `amazon_application_migration_service/errors/start_network_migration_analysis_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.start_network_migration_code_generation

- **Route**: `POST /network-migration/StartNetworkMigrationCodeGeneration`
- **Auth**: `sigv4`
- **Signature**: `def start_network_migration_code_generation(*, body: NetworkMigrationStartNetworkMigrationCodeGenerationRequest | NetworkMigrationStartNetworkMigrationCodeGenerationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartNetworkMigrationCodeGenerationResponse`
- **Returns (raw)**: `ApiResult[StartNetworkMigrationCodeGenerationResponse, StartNetworkMigrationCodeGenerationErrorBody]`
- **Error**: `StartNetworkMigrationCodeGenerationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationStartNetworkMigrationCodeGenerationRequest` | `amazon_application_migration_service/models/network_migration_start_network_migration_code_generation_request.py` |
| `NetworkMigrationStartNetworkMigrationCodeGenerationRequestDict` | `amazon_application_migration_service/models/network_migration_start_network_migration_code_generation_request.py` |
| `StartNetworkMigrationCodeGenerationResponse` | `amazon_application_migration_service/models/start_network_migration_code_generation_response.py` |
| `StartNetworkMigrationCodeGenerationErrorBody` | `amazon_application_migration_service/errors/start_network_migration_code_generation_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.start_network_migration_deployment

- **Route**: `POST /network-migration/StartNetworkMigrationDeployment`
- **Auth**: `sigv4`
- **Signature**: `def start_network_migration_deployment(*, body: NetworkMigrationStartNetworkMigrationDeploymentRequest | NetworkMigrationStartNetworkMigrationDeploymentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartNetworkMigrationDeployerJobResponse`
- **Returns (raw)**: `ApiResult[StartNetworkMigrationDeployerJobResponse, StartNetworkMigrationDeploymentErrorBody]`
- **Error**: `StartNetworkMigrationDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationStartNetworkMigrationDeploymentRequest` | `amazon_application_migration_service/models/network_migration_start_network_migration_deployment_request.py` |
| `NetworkMigrationStartNetworkMigrationDeploymentRequestDict` | `amazon_application_migration_service/models/network_migration_start_network_migration_deployment_request.py` |
| `StartNetworkMigrationDeployerJobResponse` | `amazon_application_migration_service/models/start_network_migration_deployer_job_response.py` |
| `StartNetworkMigrationDeploymentErrorBody` | `amazon_application_migration_service/errors/start_network_migration_deployment_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.start_network_migration_mapping

- **Route**: `POST /network-migration/StartNetworkMigrationMapping`
- **Auth**: `sigv4`
- **Signature**: `def start_network_migration_mapping(*, body: NetworkMigrationStartNetworkMigrationMappingRequest | NetworkMigrationStartNetworkMigrationMappingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartNetworkMigrationMappingResponse`
- **Returns (raw)**: `ApiResult[StartNetworkMigrationMappingResponse, StartNetworkMigrationMappingErrorBody]`
- **Error**: `StartNetworkMigrationMappingErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationStartNetworkMigrationMappingRequest` | `amazon_application_migration_service/models/network_migration_start_network_migration_mapping_request.py` |
| `NetworkMigrationStartNetworkMigrationMappingRequestDict` | `amazon_application_migration_service/models/network_migration_start_network_migration_mapping_request.py` |
| `StartNetworkMigrationMappingResponse` | `amazon_application_migration_service/models/start_network_migration_mapping_response.py` |
| `StartNetworkMigrationMappingErrorBody` | `amazon_application_migration_service/errors/start_network_migration_mapping_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.start_network_migration_mapping_update

- **Route**: `POST /network-migration/StartNetworkMigrationMappingUpdate`
- **Auth**: `sigv4`
- **Signature**: `def start_network_migration_mapping_update(*, body: NetworkMigrationStartNetworkMigrationMappingUpdateRequest | NetworkMigrationStartNetworkMigrationMappingUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartNetworkMigrationMappingUpdateResponse`
- **Returns (raw)**: `ApiResult[StartNetworkMigrationMappingUpdateResponse, StartNetworkMigrationMappingUpdateErrorBody]`
- **Error**: `StartNetworkMigrationMappingUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationStartNetworkMigrationMappingUpdateRequest` | `amazon_application_migration_service/models/network_migration_start_network_migration_mapping_update_request.py` |
| `NetworkMigrationStartNetworkMigrationMappingUpdateRequestDict` | `amazon_application_migration_service/models/network_migration_start_network_migration_mapping_update_request.py` |
| `StartNetworkMigrationMappingUpdateResponse` | `amazon_application_migration_service/models/start_network_migration_mapping_update_response.py` |
| `StartNetworkMigrationMappingUpdateErrorBody` | `amazon_application_migration_service/errors/start_network_migration_mapping_update_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_application_migration_service/models/throttling_exception.py` |

### client.network_migration.update_network_migration_definition

- **Route**: `POST /network-migration/UpdateNetworkMigrationDefinition`
- **Auth**: `sigv4`
- **Signature**: `def update_network_migration_definition(*, body: NetworkMigrationUpdateNetworkMigrationDefinitionRequest | NetworkMigrationUpdateNetworkMigrationDefinitionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `NetworkMigrationDefinition`
- **Returns (raw)**: `ApiResult[NetworkMigrationDefinition, UpdateNetworkMigrationDefinitionErrorBody]`
- **Error**: `UpdateNetworkMigrationDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationUpdateNetworkMigrationDefinitionRequest` | `amazon_application_migration_service/models/network_migration_update_network_migration_definition_request.py` |
| `NetworkMigrationUpdateNetworkMigrationDefinitionRequestDict` | `amazon_application_migration_service/models/network_migration_update_network_migration_definition_request.py` |
| `NetworkMigrationDefinition` | `amazon_application_migration_service/models/network_migration_definition.py` |
| `UpdateNetworkMigrationDefinitionErrorBody` | `amazon_application_migration_service/errors/update_network_migration_definition_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.network_migration.update_network_migration_mapper_segment

- **Route**: `POST /network-migration/UpdateNetworkMigrationMapperSegment`
- **Auth**: `sigv4`
- **Signature**: `def update_network_migration_mapper_segment(*, body: NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest | NetworkMigrationUpdateNetworkMigrationMapperSegmentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `NetworkMigrationMapperSegment`
- **Returns (raw)**: `ApiResult[NetworkMigrationMapperSegment, UpdateNetworkMigrationMapperSegmentErrorBody]`
- **Error**: `UpdateNetworkMigrationMapperSegmentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest` | `amazon_application_migration_service/models/network_migration_update_network_migration_mapper_segment_request.py` |
| `NetworkMigrationUpdateNetworkMigrationMapperSegmentRequestDict` | `amazon_application_migration_service/models/network_migration_update_network_migration_mapper_segment_request.py` |
| `NetworkMigrationMapperSegment` | `amazon_application_migration_service/models/network_migration_mapper_segment.py` |
| `UpdateNetworkMigrationMapperSegmentErrorBody` | `amazon_application_migration_service/errors/update_network_migration_mapper_segment_error.py` |
| `ValidationException` | `amazon_application_migration_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_application_migration_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

