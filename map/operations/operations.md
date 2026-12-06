<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_application_migration_service/apis/operations.py` · 26 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.archive_wave

- **Route**: `POST /ArchiveWave`
- **Auth**: `sigv4`
- **Signature**: `def archive_wave(*, body: ArchiveWaveRequest | ArchiveWaveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Wave`
- **Returns (raw)**: `ApiResult[Wave, ArchiveWaveErrorBody]`
- **Error**: `ArchiveWaveErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArchiveWaveRequest` | `amazon_application_migration_service/models/archive_wave_request.py` |
| `ArchiveWaveRequestDict` | `amazon_application_migration_service/models/archive_wave_request.py` |
| `Wave` | `amazon_application_migration_service/models/wave.py` |
| `ArchiveWaveErrorBody` | `amazon_application_migration_service/errors/archive_wave_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.operations.change_server_life_cycle_state

- **Route**: `POST /ChangeServerLifeCycleState`
- **Auth**: `sigv4`
- **Signature**: `def change_server_life_cycle_state(*, body: ChangeServerLifeCycleStateRequest | ChangeServerLifeCycleStateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SourceServer`
- **Returns (raw)**: `ApiResult[SourceServer, ChangeServerLifeCycleStateErrorBody]`
- **Error**: `ChangeServerLifeCycleStateErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ChangeServerLifeCycleStateRequest` | `amazon_application_migration_service/models/change_server_life_cycle_state_request.py` |
| `ChangeServerLifeCycleStateRequestDict` | `amazon_application_migration_service/models/change_server_life_cycle_state_request.py` |
| `SourceServer` | `amazon_application_migration_service/models/source_server.py` |
| `ChangeServerLifeCycleStateErrorBody` | `amazon_application_migration_service/errors/change_server_life_cycle_state_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.operations.create_connector

- **Route**: `POST /CreateConnector`
- **Auth**: `sigv4`
- **Signature**: `def create_connector(*, body: CreateConnectorRequest | CreateConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Connector`
- **Returns (raw)**: `ApiResult[Connector, CreateConnectorErrorBody]`
- **Error**: `CreateConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateConnectorRequest` | `amazon_application_migration_service/models/create_connector_request.py` |
| `CreateConnectorRequestDict` | `amazon_application_migration_service/models/create_connector_request.py` |
| `Connector` | `amazon_application_migration_service/models/connector.py` |
| `CreateConnectorErrorBody` | `amazon_application_migration_service/errors/create_connector_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |

### client.operations.delete_connector

- **Route**: `POST /DeleteConnector`
- **Auth**: `sigv4`
- **Signature**: `def delete_connector(*, body: DeleteConnectorRequest | DeleteConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteConnectorErrorBody]`
- **Error**: `DeleteConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConnectorRequest` | `amazon_application_migration_service/models/delete_connector_request.py` |
| `DeleteConnectorRequestDict` | `amazon_application_migration_service/models/delete_connector_request.py` |
| `DeleteConnectorErrorBody` | `amazon_application_migration_service/errors/delete_connector_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.operations.delete_job

- **Route**: `POST /DeleteJob`
- **Auth**: `sigv4`
- **Signature**: `def delete_job(*, body: DeleteJobRequest | DeleteJobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteJobErrorBody]`
- **Error**: `DeleteJobErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteJobRequest` | `amazon_application_migration_service/models/delete_job_request.py` |
| `DeleteJobRequestDict` | `amazon_application_migration_service/models/delete_job_request.py` |
| `DeleteJobErrorBody` | `amazon_application_migration_service/errors/delete_job_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.operations.delete_vcenter_client

- **Route**: `POST /DeleteVcenterClient`
- **Auth**: `sigv4`
- **Signature**: `def delete_vcenter_client(*, body: DeleteVcenterClientRequest | DeleteVcenterClientRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteVcenterClientErrorBody]`
- **Error**: `DeleteVcenterClientErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteVcenterClientRequest` | `amazon_application_migration_service/models/delete_vcenter_client_request.py` |
| `DeleteVcenterClientRequestDict` | `amazon_application_migration_service/models/delete_vcenter_client_request.py` |
| `DeleteVcenterClientErrorBody` | `amazon_application_migration_service/errors/delete_vcenter_client_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.operations.disassociate_applications

- **Route**: `POST /DisassociateApplications`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_applications(*, body: DisassociateApplicationsRequest | DisassociateApplicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateApplicationsErrorBody]`
- **Error**: `DisassociateApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateApplicationsRequest` | `amazon_application_migration_service/models/disassociate_applications_request.py` |
| `DisassociateApplicationsRequestDict` | `amazon_application_migration_service/models/disassociate_applications_request.py` |
| `DisassociateApplicationsErrorBody` | `amazon_application_migration_service/errors/disassociate_applications_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.operations.list_connectors

- **Route**: `POST /ListConnectors`
- **Auth**: `sigv4`
- **Signature**: `def list_connectors(*, body: ListConnectorsRequest | ListConnectorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListConnectorsResponse`
- **Returns (raw)**: `ApiResult[ListConnectorsResponse, ListConnectorsErrorBody]`
- **Error**: `ListConnectorsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListConnectorsRequest` | `amazon_application_migration_service/models/list_connectors_request.py` |
| `ListConnectorsRequestDict` | `amazon_application_migration_service/models/list_connectors_request.py` |
| `ListConnectorsResponse` | `amazon_application_migration_service/models/list_connectors_response.py` |
| `ListConnectorsErrorBody` | `amazon_application_migration_service/errors/list_connectors_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |

### client.operations.list_exports

- **Route**: `POST /ListExports`
- **Auth**: `sigv4`
- **Signature**: `def list_exports(*, body: ListExportsRequest | ListExportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListExportsResponse`
- **Returns (raw)**: `ApiResult[ListExportsResponse, ListExportsErrorBody]`
- **Error**: `ListExportsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListExportsRequest` | `amazon_application_migration_service/models/list_exports_request.py` |
| `ListExportsRequestDict` | `amazon_application_migration_service/models/list_exports_request.py` |
| `ListExportsResponse` | `amazon_application_migration_service/models/list_exports_response.py` |
| `ListExportsErrorBody` | `amazon_application_migration_service/errors/list_exports_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |

### client.operations.list_import_errors

- **Route**: `POST /ListImportErrors`
- **Auth**: `sigv4`
- **Signature**: `def list_import_errors(*, body: ListImportErrorsRequest | ListImportErrorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListImportErrorsResponse`
- **Returns (raw)**: `ApiResult[ListImportErrorsResponse, ListImportErrorsErrorBody]`
- **Error**: `ListImportErrorsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListImportErrorsRequest` | `amazon_application_migration_service/models/list_import_errors_request.py` |
| `ListImportErrorsRequestDict` | `amazon_application_migration_service/models/list_import_errors_request.py` |
| `ListImportErrorsResponse` | `amazon_application_migration_service/models/list_import_errors_response.py` |
| `ListImportErrorsErrorBody` | `amazon_application_migration_service/errors/list_import_errors_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |

### client.operations.list_imports

- **Route**: `POST /ListImports`
- **Auth**: `sigv4`
- **Signature**: `def list_imports(*, body: ListImportsRequest | ListImportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListImportsResponse`
- **Returns (raw)**: `ApiResult[ListImportsResponse, ListImportsErrorBody]`
- **Error**: `ListImportsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListImportsRequest` | `amazon_application_migration_service/models/list_imports_request.py` |
| `ListImportsRequestDict` | `amazon_application_migration_service/models/list_imports_request.py` |
| `ListImportsResponse` | `amazon_application_migration_service/models/list_imports_response.py` |
| `ListImportsErrorBody` | `amazon_application_migration_service/errors/list_imports_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |

### client.operations.list_managed_accounts

- **Route**: `POST /ListManagedAccounts`
- **Auth**: `sigv4`
- **Signature**: `def list_managed_accounts(*, body: ListManagedAccountsRequest | ListManagedAccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListManagedAccountsResponse`
- **Returns (raw)**: `ApiResult[ListManagedAccountsResponse, ListManagedAccountsErrorBody]`
- **Error**: `ListManagedAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListManagedAccountsRequest` | `amazon_application_migration_service/models/list_managed_accounts_request.py` |
| `ListManagedAccountsRequestDict` | `amazon_application_migration_service/models/list_managed_accounts_request.py` |
| `ListManagedAccountsResponse` | `amazon_application_migration_service/models/list_managed_accounts_response.py` |
| `ListManagedAccountsErrorBody` | `amazon_application_migration_service/errors/list_managed_accounts_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |

### client.operations.pause_replication

- **Route**: `POST /PauseReplication`
- **Auth**: `sigv4`
- **Signature**: `def pause_replication(*, body: PauseReplicationRequest | PauseReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SourceServer`
- **Returns (raw)**: `ApiResult[SourceServer, PauseReplicationErrorBody]`
- **Error**: `PauseReplicationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PauseReplicationRequest` | `amazon_application_migration_service/models/pause_replication_request.py` |
| `PauseReplicationRequestDict` | `amazon_application_migration_service/models/pause_replication_request.py` |
| `SourceServer` | `amazon_application_migration_service/models/source_server.py` |
| `PauseReplicationErrorBody` | `amazon_application_migration_service/errors/pause_replication_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.operations.put_source_server_action

- **Route**: `POST /PutSourceServerAction`
- **Auth**: `sigv4`
- **Signature**: `def put_source_server_action(*, body: PutSourceServerActionRequest | PutSourceServerActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SourceServerActionDocument`
- **Returns (raw)**: `ApiResult[SourceServerActionDocument, PutSourceServerActionErrorBody]`
- **Error**: `PutSourceServerActionErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PutSourceServerActionRequest` | `amazon_application_migration_service/models/put_source_server_action_request.py` |
| `PutSourceServerActionRequestDict` | `amazon_application_migration_service/models/put_source_server_action_request.py` |
| `SourceServerActionDocument` | `amazon_application_migration_service/models/source_server_action_document.py` |
| `PutSourceServerActionErrorBody` | `amazon_application_migration_service/errors/put_source_server_action_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.operations.put_template_action

- **Route**: `POST /PutTemplateAction`
- **Auth**: `sigv4`
- **Signature**: `def put_template_action(*, body: PutTemplateActionRequest | PutTemplateActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `TemplateActionDocument`
- **Returns (raw)**: `ApiResult[TemplateActionDocument, PutTemplateActionErrorBody]`
- **Error**: `PutTemplateActionErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PutTemplateActionRequest` | `amazon_application_migration_service/models/put_template_action_request.py` |
| `PutTemplateActionRequestDict` | `amazon_application_migration_service/models/put_template_action_request.py` |
| `TemplateActionDocument` | `amazon_application_migration_service/models/template_action_document.py` |
| `PutTemplateActionErrorBody` | `amazon_application_migration_service/errors/put_template_action_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.operations.remove_source_server_action

- **Route**: `POST /RemoveSourceServerAction`
- **Auth**: `sigv4`
- **Signature**: `def remove_source_server_action(*, body: RemoveSourceServerActionRequest | RemoveSourceServerActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RemoveSourceServerActionErrorBody]`
- **Error**: `RemoveSourceServerActionErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RemoveSourceServerActionRequest` | `amazon_application_migration_service/models/remove_source_server_action_request.py` |
| `RemoveSourceServerActionRequestDict` | `amazon_application_migration_service/models/remove_source_server_action_request.py` |
| `RemoveSourceServerActionErrorBody` | `amazon_application_migration_service/errors/remove_source_server_action_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.operations.remove_template_action

- **Route**: `POST /RemoveTemplateAction`
- **Auth**: `sigv4`
- **Signature**: `def remove_template_action(*, body: RemoveTemplateActionRequest | RemoveTemplateActionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RemoveTemplateActionErrorBody]`
- **Error**: `RemoveTemplateActionErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RemoveTemplateActionRequest` | `amazon_application_migration_service/models/remove_template_action_request.py` |
| `RemoveTemplateActionRequestDict` | `amazon_application_migration_service/models/remove_template_action_request.py` |
| `RemoveTemplateActionErrorBody` | `amazon_application_migration_service/errors/remove_template_action_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.operations.resume_replication

- **Route**: `POST /ResumeReplication`
- **Auth**: `sigv4`
- **Signature**: `def resume_replication(*, body: ResumeReplicationRequest | ResumeReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SourceServer`
- **Returns (raw)**: `ApiResult[SourceServer, ResumeReplicationErrorBody]`
- **Error**: `ResumeReplicationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResumeReplicationRequest` | `amazon_application_migration_service/models/resume_replication_request.py` |
| `ResumeReplicationRequestDict` | `amazon_application_migration_service/models/resume_replication_request.py` |
| `SourceServer` | `amazon_application_migration_service/models/source_server.py` |
| `ResumeReplicationErrorBody` | `amazon_application_migration_service/errors/resume_replication_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.operations.start_export

- **Route**: `POST /StartExport`
- **Auth**: `sigv4`
- **Signature**: `def start_export(*, body: StartExportRequest | StartExportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartExportResponse`
- **Returns (raw)**: `ApiResult[StartExportResponse, StartExportErrorBody]`
- **Error**: `StartExportErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartExportRequest` | `amazon_application_migration_service/models/start_export_request.py` |
| `StartExportRequestDict` | `amazon_application_migration_service/models/start_export_request.py` |
| `StartExportResponse` | `amazon_application_migration_service/models/start_export_response.py` |
| `StartExportErrorBody` | `amazon_application_migration_service/errors/start_export_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |

### client.operations.start_import

- **Route**: `POST /StartImport`
- **Auth**: `sigv4`
- **Signature**: `def start_import(*, body: StartImportRequest | StartImportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartImportResponse`
- **Returns (raw)**: `ApiResult[StartImportResponse, StartImportErrorBody]`
- **Error**: `StartImportErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartImportRequest` | `amazon_application_migration_service/models/start_import_request.py` |
| `StartImportRequestDict` | `amazon_application_migration_service/models/start_import_request.py` |
| `StartImportResponse` | `amazon_application_migration_service/models/start_import_response.py` |
| `StartImportErrorBody` | `amazon_application_migration_service/errors/start_import_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.operations.start_replication

- **Route**: `POST /StartReplication`
- **Auth**: `sigv4`
- **Signature**: `def start_replication(*, body: StartReplicationRequest | StartReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SourceServer`
- **Returns (raw)**: `ApiResult[SourceServer, StartReplicationErrorBody]`
- **Error**: `StartReplicationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartReplicationRequest` | `amazon_application_migration_service/models/start_replication_request.py` |
| `StartReplicationRequestDict` | `amazon_application_migration_service/models/start_replication_request.py` |
| `SourceServer` | `amazon_application_migration_service/models/source_server.py` |
| `StartReplicationErrorBody` | `amazon_application_migration_service/errors/start_replication_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.operations.stop_replication

- **Route**: `POST /StopReplication`
- **Auth**: `sigv4`
- **Signature**: `def stop_replication(*, body: StopReplicationRequest | StopReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SourceServer`
- **Returns (raw)**: `ApiResult[SourceServer, StopReplicationErrorBody]`
- **Error**: `StopReplicationErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopReplicationRequest` | `amazon_application_migration_service/models/stop_replication_request.py` |
| `StopReplicationRequestDict` | `amazon_application_migration_service/models/stop_replication_request.py` |
| `SourceServer` | `amazon_application_migration_service/models/source_server.py` |
| `StopReplicationErrorBody` | `amazon_application_migration_service/errors/stop_replication_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.operations.unarchive_wave

- **Route**: `POST /UnarchiveWave`
- **Auth**: `sigv4`
- **Signature**: `def unarchive_wave(*, body: UnarchiveWaveRequest | UnarchiveWaveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Wave`
- **Returns (raw)**: `ApiResult[Wave, UnarchiveWaveErrorBody]`
- **Error**: `UnarchiveWaveErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UnarchiveWaveRequest` | `amazon_application_migration_service/models/unarchive_wave_request.py` |
| `UnarchiveWaveRequestDict` | `amazon_application_migration_service/models/unarchive_wave_request.py` |
| `Wave` | `amazon_application_migration_service/models/wave.py` |
| `UnarchiveWaveErrorBody` | `amazon_application_migration_service/errors/unarchive_wave_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ServiceQuotaExceededException` | `amazon_application_migration_service/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.operations.update_connector

- **Route**: `POST /UpdateConnector`
- **Auth**: `sigv4`
- **Signature**: `def update_connector(*, body: UpdateConnectorRequest | UpdateConnectorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Connector`
- **Returns (raw)**: `ApiResult[Connector, UpdateConnectorErrorBody]`
- **Error**: `UpdateConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateConnectorRequest` | `amazon_application_migration_service/models/update_connector_request.py` |
| `UpdateConnectorRequestDict` | `amazon_application_migration_service/models/update_connector_request.py` |
| `Connector` | `amazon_application_migration_service/models/connector.py` |
| `UpdateConnectorErrorBody` | `amazon_application_migration_service/errors/update_connector_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

### client.operations.update_source_server

- **Route**: `POST /UpdateSourceServer`
- **Auth**: `sigv4`
- **Signature**: `def update_source_server(*, body: UpdateSourceServerRequest | UpdateSourceServerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SourceServer`
- **Returns (raw)**: `ApiResult[SourceServer, UpdateSourceServerErrorBody]`
- **Error**: `UpdateSourceServerErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateSourceServerRequest` | `amazon_application_migration_service/models/update_source_server_request.py` |
| `UpdateSourceServerRequestDict` | `amazon_application_migration_service/models/update_source_server_request.py` |
| `SourceServer` | `amazon_application_migration_service/models/source_server.py` |
| `UpdateSourceServerErrorBody` | `amazon_application_migration_service/errors/update_source_server_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

### client.operations.update_source_server_replication_type

- **Route**: `POST /UpdateSourceServerReplicationType`
- **Auth**: `sigv4`
- **Signature**: `def update_source_server_replication_type(*, body: UpdateSourceServerReplicationTypeRequest | UpdateSourceServerReplicationTypeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SourceServer`
- **Returns (raw)**: `ApiResult[SourceServer, UpdateSourceServerReplicationTypeErrorBody]`
- **Error**: `UpdateSourceServerReplicationTypeErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateSourceServerReplicationTypeRequest` | `amazon_application_migration_service/models/update_source_server_replication_type_request.py` |
| `UpdateSourceServerReplicationTypeRequestDict` | `amazon_application_migration_service/models/update_source_server_replication_type_request.py` |
| `SourceServer` | `amazon_application_migration_service/models/source_server.py` |
| `UpdateSourceServerReplicationTypeErrorBody` | `amazon_application_migration_service/errors/update_source_server_replication_type_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_application_migration_service/models/conflict_exception.py` |

