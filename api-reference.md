# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonApplicationMigrationServiceClient](amazon_application_migration_service/client.py)

## Applications

> Source: [Applications](amazon_application_migration_service/apis/applications.py)

<details>
<summary><code>def archive_application(*, body: ArchiveApplicationRequest | ArchiveApplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Application</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Archive application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.archive_application()
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ArchiveApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.archive_application()
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ArchiveApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ArchiveApplicationRequest](amazon_application_migration_service/models/archive_application_request.py) \| [ArchiveApplicationRequestDict](amazon_application_migration_service/models/archive_application_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Application](amazon_application_migration_service/models/application.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ArchiveApplicationErrorBody](amazon_application_migration_service/errors/archive_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_source_servers(*, body: AssociateSourceServersRequest | AssociateSourceServersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associate source servers to application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.associate_source_servers()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateSourceServersErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.associate_source_servers()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateSourceServersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AssociateSourceServersRequest](amazon_application_migration_service/models/associate_source_servers_request.py) \| [AssociateSourceServersRequestDict](amazon_application_migration_service/models/associate_source_servers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[AssociateSourceServersErrorBody](amazon_application_migration_service/errors/associate_source_servers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_application(*, body: CreateApplicationRequest | CreateApplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Application</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.create_application()
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.create_application()
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateApplicationRequest](amazon_application_migration_service/models/create_application_request.py) \| [CreateApplicationRequestDict](amazon_application_migration_service/models/create_application_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Application](amazon_application_migration_service/models/application.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[CreateApplicationErrorBody](amazon_application_migration_service/errors/create_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_application(*, body: DeleteApplicationRequest | DeleteApplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.delete_application()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.delete_application()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteApplicationRequest](amazon_application_migration_service/models/delete_application_request.py) \| [DeleteApplicationRequestDict](amazon_application_migration_service/models/delete_application_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DeleteApplicationErrorBody](amazon_application_migration_service/errors/delete_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_source_servers(*, body: DisassociateSourceServersRequest | DisassociateSourceServersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociate source servers from application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.disassociate_source_servers()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateSourceServersErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.disassociate_source_servers()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateSourceServersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DisassociateSourceServersRequest](amazon_application_migration_service/models/disassociate_source_servers_request.py) \| [DisassociateSourceServersRequestDict](amazon_application_migration_service/models/disassociate_source_servers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DisassociateSourceServersErrorBody](amazon_application_migration_service/errors/disassociate_source_servers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_applications(*, body: ListApplicationsRequest | ListApplicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListApplicationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves all applications or multiple applications by ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.list_applications()
    # TODO: Handle 'response' of type ListApplicationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationsErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.list_applications()
    # TODO: Handle 'response' of type ListApplicationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListApplicationsRequest](amazon_application_migration_service/models/list_applications_request.py) \| [ListApplicationsRequestDict](amazon_application_migration_service/models/list_applications_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListApplicationsResponse](amazon_application_migration_service/models/list_applications_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListApplicationsErrorBody](amazon_application_migration_service/errors/list_applications_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unarchive_application(*, body: UnarchiveApplicationRequest | UnarchiveApplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Application</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unarchive application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.unarchive_application()
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnarchiveApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.unarchive_application()
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnarchiveApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UnarchiveApplicationRequest](amazon_application_migration_service/models/unarchive_application_request.py) \| [UnarchiveApplicationRequestDict](amazon_application_migration_service/models/unarchive_application_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Application](amazon_application_migration_service/models/application.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UnarchiveApplicationErrorBody](amazon_application_migration_service/errors/unarchive_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_application(*, body: UpdateApplicationRequest | UpdateApplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Application</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.update_application()
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.update_application()
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateApplicationRequest](amazon_application_migration_service/models/update_application_request.py) \| [UpdateApplicationRequestDict](amazon_application_migration_service/models/update_application_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Application](amazon_application_migration_service/models/application.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UpdateApplicationErrorBody](amazon_application_migration_service/errors/update_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Exports

> Source: [Exports](amazon_application_migration_service/apis/exports.py)

<details>
<summary><code>def list_export_errors(*, body: ListExportErrorsRequest | ListExportErrorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListExportErrorsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List export errors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.exports.list_export_errors()
    # TODO: Handle 'response' of type ListExportErrorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExportErrorsErrorBody
```

**Async**

```python
try:
    response = await async_client.exports.list_export_errors()
    # TODO: Handle 'response' of type ListExportErrorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExportErrorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListExportErrorsRequest](amazon_application_migration_service/models/list_export_errors_request.py) \| [ListExportErrorsRequestDict](amazon_application_migration_service/models/list_export_errors_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListExportErrorsResponse](amazon_application_migration_service/models/list_export_errors_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListExportErrorsErrorBody](amazon_application_migration_service/errors/list_export_errors_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Jobs

> Source: [Jobs](amazon_application_migration_service/apis/jobs.py)

<details>
<summary><code>def describe_job_log_items(*, body: DescribeJobLogItemsRequest | DescribeJobLogItemsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeJobLogItemsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves detailed job log items with paging.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.describe_job_log_items()
    # TODO: Handle 'response' of type DescribeJobLogItemsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobLogItemsErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.describe_job_log_items()
    # TODO: Handle 'response' of type DescribeJobLogItemsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobLogItemsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeJobLogItemsRequest](amazon_application_migration_service/models/describe_job_log_items_request.py) \| [DescribeJobLogItemsRequestDict](amazon_application_migration_service/models/describe_job_log_items_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeJobLogItemsResponse](amazon_application_migration_service/models/describe_job_log_items_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DescribeJobLogItemsErrorBody](amazon_application_migration_service/errors/describe_job_log_items_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_jobs(*, body: DescribeJobsRequest | DescribeJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeJobsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of Jobs. Use the jobIDs and fromDate and toDate filters to limit which jobs are returned. The response is sorted by creationDateTime - latest date first. Jobs are normally created by the StartTest, StartCutover, and TerminateTargetInstances APIs. Jobs are also created by DiagnosticLaunch and TerminateDiagnosticInstances, which are APIs available only to *Support* and only used in response to relevant support tickets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.describe_jobs()
    # TODO: Handle 'response' of type DescribeJobsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobsErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.describe_jobs()
    # TODO: Handle 'response' of type DescribeJobsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeJobsRequest](amazon_application_migration_service/models/describe_jobs_request.py) \| [DescribeJobsRequestDict](amazon_application_migration_service/models/describe_jobs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeJobsResponse](amazon_application_migration_service/models/describe_jobs_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DescribeJobsErrorBody](amazon_application_migration_service/errors/describe_jobs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def finalize_cutover(*, body: FinalizeCutoverRequest | FinalizeCutoverRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SourceServer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Finalizes the cutover immediately for specific Source Servers. All AWS resources created by Application Migration Service for enabling the replication of these source servers will be terminated / deleted within 90 minutes. Launched Test or Cutover instances will NOT be terminated. The AWS Replication Agent will receive a command to uninstall itself (within 10 minutes). The following properties of the SourceServer will be changed immediately: dataReplicationInfo.dataReplicationState will be changed to DISCONNECTED; The SourceServer.lifeCycle.state will be changed to CUTOVER; The totalStorageBytes property for each of dataReplicationInfo.replicatedDisks will be set to zero; dataReplicationInfo.lagDuration and dataReplicationInfo.etaDateTime will be nullified.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.finalize_cutover()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type FinalizeCutoverErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.finalize_cutover()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type FinalizeCutoverErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FinalizeCutoverRequest](amazon_application_migration_service/models/finalize_cutover_request.py) \| [FinalizeCutoverRequestDict](amazon_application_migration_service/models/finalize_cutover_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SourceServer](amazon_application_migration_service/models/source_server.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[FinalizeCutoverErrorBody](amazon_application_migration_service/errors/finalize_cutover_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_cutover(*, body: StartCutoverRequest | StartCutoverRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartCutoverResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Launches a Cutover Instance for specific Source Servers. This command starts a LAUNCH job whose initiatedBy property is StartCutover and changes the SourceServer.lifeCycle.state property to CUTTING_OVER.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.start_cutover()
    # TODO: Handle 'response' of type StartCutoverResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartCutoverErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.start_cutover()
    # TODO: Handle 'response' of type StartCutoverResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartCutoverErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartCutoverRequest](amazon_application_migration_service/models/start_cutover_request.py) \| [StartCutoverRequestDict](amazon_application_migration_service/models/start_cutover_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartCutoverResponse](amazon_application_migration_service/models/start_cutover_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[StartCutoverErrorBody](amazon_application_migration_service/errors/start_cutover_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_test(*, body: StartTestRequest | StartTestRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartTestResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Launches a Test Instance for specific Source Servers. This command starts a LAUNCH job whose initiatedBy property is StartTest and changes the SourceServer.lifeCycle.state property to TESTING.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.start_test()
    # TODO: Handle 'response' of type StartTestResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartTestErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.start_test()
    # TODO: Handle 'response' of type StartTestResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartTestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartTestRequest](amazon_application_migration_service/models/start_test_request.py) \| [StartTestRequestDict](amazon_application_migration_service/models/start_test_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartTestResponse](amazon_application_migration_service/models/start_test_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[StartTestErrorBody](amazon_application_migration_service/errors/start_test_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def terminate_target_instances(*, body: TerminateTargetInstancesRequest | TerminateTargetInstancesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TerminateTargetInstancesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a job that terminates specific launched EC2 Test and Cutover instances. This command will not work for any Source Server with a lifecycle.state of TESTING, CUTTING_OVER, or CUTOVER.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobs.terminate_target_instances()
    # TODO: Handle 'response' of type TerminateTargetInstancesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TerminateTargetInstancesErrorBody
```

**Async**

```python
try:
    response = await async_client.jobs.terminate_target_instances()
    # TODO: Handle 'response' of type TerminateTargetInstancesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TerminateTargetInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TerminateTargetInstancesRequest](amazon_application_migration_service/models/terminate_target_instances_request.py) \| [TerminateTargetInstancesRequestDict](amazon_application_migration_service/models/terminate_target_instances_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TerminateTargetInstancesResponse](amazon_application_migration_service/models/terminate_target_instances_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[TerminateTargetInstancesErrorBody](amazon_application_migration_service/errors/terminate_target_instances_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Launch

> Source: [Launch](amazon_application_migration_service/apis/launch.py)

<details>
<summary><code>def create_launch_configuration_template(*, body: CreateLaunchConfigurationTemplateRequest | CreateLaunchConfigurationTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> LaunchConfigurationTemplate</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Launch Configuration Template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.launch.create_launch_configuration_template()
    # TODO: Handle 'response' of type LaunchConfigurationTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLaunchConfigurationTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.launch.create_launch_configuration_template()
    # TODO: Handle 'response' of type LaunchConfigurationTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLaunchConfigurationTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateLaunchConfigurationTemplateRequest](amazon_application_migration_service/models/create_launch_configuration_template_request.py) \| [CreateLaunchConfigurationTemplateRequestDict](amazon_application_migration_service/models/create_launch_configuration_template_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[LaunchConfigurationTemplate](amazon_application_migration_service/models/launch_configuration_template.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[CreateLaunchConfigurationTemplateErrorBody](amazon_application_migration_service/errors/create_launch_configuration_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_launch_configuration_template(*, body: DeleteLaunchConfigurationTemplateRequest | DeleteLaunchConfigurationTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a single Launch Configuration Template by ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.launch.delete_launch_configuration_template()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLaunchConfigurationTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.launch.delete_launch_configuration_template()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLaunchConfigurationTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteLaunchConfigurationTemplateRequest](amazon_application_migration_service/models/delete_launch_configuration_template_request.py) \| [DeleteLaunchConfigurationTemplateRequestDict](amazon_application_migration_service/models/delete_launch_configuration_template_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DeleteLaunchConfigurationTemplateErrorBody](amazon_application_migration_service/errors/delete_launch_configuration_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_launch_configuration_templates(*, body: DescribeLaunchConfigurationTemplatesRequest | DescribeLaunchConfigurationTemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeLaunchConfigurationTemplatesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all Launch Configuration Templates, filtered by Launch Configuration Template IDs

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.launch.describe_launch_configuration_templates()
    # TODO: Handle 'response' of type DescribeLaunchConfigurationTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLaunchConfigurationTemplatesErrorBody
```

**Async**

```python
try:
    response = await async_client.launch.describe_launch_configuration_templates()
    # TODO: Handle 'response' of type DescribeLaunchConfigurationTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeLaunchConfigurationTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeLaunchConfigurationTemplatesRequest](amazon_application_migration_service/models/describe_launch_configuration_templates_request.py) \| [DescribeLaunchConfigurationTemplatesRequestDict](amazon_application_migration_service/models/describe_launch_configuration_templates_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeLaunchConfigurationTemplatesResponse](amazon_application_migration_service/models/describe_launch_configuration_templates_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DescribeLaunchConfigurationTemplatesErrorBody](amazon_application_migration_service/errors/describe_launch_configuration_templates_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_launch_configuration(*, body: GetLaunchConfigurationRequest | GetLaunchConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> LaunchConfiguration</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all LaunchConfigurations available, filtered by Source Server IDs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.launch.get_launch_configuration()
    # TODO: Handle 'response' of type LaunchConfiguration
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLaunchConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.launch.get_launch_configuration()
    # TODO: Handle 'response' of type LaunchConfiguration
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLaunchConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetLaunchConfigurationRequest](amazon_application_migration_service/models/get_launch_configuration_request.py) \| [GetLaunchConfigurationRequestDict](amazon_application_migration_service/models/get_launch_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[LaunchConfiguration](amazon_application_migration_service/models/launch_configuration.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[GetLaunchConfigurationErrorBody](amazon_application_migration_service/errors/get_launch_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_launch_configuration(*, body: UpdateLaunchConfigurationRequest | UpdateLaunchConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> LaunchConfiguration</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates multiple LaunchConfigurations by Source Server ID. bootMode valid values are LEGACY_BIOS | UEFI | USE_SOURCE

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.launch.update_launch_configuration()
    # TODO: Handle 'response' of type LaunchConfiguration
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLaunchConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.launch.update_launch_configuration()
    # TODO: Handle 'response' of type LaunchConfiguration
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLaunchConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateLaunchConfigurationRequest](amazon_application_migration_service/models/update_launch_configuration_request.py) \| [UpdateLaunchConfigurationRequestDict](amazon_application_migration_service/models/update_launch_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[LaunchConfiguration](amazon_application_migration_service/models/launch_configuration.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UpdateLaunchConfigurationErrorBody](amazon_application_migration_service/errors/update_launch_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_launch_configuration_template(*, body: UpdateLaunchConfigurationTemplateRequest | UpdateLaunchConfigurationTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> LaunchConfigurationTemplate</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing Launch Configuration Template by ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.launch.update_launch_configuration_template()
    # TODO: Handle 'response' of type LaunchConfigurationTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLaunchConfigurationTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.launch.update_launch_configuration_template()
    # TODO: Handle 'response' of type LaunchConfigurationTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLaunchConfigurationTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateLaunchConfigurationTemplateRequest](amazon_application_migration_service/models/update_launch_configuration_template_request.py) \| [UpdateLaunchConfigurationTemplateRequestDict](amazon_application_migration_service/models/update_launch_configuration_template_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[LaunchConfigurationTemplate](amazon_application_migration_service/models/launch_configuration_template.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UpdateLaunchConfigurationTemplateErrorBody](amazon_application_migration_service/errors/update_launch_configuration_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LifecycleHooks

> Source: [LifecycleHooks](amazon_application_migration_service/apis/lifecycle_hooks.py)

<details>
<summary><code>def list_source_server_actions(*, body: ListSourceServerActionsRequest | ListSourceServerActionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSourceServerActionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List source server post migration custom actions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lifecycle_hooks.list_source_server_actions()
    # TODO: Handle 'response' of type ListSourceServerActionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSourceServerActionsErrorBody
```

**Async**

```python
try:
    response = await async_client.lifecycle_hooks.list_source_server_actions()
    # TODO: Handle 'response' of type ListSourceServerActionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSourceServerActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListSourceServerActionsRequest](amazon_application_migration_service/models/list_source_server_actions_request.py) \| [ListSourceServerActionsRequestDict](amazon_application_migration_service/models/list_source_server_actions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListSourceServerActionsResponse](amazon_application_migration_service/models/list_source_server_actions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListSourceServerActionsErrorBody](amazon_application_migration_service/errors/list_source_server_actions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_template_actions(*, body: ListTemplateActionsRequest | ListTemplateActionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListTemplateActionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List template post migration custom actions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lifecycle_hooks.list_template_actions()
    # TODO: Handle 'response' of type ListTemplateActionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTemplateActionsErrorBody
```

**Async**

```python
try:
    response = await async_client.lifecycle_hooks.list_template_actions()
    # TODO: Handle 'response' of type ListTemplateActionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTemplateActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListTemplateActionsRequest](amazon_application_migration_service/models/list_template_actions_request.py) \| [ListTemplateActionsRequestDict](amazon_application_migration_service/models/list_template_actions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTemplateActionsResponse](amazon_application_migration_service/models/list_template_actions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListTemplateActionsErrorBody](amazon_application_migration_service/errors/list_template_actions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## NetworkMigration

> Source: [NetworkMigration](amazon_application_migration_service/apis/network_migration.py)

<details>
<summary><code>def create_network_migration_definition(*, body: NetworkMigrationCreateNetworkMigrationDefinitionRequest | NetworkMigrationCreateNetworkMigrationDefinitionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> NetworkMigrationDefinition</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new network migration definition that specifies the source and target network configuration for a migration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.create_network_migration_definition(
        body=NetworkMigrationCreateNetworkMigrationDefinitionRequest(
            name="network1",
            description="network 1 description",
            source_configurations=[
                SourceConfiguration(
                    source_environment="NSX",
                    source_s3_configuration=SourceS3Configuration(
                        s3_bucket="source_bucket", s3_bucket_owner="012345678901", s3_key="source_key"
                    ),
                ),
            ],
            target_s3_configuration=TargetS3Configuration(s3_bucket="target_bucket", s3_bucket_owner="012345678901"),
            target_network=TargetNetwork(topology="ISOLATED_VPC", inbound_cidr="192.168.1.0/24"),
            target_deployment="SINGLE_ACCOUNT",
        ),
    )
    # TODO: Handle 'response' of type NetworkMigrationDefinition
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateNetworkMigrationDefinitionErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.create_network_migration_definition(
        body=NetworkMigrationCreateNetworkMigrationDefinitionRequest(
            name="network1",
            description="network 1 description",
            source_configurations=[
                SourceConfiguration(
                    source_environment="NSX",
                    source_s3_configuration=SourceS3Configuration(
                        s3_bucket="source_bucket", s3_bucket_owner="012345678901", s3_key="source_key"
                    ),
                ),
            ],
            target_s3_configuration=TargetS3Configuration(s3_bucket="target_bucket", s3_bucket_owner="012345678901"),
            target_network=TargetNetwork(topology="ISOLATED_VPC", inbound_cidr="192.168.1.0/24"),
            target_deployment="SINGLE_ACCOUNT",
        ),
    )
    # TODO: Handle 'response' of type NetworkMigrationDefinition
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateNetworkMigrationDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationCreateNetworkMigrationDefinitionRequest](amazon_application_migration_service/models/network_migration_create_network_migration_definition_request.py) \| [NetworkMigrationCreateNetworkMigrationDefinitionRequestDict](amazon_application_migration_service/models/network_migration_create_network_migration_definition_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[NetworkMigrationDefinition](amazon_application_migration_service/models/network_migration_definition.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[CreateNetworkMigrationDefinitionErrorBody](amazon_application_migration_service/errors/create_network_migration_definition_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_network_migration_definition(*, body: NetworkMigrationDeleteNetworkMigrationDefinitionRequest | NetworkMigrationDeleteNetworkMigrationDefinitionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a network migration definition. This operation removes the migration definition and all associated metadata.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.delete_network_migration_definition(
        body=NetworkMigrationDeleteNetworkMigrationDefinitionRequest(
            network_migration_definition_id="nmd-01234567891234567"
        ),
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteNetworkMigrationDefinitionErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.delete_network_migration_definition(
        body=NetworkMigrationDeleteNetworkMigrationDefinitionRequest(
            network_migration_definition_id="nmd-01234567891234567"
        ),
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteNetworkMigrationDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationDeleteNetworkMigrationDefinitionRequest](amazon_application_migration_service/models/network_migration_delete_network_migration_definition_request.py) \| [NetworkMigrationDeleteNetworkMigrationDefinitionRequestDict](amazon_application_migration_service/models/network_migration_delete_network_migration_definition_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DeleteNetworkMigrationDefinitionErrorBody](amazon_application_migration_service/errors/delete_network_migration_definition_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_network_migration_definition(*, body: NetworkMigrationGetNetworkMigrationDefinitionRequest | NetworkMigrationGetNetworkMigrationDefinitionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> NetworkMigrationDefinition</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the details of a network migration definition including source and target configurations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.get_network_migration_definition(
        body=NetworkMigrationGetNetworkMigrationDefinitionRequest(
            network_migration_definition_id="nmd-01234567891234567"
        ),
    )
    # TODO: Handle 'response' of type NetworkMigrationDefinition
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkMigrationDefinitionErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.get_network_migration_definition(
        body=NetworkMigrationGetNetworkMigrationDefinitionRequest(
            network_migration_definition_id="nmd-01234567891234567"
        ),
    )
    # TODO: Handle 'response' of type NetworkMigrationDefinition
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkMigrationDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationGetNetworkMigrationDefinitionRequest](amazon_application_migration_service/models/network_migration_get_network_migration_definition_request.py) \| [NetworkMigrationGetNetworkMigrationDefinitionRequestDict](amazon_application_migration_service/models/network_migration_get_network_migration_definition_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[NetworkMigrationDefinition](amazon_application_migration_service/models/network_migration_definition.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[GetNetworkMigrationDefinitionErrorBody](amazon_application_migration_service/errors/get_network_migration_definition_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_network_migration_mapper_segment_construct(*, body: NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest | NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetNetworkMigrationMapperSegmentConstructResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves detailed information about a specific construct within a mapper segment, including its properties and configuration data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.get_network_migration_mapper_segment_construct(
        body=NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest(
            network_migration_definition_id="nmd-01234567891234567",
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            segment_id="12345678-abcd-abcd-efab-0123456789ab",
            construct_id="abc45678-abcd-abcd-efab-012345678abc",
        ),
    )
    # TODO: Handle 'response' of type GetNetworkMigrationMapperSegmentConstructResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkMigrationMapperSegmentConstructErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.get_network_migration_mapper_segment_construct(
        body=NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest(
            network_migration_definition_id="nmd-01234567891234567",
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            segment_id="12345678-abcd-abcd-efab-0123456789ab",
            construct_id="abc45678-abcd-abcd-efab-012345678abc",
        ),
    )
    # TODO: Handle 'response' of type GetNetworkMigrationMapperSegmentConstructResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetNetworkMigrationMapperSegmentConstructErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest](amazon_application_migration_service/models/network_migration_get_network_migration_mapper_segment_construct_request.py) \| [NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequestDict](amazon_application_migration_service/models/network_migration_get_network_migration_mapper_segment_construct_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetNetworkMigrationMapperSegmentConstructResponse](amazon_application_migration_service/models/get_network_migration_mapper_segment_construct_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[GetNetworkMigrationMapperSegmentConstructErrorBody](amazon_application_migration_service/errors/get_network_migration_mapper_segment_construct_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_import_file_enrichments(*, body: NetworkMigrationListImportFileEnrichmentsRequest | NetworkMigrationListImportFileEnrichmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListImportFileEnrichmentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists import file enrichment jobs with optional filtering by job IDs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.list_import_file_enrichments(
        body=NetworkMigrationListImportFileEnrichmentsRequest(
            filters=ListImportFileEnrichmentsFilters(job_ids=["01234567-abcd-abcd-efab-0123456789ab"]), max_results=10
        ),
    )
    # TODO: Handle 'response' of type ListImportFileEnrichmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImportFileEnrichmentsErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.list_import_file_enrichments(
        body=NetworkMigrationListImportFileEnrichmentsRequest(
            filters=ListImportFileEnrichmentsFilters(job_ids=["01234567-abcd-abcd-efab-0123456789ab"]), max_results=10
        ),
    )
    # TODO: Handle 'response' of type ListImportFileEnrichmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImportFileEnrichmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationListImportFileEnrichmentsRequest](amazon_application_migration_service/models/network_migration_list_import_file_enrichments_request.py) \| [NetworkMigrationListImportFileEnrichmentsRequestDict](amazon_application_migration_service/models/network_migration_list_import_file_enrichments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListImportFileEnrichmentsResponse](amazon_application_migration_service/models/list_import_file_enrichments_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListImportFileEnrichmentsErrorBody](amazon_application_migration_service/errors/list_import_file_enrichments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_network_migration_analyses(*, body: NetworkMigrationListNetworkMigrationAnalysesRequest | NetworkMigrationListNetworkMigrationAnalysesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListNetworkMigrationAnalysesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists network migration analysis jobs for a specified execution. Returns information about analysis job status and results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.list_network_migration_analyses(
        body=NetworkMigrationListNetworkMigrationAnalysesRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationAnalysesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationAnalysesErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.list_network_migration_analyses(
        body=NetworkMigrationListNetworkMigrationAnalysesRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationAnalysesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationAnalysesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationListNetworkMigrationAnalysesRequest](amazon_application_migration_service/models/network_migration_list_network_migration_analyses_request.py) \| [NetworkMigrationListNetworkMigrationAnalysesRequestDict](amazon_application_migration_service/models/network_migration_list_network_migration_analyses_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListNetworkMigrationAnalysesResponse](amazon_application_migration_service/models/list_network_migration_analyses_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListNetworkMigrationAnalysesErrorBody](amazon_application_migration_service/errors/list_network_migration_analyses_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_network_migration_analysis_results(*, body: NetworkMigrationListNetworkMigrationAnalysisResultsRequest | NetworkMigrationListNetworkMigrationAnalysisResultsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListNetworkMigrationAnalysisResultsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the results of network migration analyses, showing connectivity and compatibility findings for migrated resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.list_network_migration_analysis_results(
        body=NetworkMigrationListNetworkMigrationAnalysisResultsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationAnalysisResultsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationAnalysisResultsErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.list_network_migration_analysis_results(
        body=NetworkMigrationListNetworkMigrationAnalysisResultsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationAnalysisResultsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationAnalysisResultsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationListNetworkMigrationAnalysisResultsRequest](amazon_application_migration_service/models/network_migration_list_network_migration_analysis_results_request.py) \| [NetworkMigrationListNetworkMigrationAnalysisResultsRequestDict](amazon_application_migration_service/models/network_migration_list_network_migration_analysis_results_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListNetworkMigrationAnalysisResultsResponse](amazon_application_migration_service/models/list_network_migration_analysis_results_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListNetworkMigrationAnalysisResultsErrorBody](amazon_application_migration_service/errors/list_network_migration_analysis_results_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_network_migration_code_generation_segments(*, body: NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest | NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListNetworkMigrationCodeGenerationSegmentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists code generation segments, which represent individual infrastructure components generated as code templates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.list_network_migration_code_generation_segments(
        body=NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationCodeGenerationSegmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationCodeGenerationSegmentsErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.list_network_migration_code_generation_segments(
        body=NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationCodeGenerationSegmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationCodeGenerationSegmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest](amazon_application_migration_service/models/network_migration_list_network_migration_code_generation_segments_request.py) \| [NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequestDict](amazon_application_migration_service/models/network_migration_list_network_migration_code_generation_segments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListNetworkMigrationCodeGenerationSegmentsResponse](amazon_application_migration_service/models/list_network_migration_code_generation_segments_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListNetworkMigrationCodeGenerationSegmentsErrorBody](amazon_application_migration_service/errors/list_network_migration_code_generation_segments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_network_migration_code_generations(*, body: NetworkMigrationListNetworkMigrationCodeGenerationsRequest | NetworkMigrationListNetworkMigrationCodeGenerationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListNetworkMigrationCodeGenerationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists network migration code generation jobs, which convert network mappings into infrastructure-as-code templates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.list_network_migration_code_generations(
        body=NetworkMigrationListNetworkMigrationCodeGenerationsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationCodeGenerationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationCodeGenerationsErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.list_network_migration_code_generations(
        body=NetworkMigrationListNetworkMigrationCodeGenerationsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationCodeGenerationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationCodeGenerationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationListNetworkMigrationCodeGenerationsRequest](amazon_application_migration_service/models/network_migration_list_network_migration_code_generations_request.py) \| [NetworkMigrationListNetworkMigrationCodeGenerationsRequestDict](amazon_application_migration_service/models/network_migration_list_network_migration_code_generations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListNetworkMigrationCodeGenerationsResponse](amazon_application_migration_service/models/list_network_migration_code_generations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListNetworkMigrationCodeGenerationsErrorBody](amazon_application_migration_service/errors/list_network_migration_code_generations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_network_migration_definitions(*, body: NetworkMigrationListNetworkMigrationDefinitionsRequest | NetworkMigrationListNetworkMigrationDefinitionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListNetworkMigrationDefinitionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all network migration definitions in the account, with optional filtering.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.list_network_migration_definitions(
        body=NetworkMigrationListNetworkMigrationDefinitionsRequest(
            filters=ListNetworkMigrationDefinitionsRequestFilters(
                network_migration_definition_ids=["nmd-01234567891234567"]
            ),
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationDefinitionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationDefinitionsErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.list_network_migration_definitions(
        body=NetworkMigrationListNetworkMigrationDefinitionsRequest(
            filters=ListNetworkMigrationDefinitionsRequestFilters(
                network_migration_definition_ids=["nmd-01234567891234567"]
            ),
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationDefinitionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationListNetworkMigrationDefinitionsRequest](amazon_application_migration_service/models/network_migration_list_network_migration_definitions_request.py) \| [NetworkMigrationListNetworkMigrationDefinitionsRequestDict](amazon_application_migration_service/models/network_migration_list_network_migration_definitions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListNetworkMigrationDefinitionsResponse](amazon_application_migration_service/models/list_network_migration_definitions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListNetworkMigrationDefinitionsErrorBody](amazon_application_migration_service/errors/list_network_migration_definitions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_network_migration_deployed_stacks(*, body: NetworkMigrationListNetworkMigrationDeployedStacksRequest | NetworkMigrationListNetworkMigrationDeployedStacksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListNetworkMigrationDeployedStacksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists CloudFormation stacks that have been deployed as part of the network migration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.list_network_migration_deployed_stacks(
        body=NetworkMigrationListNetworkMigrationDeployedStacksRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationDeployedStacksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationDeployedStacksErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.list_network_migration_deployed_stacks(
        body=NetworkMigrationListNetworkMigrationDeployedStacksRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationDeployedStacksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationDeployedStacksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationListNetworkMigrationDeployedStacksRequest](amazon_application_migration_service/models/network_migration_list_network_migration_deployed_stacks_request.py) \| [NetworkMigrationListNetworkMigrationDeployedStacksRequestDict](amazon_application_migration_service/models/network_migration_list_network_migration_deployed_stacks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListNetworkMigrationDeployedStacksResponse](amazon_application_migration_service/models/list_network_migration_deployed_stacks_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListNetworkMigrationDeployedStacksErrorBody](amazon_application_migration_service/errors/list_network_migration_deployed_stacks_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_network_migration_deployments(*, body: NetworkMigrationListNetworkMigrationDeploymentsRequest | NetworkMigrationListNetworkMigrationDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListNetworkMigrationDeployerJobResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists network migration deployment jobs and their current status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.list_network_migration_deployments(
        body=NetworkMigrationListNetworkMigrationDeploymentsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationDeployerJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationDeploymentsErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.list_network_migration_deployments(
        body=NetworkMigrationListNetworkMigrationDeploymentsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationDeployerJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationListNetworkMigrationDeploymentsRequest](amazon_application_migration_service/models/network_migration_list_network_migration_deployments_request.py) \| [NetworkMigrationListNetworkMigrationDeploymentsRequestDict](amazon_application_migration_service/models/network_migration_list_network_migration_deployments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListNetworkMigrationDeployerJobResponse](amazon_application_migration_service/models/list_network_migration_deployer_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListNetworkMigrationDeploymentsErrorBody](amazon_application_migration_service/errors/list_network_migration_deployments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_network_migration_executions(*, body: NetworkMigrationListNetworkMigrationExecutionsRequest | NetworkMigrationListNetworkMigrationExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListNetworkMigrationExecutionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists network migration execution instances for a given definition, showing the status and progress of each execution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.list_network_migration_executions(
        body=NetworkMigrationListNetworkMigrationExecutionsRequest(
            network_migration_definition_id="nmd-01234567891234567"
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationExecutionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationExecutionsErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.list_network_migration_executions(
        body=NetworkMigrationListNetworkMigrationExecutionsRequest(
            network_migration_definition_id="nmd-01234567891234567"
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationExecutionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationListNetworkMigrationExecutionsRequest](amazon_application_migration_service/models/network_migration_list_network_migration_executions_request.py) \| [NetworkMigrationListNetworkMigrationExecutionsRequestDict](amazon_application_migration_service/models/network_migration_list_network_migration_executions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListNetworkMigrationExecutionsResponse](amazon_application_migration_service/models/list_network_migration_executions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListNetworkMigrationExecutionsErrorBody](amazon_application_migration_service/errors/list_network_migration_executions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_network_migration_mapper_segment_constructs(*, body: NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequest | NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListNetworkMigrationMapperSegmentConstructsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists constructs within a mapper segment, representing individual infrastructure components like VPCs, subnets, or security groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.list_network_migration_mapper_segment_constructs(
        body=NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
            segment_id="12345678-abcd-abcd-efab-0123456789ab",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationMapperSegmentConstructsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationMapperSegmentConstructsErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.list_network_migration_mapper_segment_constructs(
        body=NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
            segment_id="12345678-abcd-abcd-efab-0123456789ab",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationMapperSegmentConstructsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationMapperSegmentConstructsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequest](amazon_application_migration_service/models/network_migration_list_network_migration_mapper_segment_constructs_request.py) \| [NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequestDict](amazon_application_migration_service/models/network_migration_list_network_migration_mapper_segment_constructs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListNetworkMigrationMapperSegmentConstructsResponse](amazon_application_migration_service/models/list_network_migration_mapper_segment_constructs_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListNetworkMigrationMapperSegmentConstructsErrorBody](amazon_application_migration_service/errors/list_network_migration_mapper_segment_constructs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_network_migration_mapper_segments(*, body: NetworkMigrationListNetworkMigrationMapperSegmentsRequest | NetworkMigrationListNetworkMigrationMapperSegmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListNetworkMigrationMapperSegmentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists mapper segments, which represent logical groupings of network resources to be migrated together.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.list_network_migration_mapper_segments(
        body=NetworkMigrationListNetworkMigrationMapperSegmentsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationMapperSegmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationMapperSegmentsErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.list_network_migration_mapper_segments(
        body=NetworkMigrationListNetworkMigrationMapperSegmentsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationMapperSegmentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationMapperSegmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationListNetworkMigrationMapperSegmentsRequest](amazon_application_migration_service/models/network_migration_list_network_migration_mapper_segments_request.py) \| [NetworkMigrationListNetworkMigrationMapperSegmentsRequestDict](amazon_application_migration_service/models/network_migration_list_network_migration_mapper_segments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListNetworkMigrationMapperSegmentsResponse](amazon_application_migration_service/models/list_network_migration_mapper_segments_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListNetworkMigrationMapperSegmentsErrorBody](amazon_application_migration_service/errors/list_network_migration_mapper_segments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_network_migration_mapping_updates(*, body: NetworkMigrationListNetworkMigrationMappingUpdatesRequest | NetworkMigrationListNetworkMigrationMappingUpdatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListNetworkMigrationMappingUpdatesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists mapping update jobs, which apply customer modifications to the generated network mappings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.list_network_migration_mapping_updates(
        body=NetworkMigrationListNetworkMigrationMappingUpdatesRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationMappingUpdatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationMappingUpdatesErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.list_network_migration_mapping_updates(
        body=NetworkMigrationListNetworkMigrationMappingUpdatesRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationMappingUpdatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationMappingUpdatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationListNetworkMigrationMappingUpdatesRequest](amazon_application_migration_service/models/network_migration_list_network_migration_mapping_updates_request.py) \| [NetworkMigrationListNetworkMigrationMappingUpdatesRequestDict](amazon_application_migration_service/models/network_migration_list_network_migration_mapping_updates_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListNetworkMigrationMappingUpdatesResponse](amazon_application_migration_service/models/list_network_migration_mapping_updates_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListNetworkMigrationMappingUpdatesErrorBody](amazon_application_migration_service/errors/list_network_migration_mapping_updates_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_network_migration_mappings(*, body: NetworkMigrationListNetworkMigrationMappingsRequest | NetworkMigrationListNetworkMigrationMappingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListNetworkMigrationMappingsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists network migration mapping jobs, which analyze and create relationships between source and target network resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.list_network_migration_mappings(
        body=NetworkMigrationListNetworkMigrationMappingsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationMappingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationMappingsErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.list_network_migration_mappings(
        body=NetworkMigrationListNetworkMigrationMappingsRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type ListNetworkMigrationMappingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNetworkMigrationMappingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationListNetworkMigrationMappingsRequest](amazon_application_migration_service/models/network_migration_list_network_migration_mappings_request.py) \| [NetworkMigrationListNetworkMigrationMappingsRequestDict](amazon_application_migration_service/models/network_migration_list_network_migration_mappings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListNetworkMigrationMappingsResponse](amazon_application_migration_service/models/list_network_migration_mappings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListNetworkMigrationMappingsErrorBody](amazon_application_migration_service/errors/list_network_migration_mappings_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_import_file_enrichment(*, body: NetworkMigrationStartImportFileEnrichmentRequest | NetworkMigrationStartImportFileEnrichmentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartImportFileEnrichmentResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an import file enrichment job to process and enrich network migration import files with additional metadata and IP assignment strategies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.start_import_file_enrichment(
        body=NetworkMigrationStartImportFileEnrichmentRequest(
            s3_bucket_source=EnrichmentSourceS3Configuration(
                s3_bucket="my-source-bucket", s3_bucket_owner="123456789012", s3_key="imports/source-file.csv"
            ),
            s3_bucket_target=EnrichmentTargetS3Configuration(
                s3_bucket="my-target-bucket", s3_bucket_owner="123456789012", s3_key="enriched/output.csv"
            ),
            ip_assignment_strategy="STATIC",
        ),
    )
    # TODO: Handle 'response' of type StartImportFileEnrichmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartImportFileEnrichmentErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.start_import_file_enrichment(
        body=NetworkMigrationStartImportFileEnrichmentRequest(
            s3_bucket_source=EnrichmentSourceS3Configuration(
                s3_bucket="my-source-bucket", s3_bucket_owner="123456789012", s3_key="imports/source-file.csv"
            ),
            s3_bucket_target=EnrichmentTargetS3Configuration(
                s3_bucket="my-target-bucket", s3_bucket_owner="123456789012", s3_key="enriched/output.csv"
            ),
            ip_assignment_strategy="STATIC",
        ),
    )
    # TODO: Handle 'response' of type StartImportFileEnrichmentResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartImportFileEnrichmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationStartImportFileEnrichmentRequest](amazon_application_migration_service/models/network_migration_start_import_file_enrichment_request.py) \| [NetworkMigrationStartImportFileEnrichmentRequestDict](amazon_application_migration_service/models/network_migration_start_import_file_enrichment_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartImportFileEnrichmentResponse](amazon_application_migration_service/models/start_import_file_enrichment_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[StartImportFileEnrichmentErrorBody](amazon_application_migration_service/errors/start_import_file_enrichment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_network_migration_analysis(*, body: NetworkMigrationStartNetworkMigrationAnalysisRequest | NetworkMigrationStartNetworkMigrationAnalysisRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartNetworkMigrationAnalysisResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a network migration analysis job to evaluate connectivity and compatibility of the migration mappings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.start_network_migration_analysis(
        body=NetworkMigrationStartNetworkMigrationAnalysisRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type StartNetworkMigrationAnalysisResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartNetworkMigrationAnalysisErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.start_network_migration_analysis(
        body=NetworkMigrationStartNetworkMigrationAnalysisRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type StartNetworkMigrationAnalysisResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartNetworkMigrationAnalysisErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationStartNetworkMigrationAnalysisRequest](amazon_application_migration_service/models/network_migration_start_network_migration_analysis_request.py) \| [NetworkMigrationStartNetworkMigrationAnalysisRequestDict](amazon_application_migration_service/models/network_migration_start_network_migration_analysis_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartNetworkMigrationAnalysisResponse](amazon_application_migration_service/models/start_network_migration_analysis_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[StartNetworkMigrationAnalysisErrorBody](amazon_application_migration_service/errors/start_network_migration_analysis_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_network_migration_code_generation(*, body: NetworkMigrationStartNetworkMigrationCodeGenerationRequest | NetworkMigrationStartNetworkMigrationCodeGenerationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartNetworkMigrationCodeGenerationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a code generation job to convert network migration mappings into infrastructure-as-code templates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.start_network_migration_code_generation(
        body=NetworkMigrationStartNetworkMigrationCodeGenerationRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type StartNetworkMigrationCodeGenerationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartNetworkMigrationCodeGenerationErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.start_network_migration_code_generation(
        body=NetworkMigrationStartNetworkMigrationCodeGenerationRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type StartNetworkMigrationCodeGenerationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartNetworkMigrationCodeGenerationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationStartNetworkMigrationCodeGenerationRequest](amazon_application_migration_service/models/network_migration_start_network_migration_code_generation_request.py) \| [NetworkMigrationStartNetworkMigrationCodeGenerationRequestDict](amazon_application_migration_service/models/network_migration_start_network_migration_code_generation_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartNetworkMigrationCodeGenerationResponse](amazon_application_migration_service/models/start_network_migration_code_generation_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[StartNetworkMigrationCodeGenerationErrorBody](amazon_application_migration_service/errors/start_network_migration_code_generation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_network_migration_deployment(*, body: NetworkMigrationStartNetworkMigrationDeploymentRequest | NetworkMigrationStartNetworkMigrationDeploymentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartNetworkMigrationDeployerJobResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a deployment job to create the target network infrastructure based on the generated code templates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.start_network_migration_deployment(
        body=NetworkMigrationStartNetworkMigrationDeploymentRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type StartNetworkMigrationDeployerJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartNetworkMigrationDeploymentErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.start_network_migration_deployment(
        body=NetworkMigrationStartNetworkMigrationDeploymentRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type StartNetworkMigrationDeployerJobResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartNetworkMigrationDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationStartNetworkMigrationDeploymentRequest](amazon_application_migration_service/models/network_migration_start_network_migration_deployment_request.py) \| [NetworkMigrationStartNetworkMigrationDeploymentRequestDict](amazon_application_migration_service/models/network_migration_start_network_migration_deployment_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartNetworkMigrationDeployerJobResponse](amazon_application_migration_service/models/start_network_migration_deployer_job_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[StartNetworkMigrationDeploymentErrorBody](amazon_application_migration_service/errors/start_network_migration_deployment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_network_migration_mapping(*, body: NetworkMigrationStartNetworkMigrationMappingRequest | NetworkMigrationStartNetworkMigrationMappingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartNetworkMigrationMappingResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the network migration mapping process for a given network migration execution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.start_network_migration_mapping(
        body=NetworkMigrationStartNetworkMigrationMappingRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type StartNetworkMigrationMappingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartNetworkMigrationMappingErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.start_network_migration_mapping(
        body=NetworkMigrationStartNetworkMigrationMappingRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
        ),
    )
    # TODO: Handle 'response' of type StartNetworkMigrationMappingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartNetworkMigrationMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationStartNetworkMigrationMappingRequest](amazon_application_migration_service/models/network_migration_start_network_migration_mapping_request.py) \| [NetworkMigrationStartNetworkMigrationMappingRequestDict](amazon_application_migration_service/models/network_migration_start_network_migration_mapping_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartNetworkMigrationMappingResponse](amazon_application_migration_service/models/start_network_migration_mapping_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[StartNetworkMigrationMappingErrorBody](amazon_application_migration_service/errors/start_network_migration_mapping_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_network_migration_mapping_update(*, body: NetworkMigrationStartNetworkMigrationMappingUpdateRequest | NetworkMigrationStartNetworkMigrationMappingUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartNetworkMigrationMappingUpdateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a job to apply customer modifications to network migration mappings, such as changing properties.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.start_network_migration_mapping_update(
        body=NetworkMigrationStartNetworkMigrationMappingUpdateRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
            constructs=[
                StartNetworkMigrationMappingUpdateConstruct(
                    segment_id="12345678-abcd-abcd-efab-0123456789ab",
                    construct_id="abc45678-abcd-abcd-efab-012345678abc",
                    construct_type="AWS::EC2::VPC",
                    operation=OperationUnion(update=UpdateOperation(properties={"CidrBlock": "10.31.0.0/22"})),
                ),
            ],
            segments=[
                StartNetworkMigrationMappingUpdateSegment(
                    segment_id="12345678-abcd-abcd-efab-0123456789ab",
                    target_account="234567890123",
                    scope_tags={"key1": "val1", "key2": "val2"},
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type StartNetworkMigrationMappingUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartNetworkMigrationMappingUpdateErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.start_network_migration_mapping_update(
        body=NetworkMigrationStartNetworkMigrationMappingUpdateRequest(
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            network_migration_definition_id="nmd-01234567891234567",
            constructs=[
                StartNetworkMigrationMappingUpdateConstruct(
                    segment_id="12345678-abcd-abcd-efab-0123456789ab",
                    construct_id="abc45678-abcd-abcd-efab-012345678abc",
                    construct_type="AWS::EC2::VPC",
                    operation=OperationUnion(update=UpdateOperation(properties={"CidrBlock": "10.31.0.0/22"})),
                ),
            ],
            segments=[
                StartNetworkMigrationMappingUpdateSegment(
                    segment_id="12345678-abcd-abcd-efab-0123456789ab",
                    target_account="234567890123",
                    scope_tags={"key1": "val1", "key2": "val2"},
                ),
            ],
        ),
    )
    # TODO: Handle 'response' of type StartNetworkMigrationMappingUpdateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartNetworkMigrationMappingUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationStartNetworkMigrationMappingUpdateRequest](amazon_application_migration_service/models/network_migration_start_network_migration_mapping_update_request.py) \| [NetworkMigrationStartNetworkMigrationMappingUpdateRequestDict](amazon_application_migration_service/models/network_migration_start_network_migration_mapping_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartNetworkMigrationMappingUpdateResponse](amazon_application_migration_service/models/start_network_migration_mapping_update_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[StartNetworkMigrationMappingUpdateErrorBody](amazon_application_migration_service/errors/start_network_migration_mapping_update_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_network_migration_definition(*, body: NetworkMigrationUpdateNetworkMigrationDefinitionRequest | NetworkMigrationUpdateNetworkMigrationDefinitionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> NetworkMigrationDefinition</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing network migration definition with new source or target configurations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.update_network_migration_definition(
        body=NetworkMigrationUpdateNetworkMigrationDefinitionRequest(
            network_migration_definition_id="nmd-01234567891234567",
            name="network1",
            description="network 1 description",
            source_configurations=[
                SourceConfiguration(
                    source_environment="NSX",
                    source_s3_configuration=SourceS3Configuration(
                        s3_bucket="source_bucket", s3_bucket_owner="012345678901", s3_key="source_key"
                    ),
                ),
            ],
            target_s3_configuration=TargetS3ConfigurationUpdate(
                s3_bucket="target_bucket", s3_bucket_owner="012345678901"
            ),
            target_network=TargetNetworkUpdate(topology="ISOLATED_VPC", inbound_cidr="192.168.1.0/24"),
        ),
    )
    # TODO: Handle 'response' of type NetworkMigrationDefinition
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNetworkMigrationDefinitionErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.update_network_migration_definition(
        body=NetworkMigrationUpdateNetworkMigrationDefinitionRequest(
            network_migration_definition_id="nmd-01234567891234567",
            name="network1",
            description="network 1 description",
            source_configurations=[
                SourceConfiguration(
                    source_environment="NSX",
                    source_s3_configuration=SourceS3Configuration(
                        s3_bucket="source_bucket", s3_bucket_owner="012345678901", s3_key="source_key"
                    ),
                ),
            ],
            target_s3_configuration=TargetS3ConfigurationUpdate(
                s3_bucket="target_bucket", s3_bucket_owner="012345678901"
            ),
            target_network=TargetNetworkUpdate(topology="ISOLATED_VPC", inbound_cidr="192.168.1.0/24"),
        ),
    )
    # TODO: Handle 'response' of type NetworkMigrationDefinition
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNetworkMigrationDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationUpdateNetworkMigrationDefinitionRequest](amazon_application_migration_service/models/network_migration_update_network_migration_definition_request.py) \| [NetworkMigrationUpdateNetworkMigrationDefinitionRequestDict](amazon_application_migration_service/models/network_migration_update_network_migration_definition_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[NetworkMigrationDefinition](amazon_application_migration_service/models/network_migration_definition.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UpdateNetworkMigrationDefinitionErrorBody](amazon_application_migration_service/errors/update_network_migration_definition_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_network_migration_mapper_segment(*, body: NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest | NetworkMigrationUpdateNetworkMigrationMapperSegmentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> NetworkMigrationMapperSegment</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a mapper segment's configuration, such as changing its scope tags.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.network_migration.update_network_migration_mapper_segment(
        body=NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest(
            network_migration_definition_id="nmd-01234567891234567",
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            segment_id="12345678-abcd-abcd-efab-0123456789ab",
        ),
    )
    # TODO: Handle 'response' of type NetworkMigrationMapperSegment
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNetworkMigrationMapperSegmentErrorBody
```

**Async**

```python
try:
    response = await async_client.network_migration.update_network_migration_mapper_segment(
        body=NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest(
            network_migration_definition_id="nmd-01234567891234567",
            network_migration_execution_id="01234567-abcd-abcd-abcd-0123456789ab",
            segment_id="12345678-abcd-abcd-efab-0123456789ab",
        ),
    )
    # TODO: Handle 'response' of type NetworkMigrationMapperSegment
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateNetworkMigrationMapperSegmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest](amazon_application_migration_service/models/network_migration_update_network_migration_mapper_segment_request.py) \| [NetworkMigrationUpdateNetworkMigrationMapperSegmentRequestDict](amazon_application_migration_service/models/network_migration_update_network_migration_mapper_segment_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[NetworkMigrationMapperSegment](amazon_application_migration_service/models/network_migration_mapper_segment.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UpdateNetworkMigrationMapperSegmentErrorBody](amazon_application_migration_service/errors/update_network_migration_mapper_segment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_application_migration_service/apis/operations.py)

<details>
<summary><code>def archive_wave(*, body: ArchiveWaveRequest | ArchiveWaveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Wave</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Archive wave.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.archive_wave()
    # TODO: Handle 'response' of type Wave
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ArchiveWaveErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.archive_wave()
    # TODO: Handle 'response' of type Wave
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ArchiveWaveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ArchiveWaveRequest](amazon_application_migration_service/models/archive_wave_request.py) \| [ArchiveWaveRequestDict](amazon_application_migration_service/models/archive_wave_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Wave](amazon_application_migration_service/models/wave.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ArchiveWaveErrorBody](amazon_application_migration_service/errors/archive_wave_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def change_server_life_cycle_state(*, body: ChangeServerLifeCycleStateRequest | ChangeServerLifeCycleStateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SourceServer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows the user to set the SourceServer.LifeCycle.state property for specific Source Server IDs to one of the following: READY_FOR_TEST or READY_FOR_CUTOVER. This command only works if the Source Server is already launchable (dataReplicationInfo.lagDuration is not null.)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.change_server_life_cycle_state()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ChangeServerLifeCycleStateErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.change_server_life_cycle_state()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ChangeServerLifeCycleStateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ChangeServerLifeCycleStateRequest](amazon_application_migration_service/models/change_server_life_cycle_state_request.py) \| [ChangeServerLifeCycleStateRequestDict](amazon_application_migration_service/models/change_server_life_cycle_state_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SourceServer](amazon_application_migration_service/models/source_server.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ChangeServerLifeCycleStateErrorBody](amazon_application_migration_service/errors/change_server_life_cycle_state_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_connector(*, body: CreateConnectorRequest | CreateConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Connector</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Connector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.create_connector()
    # TODO: Handle 'response' of type Connector
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectorErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_connector()
    # TODO: Handle 'response' of type Connector
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateConnectorRequest](amazon_application_migration_service/models/create_connector_request.py) \| [CreateConnectorRequestDict](amazon_application_migration_service/models/create_connector_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Connector](amazon_application_migration_service/models/connector.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[CreateConnectorErrorBody](amazon_application_migration_service/errors/create_connector_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_connector(*, body: DeleteConnectorRequest | DeleteConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete Connector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.delete_connector()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectorErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_connector()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteConnectorRequest](amazon_application_migration_service/models/delete_connector_request.py) \| [DeleteConnectorRequestDict](amazon_application_migration_service/models/delete_connector_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DeleteConnectorErrorBody](amazon_application_migration_service/errors/delete_connector_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_job(*, body: DeleteJobRequest | DeleteJobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a single Job by ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.delete_job()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteJobErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_job()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteJobRequest](amazon_application_migration_service/models/delete_job_request.py) \| [DeleteJobRequestDict](amazon_application_migration_service/models/delete_job_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DeleteJobErrorBody](amazon_application_migration_service/errors/delete_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_vcenter_client(*, body: DeleteVcenterClientRequest | DeleteVcenterClientRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a given vCenter client by ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.delete_vcenter_client()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVcenterClientErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_vcenter_client()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVcenterClientErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteVcenterClientRequest](amazon_application_migration_service/models/delete_vcenter_client_request.py) \| [DeleteVcenterClientRequestDict](amazon_application_migration_service/models/delete_vcenter_client_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DeleteVcenterClientErrorBody](amazon_application_migration_service/errors/delete_vcenter_client_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_applications(*, body: DisassociateApplicationsRequest | DisassociateApplicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociate applications from wave.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.disassociate_applications()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateApplicationsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.disassociate_applications()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DisassociateApplicationsRequest](amazon_application_migration_service/models/disassociate_applications_request.py) \| [DisassociateApplicationsRequestDict](amazon_application_migration_service/models/disassociate_applications_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DisassociateApplicationsErrorBody](amazon_application_migration_service/errors/disassociate_applications_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_connectors(*, body: ListConnectorsRequest | ListConnectorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListConnectorsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Connectors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_connectors()
    # TODO: Handle 'response' of type ListConnectorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectorsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_connectors()
    # TODO: Handle 'response' of type ListConnectorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListConnectorsRequest](amazon_application_migration_service/models/list_connectors_request.py) \| [ListConnectorsRequestDict](amazon_application_migration_service/models/list_connectors_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListConnectorsResponse](amazon_application_migration_service/models/list_connectors_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListConnectorsErrorBody](amazon_application_migration_service/errors/list_connectors_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_exports(*, body: ListExportsRequest | ListExportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListExportsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List exports.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_exports()
    # TODO: Handle 'response' of type ListExportsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExportsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_exports()
    # TODO: Handle 'response' of type ListExportsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListExportsRequest](amazon_application_migration_service/models/list_exports_request.py) \| [ListExportsRequestDict](amazon_application_migration_service/models/list_exports_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListExportsResponse](amazon_application_migration_service/models/list_exports_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListExportsErrorBody](amazon_application_migration_service/errors/list_exports_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_import_errors(*, body: ListImportErrorsRequest | ListImportErrorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListImportErrorsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List import errors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_import_errors()
    # TODO: Handle 'response' of type ListImportErrorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImportErrorsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_import_errors()
    # TODO: Handle 'response' of type ListImportErrorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImportErrorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListImportErrorsRequest](amazon_application_migration_service/models/list_import_errors_request.py) \| [ListImportErrorsRequestDict](amazon_application_migration_service/models/list_import_errors_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListImportErrorsResponse](amazon_application_migration_service/models/list_import_errors_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListImportErrorsErrorBody](amazon_application_migration_service/errors/list_import_errors_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_imports(*, body: ListImportsRequest | ListImportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListImportsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List imports.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_imports()
    # TODO: Handle 'response' of type ListImportsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImportsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_imports()
    # TODO: Handle 'response' of type ListImportsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListImportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListImportsRequest](amazon_application_migration_service/models/list_imports_request.py) \| [ListImportsRequestDict](amazon_application_migration_service/models/list_imports_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListImportsResponse](amazon_application_migration_service/models/list_imports_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListImportsErrorBody](amazon_application_migration_service/errors/list_imports_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_managed_accounts(*, body: ListManagedAccountsRequest | ListManagedAccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListManagedAccountsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Managed Accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_managed_accounts()
    # TODO: Handle 'response' of type ListManagedAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListManagedAccountsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_managed_accounts()
    # TODO: Handle 'response' of type ListManagedAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListManagedAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListManagedAccountsRequest](amazon_application_migration_service/models/list_managed_accounts_request.py) \| [ListManagedAccountsRequestDict](amazon_application_migration_service/models/list_managed_accounts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListManagedAccountsResponse](amazon_application_migration_service/models/list_managed_accounts_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListManagedAccountsErrorBody](amazon_application_migration_service/errors/list_managed_accounts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def pause_replication(*, body: PauseReplicationRequest | PauseReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SourceServer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Pause Replication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.pause_replication()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PauseReplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.pause_replication()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PauseReplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PauseReplicationRequest](amazon_application_migration_service/models/pause_replication_request.py) \| [PauseReplicationRequestDict](amazon_application_migration_service/models/pause_replication_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SourceServer](amazon_application_migration_service/models/source_server.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[PauseReplicationErrorBody](amazon_application_migration_service/errors/pause_replication_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_source_server_action(*, body: PutSourceServerActionRequest | PutSourceServerActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SourceServerActionDocument</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Put source server post migration custom action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.put_source_server_action()
    # TODO: Handle 'response' of type SourceServerActionDocument
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutSourceServerActionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.put_source_server_action()
    # TODO: Handle 'response' of type SourceServerActionDocument
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutSourceServerActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PutSourceServerActionRequest](amazon_application_migration_service/models/put_source_server_action_request.py) \| [PutSourceServerActionRequestDict](amazon_application_migration_service/models/put_source_server_action_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SourceServerActionDocument](amazon_application_migration_service/models/source_server_action_document.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[PutSourceServerActionErrorBody](amazon_application_migration_service/errors/put_source_server_action_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_template_action(*, body: PutTemplateActionRequest | PutTemplateActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TemplateActionDocument</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Put template post migration custom action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.put_template_action()
    # TODO: Handle 'response' of type TemplateActionDocument
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutTemplateActionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.put_template_action()
    # TODO: Handle 'response' of type TemplateActionDocument
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutTemplateActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PutTemplateActionRequest](amazon_application_migration_service/models/put_template_action_request.py) \| [PutTemplateActionRequestDict](amazon_application_migration_service/models/put_template_action_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TemplateActionDocument](amazon_application_migration_service/models/template_action_document.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[PutTemplateActionErrorBody](amazon_application_migration_service/errors/put_template_action_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_source_server_action(*, body: RemoveSourceServerActionRequest | RemoveSourceServerActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove source server post migration custom action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.remove_source_server_action()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveSourceServerActionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.remove_source_server_action()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveSourceServerActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RemoveSourceServerActionRequest](amazon_application_migration_service/models/remove_source_server_action_request.py) \| [RemoveSourceServerActionRequestDict](amazon_application_migration_service/models/remove_source_server_action_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[RemoveSourceServerActionErrorBody](amazon_application_migration_service/errors/remove_source_server_action_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_template_action(*, body: RemoveTemplateActionRequest | RemoveTemplateActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove template post migration custom action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.remove_template_action()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTemplateActionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.remove_template_action()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTemplateActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RemoveTemplateActionRequest](amazon_application_migration_service/models/remove_template_action_request.py) \| [RemoveTemplateActionRequestDict](amazon_application_migration_service/models/remove_template_action_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[RemoveTemplateActionErrorBody](amazon_application_migration_service/errors/remove_template_action_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resume_replication(*, body: ResumeReplicationRequest | ResumeReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SourceServer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resume Replication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.resume_replication()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResumeReplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.resume_replication()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResumeReplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ResumeReplicationRequest](amazon_application_migration_service/models/resume_replication_request.py) \| [ResumeReplicationRequestDict](amazon_application_migration_service/models/resume_replication_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SourceServer](amazon_application_migration_service/models/source_server.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ResumeReplicationErrorBody](amazon_application_migration_service/errors/resume_replication_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_export(*, body: StartExportRequest | StartExportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartExportResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Start export.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.start_export()
    # TODO: Handle 'response' of type StartExportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartExportErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_export()
    # TODO: Handle 'response' of type StartExportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartExportRequest](amazon_application_migration_service/models/start_export_request.py) \| [StartExportRequestDict](amazon_application_migration_service/models/start_export_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartExportResponse](amazon_application_migration_service/models/start_export_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[StartExportErrorBody](amazon_application_migration_service/errors/start_export_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_import(*, body: StartImportRequest | StartImportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartImportResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Start import.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.start_import()
    # TODO: Handle 'response' of type StartImportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartImportErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_import()
    # TODO: Handle 'response' of type StartImportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartImportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartImportRequest](amazon_application_migration_service/models/start_import_request.py) \| [StartImportRequestDict](amazon_application_migration_service/models/start_import_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartImportResponse](amazon_application_migration_service/models/start_import_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[StartImportErrorBody](amazon_application_migration_service/errors/start_import_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_replication(*, body: StartReplicationRequest | StartReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SourceServer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Start replication for source server irrespective of its replication type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.start_replication()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartReplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_replication()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartReplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartReplicationRequest](amazon_application_migration_service/models/start_replication_request.py) \| [StartReplicationRequestDict](amazon_application_migration_service/models/start_replication_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SourceServer](amazon_application_migration_service/models/source_server.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[StartReplicationErrorBody](amazon_application_migration_service/errors/start_replication_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_replication(*, body: StopReplicationRequest | StopReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SourceServer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stop Replication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.stop_replication()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopReplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.stop_replication()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopReplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StopReplicationRequest](amazon_application_migration_service/models/stop_replication_request.py) \| [StopReplicationRequestDict](amazon_application_migration_service/models/stop_replication_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SourceServer](amazon_application_migration_service/models/source_server.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[StopReplicationErrorBody](amazon_application_migration_service/errors/stop_replication_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unarchive_wave(*, body: UnarchiveWaveRequest | UnarchiveWaveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Wave</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unarchive wave.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.unarchive_wave()
    # TODO: Handle 'response' of type Wave
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnarchiveWaveErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.unarchive_wave()
    # TODO: Handle 'response' of type Wave
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnarchiveWaveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UnarchiveWaveRequest](amazon_application_migration_service/models/unarchive_wave_request.py) \| [UnarchiveWaveRequestDict](amazon_application_migration_service/models/unarchive_wave_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Wave](amazon_application_migration_service/models/wave.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UnarchiveWaveErrorBody](amazon_application_migration_service/errors/unarchive_wave_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connector(*, body: UpdateConnectorRequest | UpdateConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Connector</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update Connector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.update_connector()
    # TODO: Handle 'response' of type Connector
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectorErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_connector()
    # TODO: Handle 'response' of type Connector
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateConnectorRequest](amazon_application_migration_service/models/update_connector_request.py) \| [UpdateConnectorRequestDict](amazon_application_migration_service/models/update_connector_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Connector](amazon_application_migration_service/models/connector.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UpdateConnectorErrorBody](amazon_application_migration_service/errors/update_connector_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_source_server(*, body: UpdateSourceServerRequest | UpdateSourceServerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SourceServer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update Source Server.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.update_source_server()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSourceServerErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_source_server()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSourceServerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateSourceServerRequest](amazon_application_migration_service/models/update_source_server_request.py) \| [UpdateSourceServerRequestDict](amazon_application_migration_service/models/update_source_server_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SourceServer](amazon_application_migration_service/models/source_server.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UpdateSourceServerErrorBody](amazon_application_migration_service/errors/update_source_server_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_source_server_replication_type(*, body: UpdateSourceServerReplicationTypeRequest | UpdateSourceServerReplicationTypeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SourceServer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows you to change between the AGENT_BASED replication type and the SNAPSHOT_SHIPPING replication type. SNAPSHOT_SHIPPING should be used for agentless replication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.update_source_server_replication_type()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSourceServerReplicationTypeErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_source_server_replication_type()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateSourceServerReplicationTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateSourceServerReplicationTypeRequest](amazon_application_migration_service/models/update_source_server_replication_type_request.py) \| [UpdateSourceServerReplicationTypeRequestDict](amazon_application_migration_service/models/update_source_server_replication_type_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SourceServer](amazon_application_migration_service/models/source_server.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UpdateSourceServerReplicationTypeErrorBody](amazon_application_migration_service/errors/update_source_server_replication_type_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Replication

> Source: [Replication](amazon_application_migration_service/apis/replication.py)

<details>
<summary><code>def create_replication_configuration_template(*, body: CreateReplicationConfigurationTemplateRequest | CreateReplicationConfigurationTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ReplicationConfigurationTemplate</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new ReplicationConfigurationTemplate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.replication.create_replication_configuration_template()
    # TODO: Handle 'response' of type ReplicationConfigurationTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateReplicationConfigurationTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.replication.create_replication_configuration_template()
    # TODO: Handle 'response' of type ReplicationConfigurationTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateReplicationConfigurationTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateReplicationConfigurationTemplateRequest](amazon_application_migration_service/models/create_replication_configuration_template_request.py) \| [CreateReplicationConfigurationTemplateRequestDict](amazon_application_migration_service/models/create_replication_configuration_template_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ReplicationConfigurationTemplate](amazon_application_migration_service/models/replication_configuration_template.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[CreateReplicationConfigurationTemplateErrorBody](amazon_application_migration_service/errors/create_replication_configuration_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_replication_configuration_template(*, body: DeleteReplicationConfigurationTemplateRequest | DeleteReplicationConfigurationTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a single Replication Configuration Template by ID

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.replication.delete_replication_configuration_template()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteReplicationConfigurationTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.replication.delete_replication_configuration_template()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteReplicationConfigurationTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteReplicationConfigurationTemplateRequest](amazon_application_migration_service/models/delete_replication_configuration_template_request.py) \| [DeleteReplicationConfigurationTemplateRequestDict](amazon_application_migration_service/models/delete_replication_configuration_template_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DeleteReplicationConfigurationTemplateErrorBody](amazon_application_migration_service/errors/delete_replication_configuration_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_configuration_templates(*, body: DescribeReplicationConfigurationTemplatesRequest | DescribeReplicationConfigurationTemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeReplicationConfigurationTemplatesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all ReplicationConfigurationTemplates, filtered by replication configuration template IDs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.replication.describe_replication_configuration_templates()
    # TODO: Handle 'response' of type DescribeReplicationConfigurationTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReplicationConfigurationTemplatesErrorBody
```

**Async**

```python
try:
    response = await async_client.replication.describe_replication_configuration_templates()
    # TODO: Handle 'response' of type DescribeReplicationConfigurationTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReplicationConfigurationTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeReplicationConfigurationTemplatesRequest](amazon_application_migration_service/models/describe_replication_configuration_templates_request.py) \| [DescribeReplicationConfigurationTemplatesRequestDict](amazon_application_migration_service/models/describe_replication_configuration_templates_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeReplicationConfigurationTemplatesResponse](amazon_application_migration_service/models/describe_replication_configuration_templates_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DescribeReplicationConfigurationTemplatesErrorBody](amazon_application_migration_service/errors/describe_replication_configuration_templates_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_replication_configuration(*, body: GetReplicationConfigurationRequest | GetReplicationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ReplicationConfiguration</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all ReplicationConfigurations, filtered by Source Server ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.replication.get_replication_configuration()
    # TODO: Handle 'response' of type ReplicationConfiguration
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetReplicationConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.replication.get_replication_configuration()
    # TODO: Handle 'response' of type ReplicationConfiguration
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetReplicationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetReplicationConfigurationRequest](amazon_application_migration_service/models/get_replication_configuration_request.py) \| [GetReplicationConfigurationRequestDict](amazon_application_migration_service/models/get_replication_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ReplicationConfiguration](amazon_application_migration_service/models/replication_configuration.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[GetReplicationConfigurationErrorBody](amazon_application_migration_service/errors/get_replication_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retry_data_replication(*, body: RetryDataReplicationRequest | RetryDataReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SourceServer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Causes the data replication initiation sequence to begin immediately upon next Handshake for specified SourceServer IDs, regardless of when the previous initiation started. This command will not work if the SourceServer is not stalled or is in a DISCONNECTED or STOPPED state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.replication.retry_data_replication()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetryDataReplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.replication.retry_data_replication()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetryDataReplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RetryDataReplicationRequest](amazon_application_migration_service/models/retry_data_replication_request.py) \| [RetryDataReplicationRequestDict](amazon_application_migration_service/models/retry_data_replication_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SourceServer](amazon_application_migration_service/models/source_server.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[RetryDataReplicationErrorBody](amazon_application_migration_service/errors/retry_data_replication_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_replication_configuration(*, body: UpdateReplicationConfigurationRequest | UpdateReplicationConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ReplicationConfiguration</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows you to update multiple ReplicationConfigurations by Source Server ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.replication.update_replication_configuration()
    # TODO: Handle 'response' of type ReplicationConfiguration
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateReplicationConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.replication.update_replication_configuration()
    # TODO: Handle 'response' of type ReplicationConfiguration
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateReplicationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateReplicationConfigurationRequest](amazon_application_migration_service/models/update_replication_configuration_request.py) \| [UpdateReplicationConfigurationRequestDict](amazon_application_migration_service/models/update_replication_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ReplicationConfiguration](amazon_application_migration_service/models/replication_configuration.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UpdateReplicationConfigurationErrorBody](amazon_application_migration_service/errors/update_replication_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_replication_configuration_template(*, body: UpdateReplicationConfigurationTemplateRequest | UpdateReplicationConfigurationTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ReplicationConfigurationTemplate</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a ReplicationConfigurationTemplate by ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.replication.update_replication_configuration_template()
    # TODO: Handle 'response' of type ReplicationConfigurationTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateReplicationConfigurationTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.replication.update_replication_configuration_template()
    # TODO: Handle 'response' of type ReplicationConfigurationTemplate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateReplicationConfigurationTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateReplicationConfigurationTemplateRequest](amazon_application_migration_service/models/update_replication_configuration_template_request.py) \| [UpdateReplicationConfigurationTemplateRequestDict](amazon_application_migration_service/models/update_replication_configuration_template_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ReplicationConfigurationTemplate](amazon_application_migration_service/models/replication_configuration_template.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UpdateReplicationConfigurationTemplateErrorBody](amazon_application_migration_service/errors/update_replication_configuration_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SourceServers

> Source: [SourceServers](amazon_application_migration_service/apis/source_servers.py)

<details>
<summary><code>def delete_source_server(*, body: DeleteSourceServerRequest | DeleteSourceServerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a single source server by ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.source_servers.delete_source_server()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSourceServerErrorBody
```

**Async**

```python
try:
    response = await async_client.source_servers.delete_source_server()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSourceServerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteSourceServerRequest](amazon_application_migration_service/models/delete_source_server_request.py) \| [DeleteSourceServerRequestDict](amazon_application_migration_service/models/delete_source_server_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DeleteSourceServerErrorBody](amazon_application_migration_service/errors/delete_source_server_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_source_servers(*, body: DescribeSourceServersRequest | DescribeSourceServersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeSourceServersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves all SourceServers or multiple SourceServers by ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.source_servers.describe_source_servers()
    # TODO: Handle 'response' of type DescribeSourceServersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeSourceServersErrorBody
```

**Async**

```python
try:
    response = await async_client.source_servers.describe_source_servers()
    # TODO: Handle 'response' of type DescribeSourceServersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeSourceServersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeSourceServersRequest](amazon_application_migration_service/models/describe_source_servers_request.py) \| [DescribeSourceServersRequestDict](amazon_application_migration_service/models/describe_source_servers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeSourceServersResponse](amazon_application_migration_service/models/describe_source_servers_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DescribeSourceServersErrorBody](amazon_application_migration_service/errors/describe_source_servers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disconnect_from_service(*, body: DisconnectFromServiceRequest | DisconnectFromServiceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SourceServer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disconnects specific Source Servers from Application Migration Service. Data replication is stopped immediately. All AWS resources created by Application Migration Service for enabling the replication of these source servers will be terminated / deleted within 90 minutes. Launched Test or Cutover instances will NOT be terminated. If the agent on the source server has not been prevented from communicating with Application Migration Service, then it will receive a command to uninstall itself (within approximately 10 minutes). The following properties of the SourceServer will be changed immediately: dataReplicationInfo.dataReplicationState will be set to DISCONNECTED; The totalStorageBytes property for each of dataReplicationInfo.replicatedDisks will be set to zero; dataReplicationInfo.lagDuration and dataReplicationInfo.etaDateTime will be nullified.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.source_servers.disconnect_from_service()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisconnectFromServiceErrorBody
```

**Async**

```python
try:
    response = await async_client.source_servers.disconnect_from_service()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisconnectFromServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DisconnectFromServiceRequest](amazon_application_migration_service/models/disconnect_from_service_request.py) \| [DisconnectFromServiceRequestDict](amazon_application_migration_service/models/disconnect_from_service_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SourceServer](amazon_application_migration_service/models/source_server.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DisconnectFromServiceErrorBody](amazon_application_migration_service/errors/disconnect_from_service_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def initialize_service(*, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initialize Application Migration Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.source_servers.initialize_service()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type InitializeServiceErrorBody
```

**Async**

```python
try:
    response = await async_client.source_servers.initialize_service()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type InitializeServiceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[InitializeServiceErrorBody](amazon_application_migration_service/errors/initialize_service_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def mark_as_archived(*, body: MarkAsArchivedRequest | MarkAsArchivedRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SourceServer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Archives specific Source Servers by setting the SourceServer.isArchived property to true for specified SourceServers by ID. This command only works for SourceServers with a lifecycle state that equals DISCONNECTED or CUTOVER.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.source_servers.mark_as_archived()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MarkAsArchivedErrorBody
```

**Async**

```python
try:
    response = await async_client.source_servers.mark_as_archived()
    # TODO: Handle 'response' of type SourceServer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MarkAsArchivedErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MarkAsArchivedRequest](amazon_application_migration_service/models/mark_as_archived_request.py) \| [MarkAsArchivedRequestDict](amazon_application_migration_service/models/mark_as_archived_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SourceServer](amazon_application_migration_service/models/source_server.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[MarkAsArchivedErrorBody](amazon_application_migration_service/errors/mark_as_archived_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_application_migration_service/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all tags for your Application Migration Service resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | List tags for resource request by ARN. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_application_migration_service/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_application_migration_service/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_application_migration_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or overwrites only the specified tags for the specified Application Migration Service resource or resources. When you specify an existing tag key, the value is overwritten with the new value. Each resource can have a maximum of 50 tags. Each tag consists of a key and optional value.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | Tag resource by ARN. |
| <code>body</code> | <code>[TagsRequest](amazon_application_migration_service/models/tags_request.py) \| [TagsRequestDict](amazon_application_migration_service/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_application_migration_service/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_application_migration_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified set of tags from the specified set of Application Migration Service resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | Untag resource by ARN. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | Untag resource by Keys. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_application_migration_service/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_application_migration_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_application_migration_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_application_migration_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_application_migration_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## VcenterClients

> Source: [VcenterClients](amazon_application_migration_service/apis/vcenter_clients.py)

<details>
<summary><code>def describe_vcenter_clients(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DescribeVcenterClientsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the installed vCenter clients.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.vcenter_clients.describe_vcenter_clients()
    # TODO: Handle 'response' of type DescribeVcenterClientsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeVcenterClientsErrorBody
```

**Async**

```python
try:
    response = await async_client.vcenter_clients.describe_vcenter_clients()
    # TODO: Handle 'response' of type DescribeVcenterClientsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeVcenterClientsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | Maximum results to be returned in DescribeVcenterClients.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Next pagination token to be provided for DescribeVcenterClients.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeVcenterClientsResponse](amazon_application_migration_service/models/describe_vcenter_clients_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DescribeVcenterClientsErrorBody](amazon_application_migration_service/errors/describe_vcenter_clients_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Waves

> Source: [Waves](amazon_application_migration_service/apis/waves.py)

<details>
<summary><code>def associate_applications(*, body: AssociateApplicationsRequest | AssociateApplicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associate applications to wave.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.waves.associate_applications()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateApplicationsErrorBody
```

**Async**

```python
try:
    response = await async_client.waves.associate_applications()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AssociateApplicationsRequest](amazon_application_migration_service/models/associate_applications_request.py) \| [AssociateApplicationsRequestDict](amazon_application_migration_service/models/associate_applications_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[AssociateApplicationsErrorBody](amazon_application_migration_service/errors/associate_applications_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_wave(*, body: CreateWaveRequest | CreateWaveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Wave</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create wave.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.waves.create_wave()
    # TODO: Handle 'response' of type Wave
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWaveErrorBody
```

**Async**

```python
try:
    response = await async_client.waves.create_wave()
    # TODO: Handle 'response' of type Wave
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWaveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateWaveRequest](amazon_application_migration_service/models/create_wave_request.py) \| [CreateWaveRequestDict](amazon_application_migration_service/models/create_wave_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Wave](amazon_application_migration_service/models/wave.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[CreateWaveErrorBody](amazon_application_migration_service/errors/create_wave_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_application_migration_service/models/service_quota_exceeded_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_wave(*, body: DeleteWaveRequest | DeleteWaveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete wave.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.waves.delete_wave()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWaveErrorBody
```

**Async**

```python
try:
    response = await async_client.waves.delete_wave()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWaveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteWaveRequest](amazon_application_migration_service/models/delete_wave_request.py) \| [DeleteWaveRequestDict](amazon_application_migration_service/models/delete_wave_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[DeleteWaveErrorBody](amazon_application_migration_service/errors/delete_wave_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_waves(*, body: ListWavesRequest | ListWavesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListWavesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves all waves or multiple waves by ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.waves.list_waves()
    # TODO: Handle 'response' of type ListWavesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWavesErrorBody
```

**Async**

```python
try:
    response = await async_client.waves.list_waves()
    # TODO: Handle 'response' of type ListWavesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWavesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListWavesRequest](amazon_application_migration_service/models/list_waves_request.py) \| [ListWavesRequestDict](amazon_application_migration_service/models/list_waves_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListWavesResponse](amazon_application_migration_service/models/list_waves_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[ListWavesErrorBody](amazon_application_migration_service/errors/list_waves_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_wave(*, body: UpdateWaveRequest | UpdateWaveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Wave</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update wave.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.waves.update_wave()
    # TODO: Handle 'response' of type Wave
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWaveErrorBody
```

**Async**

```python
try:
    response = await async_client.waves.update_wave()
    # TODO: Handle 'response' of type Wave
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWaveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateWaveRequest](amazon_application_migration_service/models/update_wave_request.py) \| [UpdateWaveRequestDict](amazon_application_migration_service/models/update_wave_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_application_migration_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Wave](amazon_application_migration_service/models/wave.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_application_migration_service/core/exceptions.py)&#91;[UpdateWaveErrorBody](amazon_application_migration_service/errors/update_wave_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UninitializedAccountException](amazon_application_migration_service/models/uninitialized_account_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_application_migration_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_application_migration_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_application_migration_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

