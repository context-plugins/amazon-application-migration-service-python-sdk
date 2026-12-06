<!-- Generated file — do not edit; regenerated with the SDK. -->

# Jobs — operations

Accessor: `client.jobs` · Source: `amazon_application_migration_service/apis/jobs.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.jobs.describe_job_log_items

- **Route**: `POST /DescribeJobLogItems`
- **Auth**: `sigv4`
- **Signature**: `def describe_job_log_items(*, body: DescribeJobLogItemsRequest | DescribeJobLogItemsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeJobLogItemsResponse`
- **Returns (raw)**: `ApiResult[DescribeJobLogItemsResponse, DescribeJobLogItemsErrorBody]`
- **Error**: `DescribeJobLogItemsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeJobLogItemsRequest` | `amazon_application_migration_service/models/describe_job_log_items_request.py` |
| `DescribeJobLogItemsRequestDict` | `amazon_application_migration_service/models/describe_job_log_items_request.py` |
| `DescribeJobLogItemsResponse` | `amazon_application_migration_service/models/describe_job_log_items_response.py` |
| `DescribeJobLogItemsErrorBody` | `amazon_application_migration_service/errors/describe_job_log_items_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |

### client.jobs.describe_jobs

- **Route**: `POST /DescribeJobs`
- **Auth**: `sigv4`
- **Signature**: `def describe_jobs(*, body: DescribeJobsRequest | DescribeJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeJobsResponse`
- **Returns (raw)**: `ApiResult[DescribeJobsResponse, DescribeJobsErrorBody]`
- **Error**: `DescribeJobsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeJobsRequest` | `amazon_application_migration_service/models/describe_jobs_request.py` |
| `DescribeJobsRequestDict` | `amazon_application_migration_service/models/describe_jobs_request.py` |
| `DescribeJobsResponse` | `amazon_application_migration_service/models/describe_jobs_response.py` |
| `DescribeJobsErrorBody` | `amazon_application_migration_service/errors/describe_jobs_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |

### client.jobs.finalize_cutover

- **Route**: `POST /FinalizeCutover`
- **Auth**: `sigv4`
- **Signature**: `def finalize_cutover(*, body: FinalizeCutoverRequest | FinalizeCutoverRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SourceServer`
- **Returns (raw)**: `ApiResult[SourceServer, FinalizeCutoverErrorBody]`
- **Error**: `FinalizeCutoverErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinalizeCutoverRequest` | `amazon_application_migration_service/models/finalize_cutover_request.py` |
| `FinalizeCutoverRequestDict` | `amazon_application_migration_service/models/finalize_cutover_request.py` |
| `SourceServer` | `amazon_application_migration_service/models/source_server.py` |
| `FinalizeCutoverErrorBody` | `amazon_application_migration_service/errors/finalize_cutover_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.jobs.start_cutover

- **Route**: `POST /StartCutover`
- **Auth**: `sigv4`
- **Signature**: `def start_cutover(*, body: StartCutoverRequest | StartCutoverRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartCutoverResponse`
- **Returns (raw)**: `ApiResult[StartCutoverResponse, StartCutoverErrorBody]`
- **Error**: `StartCutoverErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartCutoverRequest` | `amazon_application_migration_service/models/start_cutover_request.py` |
| `StartCutoverRequestDict` | `amazon_application_migration_service/models/start_cutover_request.py` |
| `StartCutoverResponse` | `amazon_application_migration_service/models/start_cutover_response.py` |
| `StartCutoverErrorBody` | `amazon_application_migration_service/errors/start_cutover_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.jobs.start_test

- **Route**: `POST /StartTest`
- **Auth**: `sigv4`
- **Signature**: `def start_test(*, body: StartTestRequest | StartTestRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartTestResponse`
- **Returns (raw)**: `ApiResult[StartTestResponse, StartTestErrorBody]`
- **Error**: `StartTestErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartTestRequest` | `amazon_application_migration_service/models/start_test_request.py` |
| `StartTestRequestDict` | `amazon_application_migration_service/models/start_test_request.py` |
| `StartTestResponse` | `amazon_application_migration_service/models/start_test_response.py` |
| `StartTestErrorBody` | `amazon_application_migration_service/errors/start_test_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.jobs.terminate_target_instances

- **Route**: `POST /TerminateTargetInstances`
- **Auth**: `sigv4`
- **Signature**: `def terminate_target_instances(*, body: TerminateTargetInstancesRequest | TerminateTargetInstancesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `TerminateTargetInstancesResponse`
- **Returns (raw)**: `ApiResult[TerminateTargetInstancesResponse, TerminateTargetInstancesErrorBody]`
- **Error**: `TerminateTargetInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TerminateTargetInstancesRequest` | `amazon_application_migration_service/models/terminate_target_instances_request.py` |
| `TerminateTargetInstancesRequestDict` | `amazon_application_migration_service/models/terminate_target_instances_request.py` |
| `TerminateTargetInstancesResponse` | `amazon_application_migration_service/models/terminate_target_instances_response.py` |
| `TerminateTargetInstancesErrorBody` | `amazon_application_migration_service/errors/terminate_target_instances_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

