from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.archive_wave_error import ArchiveWaveErrorBody, archive_wave_error_mapper
from ..errors.change_server_life_cycle_state_error import (
    ChangeServerLifeCycleStateErrorBody,
    change_server_life_cycle_state_error_mapper,
)
from ..errors.create_connector_error import CreateConnectorErrorBody, create_connector_error_mapper
from ..errors.delete_connector_error import DeleteConnectorErrorBody, delete_connector_error_mapper
from ..errors.delete_job_error import DeleteJobErrorBody, delete_job_error_mapper
from ..errors.delete_vcenter_client_error import DeleteVcenterClientErrorBody, delete_vcenter_client_error_mapper
from ..errors.disassociate_applications_error import (
    DisassociateApplicationsErrorBody,
    disassociate_applications_error_mapper,
)
from ..errors.list_connectors_error import ListConnectorsErrorBody, list_connectors_error_mapper
from ..errors.list_exports_error import ListExportsErrorBody, list_exports_error_mapper
from ..errors.list_import_errors_error import ListImportErrorsErrorBody, list_import_errors_error_mapper
from ..errors.list_imports_error import ListImportsErrorBody, list_imports_error_mapper
from ..errors.list_managed_accounts_error import ListManagedAccountsErrorBody, list_managed_accounts_error_mapper
from ..errors.pause_replication_error import PauseReplicationErrorBody, pause_replication_error_mapper
from ..errors.put_source_server_action_error import (
    PutSourceServerActionErrorBody,
    put_source_server_action_error_mapper,
)
from ..errors.put_template_action_error import PutTemplateActionErrorBody, put_template_action_error_mapper
from ..errors.remove_source_server_action_error import (
    RemoveSourceServerActionErrorBody,
    remove_source_server_action_error_mapper,
)
from ..errors.remove_template_action_error import RemoveTemplateActionErrorBody, remove_template_action_error_mapper
from ..errors.resume_replication_error import ResumeReplicationErrorBody, resume_replication_error_mapper
from ..errors.start_export_error import StartExportErrorBody, start_export_error_mapper
from ..errors.start_import_error import StartImportErrorBody, start_import_error_mapper
from ..errors.start_replication_error import StartReplicationErrorBody, start_replication_error_mapper
from ..errors.stop_replication_error import StopReplicationErrorBody, stop_replication_error_mapper
from ..errors.unarchive_wave_error import UnarchiveWaveErrorBody, unarchive_wave_error_mapper
from ..errors.update_connector_error import UpdateConnectorErrorBody, update_connector_error_mapper
from ..errors.update_source_server_error import UpdateSourceServerErrorBody, update_source_server_error_mapper
from ..errors.update_source_server_replication_type_error import (
    UpdateSourceServerReplicationTypeErrorBody,
    update_source_server_replication_type_error_mapper,
)
from ..models.archive_wave_request import ArchiveWaveRequest, ArchiveWaveRequestDict
from ..models.change_server_life_cycle_state_request import (
    ChangeServerLifeCycleStateRequest,
    ChangeServerLifeCycleStateRequestDict,
)
from ..models.connector import Connector
from ..models.create_connector_request import CreateConnectorRequest, CreateConnectorRequestDict
from ..models.delete_connector_request import DeleteConnectorRequest, DeleteConnectorRequestDict
from ..models.delete_job_request import DeleteJobRequest, DeleteJobRequestDict
from ..models.delete_vcenter_client_request import DeleteVcenterClientRequest, DeleteVcenterClientRequestDict
from ..models.disassociate_applications_request import (
    DisassociateApplicationsRequest,
    DisassociateApplicationsRequestDict,
)
from ..models.list_connectors_request import ListConnectorsRequest, ListConnectorsRequestDict
from ..models.list_connectors_response import ListConnectorsResponse
from ..models.list_exports_request import ListExportsRequest, ListExportsRequestDict
from ..models.list_exports_response import ListExportsResponse
from ..models.list_import_errors_request import ListImportErrorsRequest, ListImportErrorsRequestDict
from ..models.list_import_errors_response import ListImportErrorsResponse
from ..models.list_imports_request import ListImportsRequest, ListImportsRequestDict
from ..models.list_imports_response import ListImportsResponse
from ..models.list_managed_accounts_request import ListManagedAccountsRequest, ListManagedAccountsRequestDict
from ..models.list_managed_accounts_response import ListManagedAccountsResponse
from ..models.pause_replication_request import PauseReplicationRequest, PauseReplicationRequestDict
from ..models.put_source_server_action_request import PutSourceServerActionRequest, PutSourceServerActionRequestDict
from ..models.put_template_action_request import PutTemplateActionRequest, PutTemplateActionRequestDict
from ..models.remove_source_server_action_request import (
    RemoveSourceServerActionRequest,
    RemoveSourceServerActionRequestDict,
)
from ..models.remove_template_action_request import RemoveTemplateActionRequest, RemoveTemplateActionRequestDict
from ..models.resume_replication_request import ResumeReplicationRequest, ResumeReplicationRequestDict
from ..models.source_server import SourceServer
from ..models.source_server_action_document import SourceServerActionDocument
from ..models.start_export_request import StartExportRequest, StartExportRequestDict
from ..models.start_export_response import StartExportResponse
from ..models.start_import_request import StartImportRequest, StartImportRequestDict
from ..models.start_import_response import StartImportResponse
from ..models.start_replication_request import StartReplicationRequest, StartReplicationRequestDict
from ..models.stop_replication_request import StopReplicationRequest, StopReplicationRequestDict
from ..models.template_action_document import TemplateActionDocument
from ..models.unarchive_wave_request import UnarchiveWaveRequest, UnarchiveWaveRequestDict
from ..models.update_connector_request import UpdateConnectorRequest, UpdateConnectorRequestDict
from ..models.update_source_server_replication_type_request import (
    UpdateSourceServerReplicationTypeRequest,
    UpdateSourceServerReplicationTypeRequestDict,
)
from ..models.update_source_server_request import UpdateSourceServerRequest, UpdateSourceServerRequestDict
from ..models.wave import Wave
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def archive_wave(
        self,
        *,
        body: ArchiveWaveRequest | ArchiveWaveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Wave:
        """Archive wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException
                UninitializedAccountException ``error`` is ``UninitializedAccountException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.archive_wave(body=body, request_options=request_options))

    def change_server_life_cycle_state(
        self,
        *,
        body: ChangeServerLifeCycleStateRequest | ChangeServerLifeCycleStateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Allows the user to set the SourceServer.LifeCycle.state property for specific Source Server IDs to one of the
        following: READY_FOR_TEST or READY_FOR_CUTOVER. This command only works if the Source Server is already
        launchable (dataReplicationInfo.lagDuration is not null.)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException; ValidationException
                ``error`` is ``UninitializedAccountException | ResourceNotFoundException | ConflictException |
                RawError``."""
        return unwrap(
            self._with_raw_response.change_server_life_cycle_state(body=body, request_options=request_options)
        )

    def create_connector(
        self,
        *,
        body: CreateConnectorRequest | CreateConnectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Connector:
        """Create Connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(self._with_raw_response.create_connector(body=body, request_options=request_options))

    def delete_connector(
        self,
        *,
        body: DeleteConnectorRequest | DeleteConnectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Delete Connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.delete_connector(body=body, request_options=request_options))

    def delete_job(
        self,
        *,
        body: DeleteJobRequest | DeleteJobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a single Job by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.delete_job(body=body, request_options=request_options))

    def delete_vcenter_client(
        self,
        *,
        body: DeleteVcenterClientRequest | DeleteVcenterClientRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a given vCenter client by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.delete_vcenter_client(body=body, request_options=request_options))

    def disassociate_applications(
        self,
        *,
        body: DisassociateApplicationsRequest | DisassociateApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociate applications from wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.disassociate_applications(body=body, request_options=request_options))

    def list_connectors(
        self,
        *,
        body: ListConnectorsRequest | ListConnectorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConnectorsResponse:
        """List Connectors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(self._with_raw_response.list_connectors(body=body, request_options=request_options))

    def list_exports(
        self,
        *,
        body: ListExportsRequest | ListExportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListExportsResponse:
        """List exports.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException ``error`` is ``UninitializedAccountException | RawError``."""
        return unwrap(self._with_raw_response.list_exports(body=body, request_options=request_options))

    def list_import_errors(
        self,
        *,
        body: ListImportErrorsRequest | ListImportErrorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListImportErrorsResponse:
        """List import errors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(self._with_raw_response.list_import_errors(body=body, request_options=request_options))

    def list_imports(
        self,
        *,
        body: ListImportsRequest | ListImportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListImportsResponse:
        """List imports.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(self._with_raw_response.list_imports(body=body, request_options=request_options))

    def list_managed_accounts(
        self,
        *,
        body: ListManagedAccountsRequest | ListManagedAccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListManagedAccountsResponse:
        """List Managed Accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(self._with_raw_response.list_managed_accounts(body=body, request_options=request_options))

    def pause_replication(
        self,
        *,
        body: PauseReplicationRequest | PauseReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Pause Replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException
                UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.pause_replication(body=body, request_options=request_options))

    def put_source_server_action(
        self,
        *,
        body: PutSourceServerActionRequest | PutSourceServerActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SourceServerActionDocument:
        """Put source server post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException; ValidationException
                ``error`` is ``UninitializedAccountException | ResourceNotFoundException | ConflictException |
                RawError``."""
        return unwrap(self._with_raw_response.put_source_server_action(body=body, request_options=request_options))

    def put_template_action(
        self,
        *,
        body: PutTemplateActionRequest | PutTemplateActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TemplateActionDocument:
        """Put template post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException; ValidationException
                ``error`` is ``UninitializedAccountException | ResourceNotFoundException | ConflictException |
                RawError``."""
        return unwrap(self._with_raw_response.put_template_action(body=body, request_options=request_options))

    def remove_source_server_action(
        self,
        *,
        body: RemoveSourceServerActionRequest | RemoveSourceServerActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Remove source server post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.remove_source_server_action(body=body, request_options=request_options))

    def remove_template_action(
        self,
        *,
        body: RemoveTemplateActionRequest | RemoveTemplateActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Remove template post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.remove_template_action(body=body, request_options=request_options))

    def resume_replication(
        self,
        *,
        body: ResumeReplicationRequest | ResumeReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Resume Replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException
                UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.resume_replication(body=body, request_options=request_options))

    def start_export(
        self,
        *,
        body: StartExportRequest | StartExportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartExportResponse:
        """Start export.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceQuotaExceededException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ServiceQuotaExceededException | RawError``."""
        return unwrap(self._with_raw_response.start_export(body=body, request_options=request_options))

    def start_import(
        self,
        *,
        body: StartImportRequest | StartImportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartImportResponse:
        """Start import.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException
                UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.start_import(body=body, request_options=request_options))

    def start_replication(
        self,
        *,
        body: StartReplicationRequest | StartReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Start replication for source server irrespective of its replication type.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException
                UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.start_replication(body=body, request_options=request_options))

    def stop_replication(
        self,
        *,
        body: StopReplicationRequest | StopReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Stop Replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException
                UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.stop_replication(body=body, request_options=request_options))

    def unarchive_wave(
        self,
        *,
        body: UnarchiveWaveRequest | UnarchiveWaveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Wave:
        """Unarchive wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ServiceQuotaExceededException | ResourceNotFoundException |
                RawError``."""
        return unwrap(self._with_raw_response.unarchive_wave(body=body, request_options=request_options))

    def update_connector(
        self,
        *,
        body: UpdateConnectorRequest | UpdateConnectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Connector:
        """Update Connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.update_connector(body=body, request_options=request_options))

    def update_source_server(
        self,
        *,
        body: UpdateSourceServerRequest | UpdateSourceServerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Update Source Server.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.update_source_server(body=body, request_options=request_options))

    def update_source_server_replication_type(
        self,
        *,
        body: UpdateSourceServerReplicationTypeRequest | UpdateSourceServerReplicationTypeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Allows you to change between the AGENT_BASED replication type and the SNAPSHOT_SHIPPING replication type.
        SNAPSHOT_SHIPPING should be used for agentless replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException; ValidationException
                ``error`` is ``UninitializedAccountException | ResourceNotFoundException | ConflictException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_source_server_replication_type(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def archive_wave(
        self,
        *,
        body: ArchiveWaveRequest | ArchiveWaveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Wave:
        """Archive wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException
                UninitializedAccountException ``error`` is ``UninitializedAccountException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.archive_wave(body=body, request_options=request_options))

    async def change_server_life_cycle_state(
        self,
        *,
        body: ChangeServerLifeCycleStateRequest | ChangeServerLifeCycleStateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Allows the user to set the SourceServer.LifeCycle.state property for specific Source Server IDs to one of the
        following: READY_FOR_TEST or READY_FOR_CUTOVER. This command only works if the Source Server is already
        launchable (dataReplicationInfo.lagDuration is not null.)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException; ValidationException
                ``error`` is ``UninitializedAccountException | ResourceNotFoundException | ConflictException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.change_server_life_cycle_state(body=body, request_options=request_options)
        )

    async def create_connector(
        self,
        *,
        body: CreateConnectorRequest | CreateConnectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Connector:
        """Create Connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_connector(body=body, request_options=request_options))

    async def delete_connector(
        self,
        *,
        body: DeleteConnectorRequest | DeleteConnectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Delete Connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.delete_connector(body=body, request_options=request_options))

    async def delete_job(
        self,
        *,
        body: DeleteJobRequest | DeleteJobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a single Job by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.delete_job(body=body, request_options=request_options))

    async def delete_vcenter_client(
        self,
        *,
        body: DeleteVcenterClientRequest | DeleteVcenterClientRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a given vCenter client by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.delete_vcenter_client(body=body, request_options=request_options))

    async def disassociate_applications(
        self,
        *,
        body: DisassociateApplicationsRequest | DisassociateApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociate applications from wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_applications(body=body, request_options=request_options)
        )

    async def list_connectors(
        self,
        *,
        body: ListConnectorsRequest | ListConnectorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConnectorsResponse:
        """List Connectors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(await self._with_raw_response.list_connectors(body=body, request_options=request_options))

    async def list_exports(
        self,
        *,
        body: ListExportsRequest | ListExportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListExportsResponse:
        """List exports.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException ``error`` is ``UninitializedAccountException | RawError``."""
        return unwrap(await self._with_raw_response.list_exports(body=body, request_options=request_options))

    async def list_import_errors(
        self,
        *,
        body: ListImportErrorsRequest | ListImportErrorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListImportErrorsResponse:
        """List import errors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(await self._with_raw_response.list_import_errors(body=body, request_options=request_options))

    async def list_imports(
        self,
        *,
        body: ListImportsRequest | ListImportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListImportsResponse:
        """List imports.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(await self._with_raw_response.list_imports(body=body, request_options=request_options))

    async def list_managed_accounts(
        self,
        *,
        body: ListManagedAccountsRequest | ListManagedAccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListManagedAccountsResponse:
        """List Managed Accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(await self._with_raw_response.list_managed_accounts(body=body, request_options=request_options))

    async def pause_replication(
        self,
        *,
        body: PauseReplicationRequest | PauseReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Pause Replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException
                UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.pause_replication(body=body, request_options=request_options))

    async def put_source_server_action(
        self,
        *,
        body: PutSourceServerActionRequest | PutSourceServerActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SourceServerActionDocument:
        """Put source server post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException; ValidationException
                ``error`` is ``UninitializedAccountException | ResourceNotFoundException | ConflictException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_source_server_action(body=body, request_options=request_options)
        )

    async def put_template_action(
        self,
        *,
        body: PutTemplateActionRequest | PutTemplateActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TemplateActionDocument:
        """Put template post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException; ValidationException
                ``error`` is ``UninitializedAccountException | ResourceNotFoundException | ConflictException |
                RawError``."""
        return unwrap(await self._with_raw_response.put_template_action(body=body, request_options=request_options))

    async def remove_source_server_action(
        self,
        *,
        body: RemoveSourceServerActionRequest | RemoveSourceServerActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Remove source server post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.remove_source_server_action(body=body, request_options=request_options)
        )

    async def remove_template_action(
        self,
        *,
        body: RemoveTemplateActionRequest | RemoveTemplateActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Remove template post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.remove_template_action(body=body, request_options=request_options))

    async def resume_replication(
        self,
        *,
        body: ResumeReplicationRequest | ResumeReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Resume Replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException
                UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.resume_replication(body=body, request_options=request_options))

    async def start_export(
        self,
        *,
        body: StartExportRequest | StartExportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartExportResponse:
        """Start export.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceQuotaExceededException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ServiceQuotaExceededException | RawError``."""
        return unwrap(await self._with_raw_response.start_export(body=body, request_options=request_options))

    async def start_import(
        self,
        *,
        body: StartImportRequest | StartImportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartImportResponse:
        """Start import.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException
                UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.start_import(body=body, request_options=request_options))

    async def start_replication(
        self,
        *,
        body: StartReplicationRequest | StartReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Start replication for source server irrespective of its replication type.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException
                UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.start_replication(body=body, request_options=request_options))

    async def stop_replication(
        self,
        *,
        body: StopReplicationRequest | StopReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Stop Replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException
                UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.stop_replication(body=body, request_options=request_options))

    async def unarchive_wave(
        self,
        *,
        body: UnarchiveWaveRequest | UnarchiveWaveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Wave:
        """Unarchive wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ServiceQuotaExceededException | ResourceNotFoundException |
                RawError``."""
        return unwrap(await self._with_raw_response.unarchive_wave(body=body, request_options=request_options))

    async def update_connector(
        self,
        *,
        body: UpdateConnectorRequest | UpdateConnectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Connector:
        """Update Connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.update_connector(body=body, request_options=request_options))

    async def update_source_server(
        self,
        *,
        body: UpdateSourceServerRequest | UpdateSourceServerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Update Source Server.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.update_source_server(body=body, request_options=request_options))

    async def update_source_server_replication_type(
        self,
        *,
        body: UpdateSourceServerReplicationTypeRequest | UpdateSourceServerReplicationTypeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Allows you to change between the AGENT_BASED replication type and the SNAPSHOT_SHIPPING replication type.
        SNAPSHOT_SHIPPING should be used for agentless replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException; ValidationException
                ``error`` is ``UninitializedAccountException | ResourceNotFoundException | ConflictException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_source_server_replication_type(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def archive_wave(
        self,
        *,
        body: ArchiveWaveRequest | ArchiveWaveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Wave, ArchiveWaveErrorBody]:
        """Archive wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ArchiveWave"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ArchiveWaveRequest | ArchiveWaveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Wave],
            error_mapper=archive_wave_error_mapper,
            request_options=request_options,
        )

    def change_server_life_cycle_state(
        self,
        *,
        body: ChangeServerLifeCycleStateRequest | ChangeServerLifeCycleStateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, ChangeServerLifeCycleStateErrorBody]:
        """Allows the user to set the SourceServer.LifeCycle.state property for specific Source Server IDs to one of the
        following: READY_FOR_TEST or READY_FOR_CUTOVER. This command only works if the Source Server is already
        launchable (dataReplicationInfo.lagDuration is not null.)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ChangeServerLifeCycleState"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ChangeServerLifeCycleStateRequest | ChangeServerLifeCycleStateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SourceServer],
            error_mapper=change_server_life_cycle_state_error_mapper,
            request_options=request_options,
        )

    def create_connector(
        self,
        *,
        body: CreateConnectorRequest | CreateConnectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Connector, CreateConnectorErrorBody]:
        """Create Connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateConnector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateConnectorRequest | CreateConnectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Connector],
            error_mapper=create_connector_error_mapper,
            request_options=request_options,
        )

    def delete_connector(
        self,
        *,
        body: DeleteConnectorRequest | DeleteConnectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteConnectorErrorBody]:
        """Delete Connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteConnector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteConnectorRequest | DeleteConnectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_connector_error_mapper,
            request_options=request_options,
        )

    def delete_job(
        self,
        *,
        body: DeleteJobRequest | DeleteJobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteJobErrorBody]:
        """Deletes a single Job by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteJob"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteJobRequest | DeleteJobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_job_error_mapper,
            request_options=request_options,
        )

    def delete_vcenter_client(
        self,
        *,
        body: DeleteVcenterClientRequest | DeleteVcenterClientRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteVcenterClientErrorBody]:
        """Deletes a given vCenter client by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteVcenterClient"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteVcenterClientRequest | DeleteVcenterClientRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_vcenter_client_error_mapper,
            request_options=request_options,
        )

    def disassociate_applications(
        self,
        *,
        body: DisassociateApplicationsRequest | DisassociateApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateApplicationsErrorBody]:
        """Disassociate applications from wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DisassociateApplications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisassociateApplicationsRequest | DisassociateApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_applications_error_mapper,
            request_options=request_options,
        )

    def list_connectors(
        self,
        *,
        body: ListConnectorsRequest | ListConnectorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorsResponse, ListConnectorsErrorBody]:
        """List Connectors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListConnectors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListConnectorsRequest | ListConnectorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConnectorsResponse],
            error_mapper=list_connectors_error_mapper,
            request_options=request_options,
        )

    def list_exports(
        self,
        *,
        body: ListExportsRequest | ListExportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExportsResponse, ListExportsErrorBody]:
        """List exports.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListExports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListExportsRequest | ListExportsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListExportsResponse],
            error_mapper=list_exports_error_mapper,
            request_options=request_options,
        )

    def list_import_errors(
        self,
        *,
        body: ListImportErrorsRequest | ListImportErrorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImportErrorsResponse, ListImportErrorsErrorBody]:
        """List import errors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImportErrors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImportErrorsRequest | ListImportErrorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListImportErrorsResponse],
            error_mapper=list_import_errors_error_mapper,
            request_options=request_options,
        )

    def list_imports(
        self,
        *,
        body: ListImportsRequest | ListImportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImportsResponse, ListImportsErrorBody]:
        """List imports.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImportsRequest | ListImportsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListImportsResponse],
            error_mapper=list_imports_error_mapper,
            request_options=request_options,
        )

    def list_managed_accounts(
        self,
        *,
        body: ListManagedAccountsRequest | ListManagedAccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListManagedAccountsResponse, ListManagedAccountsErrorBody]:
        """List Managed Accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListManagedAccounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListManagedAccountsRequest | ListManagedAccountsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListManagedAccountsResponse],
            error_mapper=list_managed_accounts_error_mapper,
            request_options=request_options,
        )

    def pause_replication(
        self,
        *,
        body: PauseReplicationRequest | PauseReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, PauseReplicationErrorBody]:
        """Pause Replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/PauseReplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PauseReplicationRequest | PauseReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SourceServer],
            error_mapper=pause_replication_error_mapper,
            request_options=request_options,
        )

    def put_source_server_action(
        self,
        *,
        body: PutSourceServerActionRequest | PutSourceServerActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServerActionDocument, PutSourceServerActionErrorBody]:
        """Put source server post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/PutSourceServerAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutSourceServerActionRequest | PutSourceServerActionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SourceServerActionDocument],
            error_mapper=put_source_server_action_error_mapper,
            request_options=request_options,
        )

    def put_template_action(
        self,
        *,
        body: PutTemplateActionRequest | PutTemplateActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TemplateActionDocument, PutTemplateActionErrorBody]:
        """Put template post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/PutTemplateAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutTemplateActionRequest | PutTemplateActionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TemplateActionDocument],
            error_mapper=put_template_action_error_mapper,
            request_options=request_options,
        )

    def remove_source_server_action(
        self,
        *,
        body: RemoveSourceServerActionRequest | RemoveSourceServerActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveSourceServerActionErrorBody]:
        """Remove source server post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/RemoveSourceServerAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RemoveSourceServerActionRequest | RemoveSourceServerActionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=remove_source_server_action_error_mapper,
            request_options=request_options,
        )

    def remove_template_action(
        self,
        *,
        body: RemoveTemplateActionRequest | RemoveTemplateActionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveTemplateActionErrorBody]:
        """Remove template post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/RemoveTemplateAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RemoveTemplateActionRequest | RemoveTemplateActionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=remove_template_action_error_mapper,
            request_options=request_options,
        )

    def resume_replication(
        self,
        *,
        body: ResumeReplicationRequest | ResumeReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, ResumeReplicationErrorBody]:
        """Resume Replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ResumeReplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResumeReplicationRequest | ResumeReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SourceServer],
            error_mapper=resume_replication_error_mapper,
            request_options=request_options,
        )

    def start_export(
        self,
        *,
        body: StartExportRequest | StartExportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartExportResponse, StartExportErrorBody]:
        """Start export.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StartExport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartExportRequest | StartExportRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartExportResponse],
            error_mapper=start_export_error_mapper,
            request_options=request_options,
        )

    def start_import(
        self,
        *,
        body: StartImportRequest | StartImportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartImportResponse, StartImportErrorBody]:
        """Start import.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StartImport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartImportRequest | StartImportRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartImportResponse],
            error_mapper=start_import_error_mapper,
            request_options=request_options,
        )

    def start_replication(
        self,
        *,
        body: StartReplicationRequest | StartReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, StartReplicationErrorBody]:
        """Start replication for source server irrespective of its replication type.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StartReplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartReplicationRequest | StartReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SourceServer],
            error_mapper=start_replication_error_mapper,
            request_options=request_options,
        )

    def stop_replication(
        self,
        *,
        body: StopReplicationRequest | StopReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, StopReplicationErrorBody]:
        """Stop Replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StopReplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StopReplicationRequest | StopReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SourceServer],
            error_mapper=stop_replication_error_mapper,
            request_options=request_options,
        )

    def unarchive_wave(
        self,
        *,
        body: UnarchiveWaveRequest | UnarchiveWaveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Wave, UnarchiveWaveErrorBody]:
        """Unarchive wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UnarchiveWave"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UnarchiveWaveRequest | UnarchiveWaveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Wave],
            error_mapper=unarchive_wave_error_mapper,
            request_options=request_options,
        )

    def update_connector(
        self,
        *,
        body: UpdateConnectorRequest | UpdateConnectorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Connector, UpdateConnectorErrorBody]:
        """Update Connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateConnector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateConnectorRequest | UpdateConnectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Connector],
            error_mapper=update_connector_error_mapper,
            request_options=request_options,
        )

    def update_source_server(
        self,
        *,
        body: UpdateSourceServerRequest | UpdateSourceServerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, UpdateSourceServerErrorBody]:
        """Update Source Server.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateSourceServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateSourceServerRequest | UpdateSourceServerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SourceServer],
            error_mapper=update_source_server_error_mapper,
            request_options=request_options,
        )

    def update_source_server_replication_type(
        self,
        *,
        body: UpdateSourceServerReplicationTypeRequest | UpdateSourceServerReplicationTypeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, UpdateSourceServerReplicationTypeErrorBody]:
        """Allows you to change between the AGENT_BASED replication type and the SNAPSHOT_SHIPPING replication type.
        SNAPSHOT_SHIPPING should be used for agentless replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateSourceServerReplicationType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateSourceServerReplicationTypeRequest | UpdateSourceServerReplicationTypeRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SourceServer],
            error_mapper=update_source_server_replication_type_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def archive_wave(
        self,
        *,
        body: ArchiveWaveRequest | ArchiveWaveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Wave, ArchiveWaveErrorBody]:
        """Archive wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ArchiveWave"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ArchiveWaveRequest | ArchiveWaveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Wave],
            error_mapper=archive_wave_error_mapper,
            request_options=request_options,
        )

    async def change_server_life_cycle_state(
        self,
        *,
        body: ChangeServerLifeCycleStateRequest | ChangeServerLifeCycleStateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, ChangeServerLifeCycleStateErrorBody]:
        """Allows the user to set the SourceServer.LifeCycle.state property for specific Source Server IDs to one of the
        following: READY_FOR_TEST or READY_FOR_CUTOVER. This command only works if the Source Server is already
        launchable (dataReplicationInfo.lagDuration is not null.)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ChangeServerLifeCycleState"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ChangeServerLifeCycleStateRequest | ChangeServerLifeCycleStateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SourceServer],
            error_mapper=change_server_life_cycle_state_error_mapper,
            request_options=request_options,
        )

    async def create_connector(
        self,
        *,
        body: CreateConnectorRequest | CreateConnectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Connector, CreateConnectorErrorBody]:
        """Create Connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateConnector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateConnectorRequest | CreateConnectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Connector],
            error_mapper=create_connector_error_mapper,
            request_options=request_options,
        )

    async def delete_connector(
        self,
        *,
        body: DeleteConnectorRequest | DeleteConnectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteConnectorErrorBody]:
        """Delete Connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteConnector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteConnectorRequest | DeleteConnectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_connector_error_mapper,
            request_options=request_options,
        )

    async def delete_job(
        self,
        *,
        body: DeleteJobRequest | DeleteJobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteJobErrorBody]:
        """Deletes a single Job by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteJob"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteJobRequest | DeleteJobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_job_error_mapper,
            request_options=request_options,
        )

    async def delete_vcenter_client(
        self,
        *,
        body: DeleteVcenterClientRequest | DeleteVcenterClientRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteVcenterClientErrorBody]:
        """Deletes a given vCenter client by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteVcenterClient"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteVcenterClientRequest | DeleteVcenterClientRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_vcenter_client_error_mapper,
            request_options=request_options,
        )

    async def disassociate_applications(
        self,
        *,
        body: DisassociateApplicationsRequest | DisassociateApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateApplicationsErrorBody]:
        """Disassociate applications from wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DisassociateApplications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisassociateApplicationsRequest | DisassociateApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_applications_error_mapper,
            request_options=request_options,
        )

    async def list_connectors(
        self,
        *,
        body: ListConnectorsRequest | ListConnectorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorsResponse, ListConnectorsErrorBody]:
        """List Connectors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListConnectors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListConnectorsRequest | ListConnectorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConnectorsResponse],
            error_mapper=list_connectors_error_mapper,
            request_options=request_options,
        )

    async def list_exports(
        self,
        *,
        body: ListExportsRequest | ListExportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExportsResponse, ListExportsErrorBody]:
        """List exports.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListExports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListExportsRequest | ListExportsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListExportsResponse],
            error_mapper=list_exports_error_mapper,
            request_options=request_options,
        )

    async def list_import_errors(
        self,
        *,
        body: ListImportErrorsRequest | ListImportErrorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImportErrorsResponse, ListImportErrorsErrorBody]:
        """List import errors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImportErrors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImportErrorsRequest | ListImportErrorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListImportErrorsResponse],
            error_mapper=list_import_errors_error_mapper,
            request_options=request_options,
        )

    async def list_imports(
        self,
        *,
        body: ListImportsRequest | ListImportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImportsResponse, ListImportsErrorBody]:
        """List imports.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImportsRequest | ListImportsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListImportsResponse],
            error_mapper=list_imports_error_mapper,
            request_options=request_options,
        )

    async def list_managed_accounts(
        self,
        *,
        body: ListManagedAccountsRequest | ListManagedAccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListManagedAccountsResponse, ListManagedAccountsErrorBody]:
        """List Managed Accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListManagedAccounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListManagedAccountsRequest | ListManagedAccountsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListManagedAccountsResponse],
            error_mapper=list_managed_accounts_error_mapper,
            request_options=request_options,
        )

    async def pause_replication(
        self,
        *,
        body: PauseReplicationRequest | PauseReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, PauseReplicationErrorBody]:
        """Pause Replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/PauseReplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PauseReplicationRequest | PauseReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SourceServer],
            error_mapper=pause_replication_error_mapper,
            request_options=request_options,
        )

    async def put_source_server_action(
        self,
        *,
        body: PutSourceServerActionRequest | PutSourceServerActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServerActionDocument, PutSourceServerActionErrorBody]:
        """Put source server post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/PutSourceServerAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutSourceServerActionRequest | PutSourceServerActionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SourceServerActionDocument],
            error_mapper=put_source_server_action_error_mapper,
            request_options=request_options,
        )

    async def put_template_action(
        self,
        *,
        body: PutTemplateActionRequest | PutTemplateActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TemplateActionDocument, PutTemplateActionErrorBody]:
        """Put template post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/PutTemplateAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutTemplateActionRequest | PutTemplateActionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TemplateActionDocument],
            error_mapper=put_template_action_error_mapper,
            request_options=request_options,
        )

    async def remove_source_server_action(
        self,
        *,
        body: RemoveSourceServerActionRequest | RemoveSourceServerActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveSourceServerActionErrorBody]:
        """Remove source server post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/RemoveSourceServerAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RemoveSourceServerActionRequest | RemoveSourceServerActionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=remove_source_server_action_error_mapper,
            request_options=request_options,
        )

    async def remove_template_action(
        self,
        *,
        body: RemoveTemplateActionRequest | RemoveTemplateActionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveTemplateActionErrorBody]:
        """Remove template post migration custom action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/RemoveTemplateAction"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RemoveTemplateActionRequest | RemoveTemplateActionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=remove_template_action_error_mapper,
            request_options=request_options,
        )

    async def resume_replication(
        self,
        *,
        body: ResumeReplicationRequest | ResumeReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, ResumeReplicationErrorBody]:
        """Resume Replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ResumeReplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResumeReplicationRequest | ResumeReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SourceServer],
            error_mapper=resume_replication_error_mapper,
            request_options=request_options,
        )

    async def start_export(
        self,
        *,
        body: StartExportRequest | StartExportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartExportResponse, StartExportErrorBody]:
        """Start export.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StartExport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartExportRequest | StartExportRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartExportResponse],
            error_mapper=start_export_error_mapper,
            request_options=request_options,
        )

    async def start_import(
        self,
        *,
        body: StartImportRequest | StartImportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartImportResponse, StartImportErrorBody]:
        """Start import.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StartImport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartImportRequest | StartImportRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartImportResponse],
            error_mapper=start_import_error_mapper,
            request_options=request_options,
        )

    async def start_replication(
        self,
        *,
        body: StartReplicationRequest | StartReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, StartReplicationErrorBody]:
        """Start replication for source server irrespective of its replication type.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StartReplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartReplicationRequest | StartReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SourceServer],
            error_mapper=start_replication_error_mapper,
            request_options=request_options,
        )

    async def stop_replication(
        self,
        *,
        body: StopReplicationRequest | StopReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, StopReplicationErrorBody]:
        """Stop Replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StopReplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StopReplicationRequest | StopReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SourceServer],
            error_mapper=stop_replication_error_mapper,
            request_options=request_options,
        )

    async def unarchive_wave(
        self,
        *,
        body: UnarchiveWaveRequest | UnarchiveWaveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Wave, UnarchiveWaveErrorBody]:
        """Unarchive wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UnarchiveWave"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UnarchiveWaveRequest | UnarchiveWaveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Wave],
            error_mapper=unarchive_wave_error_mapper,
            request_options=request_options,
        )

    async def update_connector(
        self,
        *,
        body: UpdateConnectorRequest | UpdateConnectorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Connector, UpdateConnectorErrorBody]:
        """Update Connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateConnector"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateConnectorRequest | UpdateConnectorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Connector],
            error_mapper=update_connector_error_mapper,
            request_options=request_options,
        )

    async def update_source_server(
        self,
        *,
        body: UpdateSourceServerRequest | UpdateSourceServerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, UpdateSourceServerErrorBody]:
        """Update Source Server.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateSourceServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateSourceServerRequest | UpdateSourceServerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SourceServer],
            error_mapper=update_source_server_error_mapper,
            request_options=request_options,
        )

    async def update_source_server_replication_type(
        self,
        *,
        body: UpdateSourceServerReplicationTypeRequest | UpdateSourceServerReplicationTypeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, UpdateSourceServerReplicationTypeErrorBody]:
        """Allows you to change between the AGENT_BASED replication type and the SNAPSHOT_SHIPPING replication type.
        SNAPSHOT_SHIPPING should be used for agentless replication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateSourceServerReplicationType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateSourceServerReplicationTypeRequest | UpdateSourceServerReplicationTypeRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SourceServer],
            error_mapper=update_source_server_replication_type_error_mapper,
            request_options=request_options,
        )
