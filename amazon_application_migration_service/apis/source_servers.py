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
from ..errors.delete_source_server_error import DeleteSourceServerErrorBody, delete_source_server_error_mapper
from ..errors.describe_source_servers_error import DescribeSourceServersErrorBody, describe_source_servers_error_mapper
from ..errors.disconnect_from_service_error import DisconnectFromServiceErrorBody, disconnect_from_service_error_mapper
from ..errors.initialize_service_error import InitializeServiceErrorBody, initialize_service_error_mapper
from ..errors.mark_as_archived_error import MarkAsArchivedErrorBody, mark_as_archived_error_mapper
from ..models.delete_source_server_request import DeleteSourceServerRequest, DeleteSourceServerRequestDict
from ..models.describe_source_servers_request import DescribeSourceServersRequest, DescribeSourceServersRequestDict
from ..models.describe_source_servers_response import DescribeSourceServersResponse
from ..models.disconnect_from_service_request import DisconnectFromServiceRequest, DisconnectFromServiceRequestDict
from ..models.mark_as_archived_request import MarkAsArchivedRequest, MarkAsArchivedRequestDict
from ..models.source_server import SourceServer
from ..server.server import Server


class SourceServers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SourceServersWithRawResponse(client, server, auth)

    def delete_source_server(
        self,
        *,
        body: DeleteSourceServerRequest | DeleteSourceServerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a single source server by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.delete_source_server(body=body, request_options=request_options))

    def describe_source_servers(
        self,
        *,
        body: DescribeSourceServersRequest | DescribeSourceServersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeSourceServersResponse:
        """Retrieves all SourceServers or multiple SourceServers by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_source_servers(body=body, request_options=request_options))

    def disconnect_from_service(
        self,
        *,
        body: DisconnectFromServiceRequest | DisconnectFromServiceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Disconnects specific Source Servers from Application Migration Service. Data replication is stopped
        immediately. All AWS resources created by Application Migration Service for enabling the replication of these
        source servers will be terminated / deleted within 90 minutes. Launched Test or Cutover instances will NOT be
        terminated. If the agent on the source server has not been prevented from communicating with Application
        Migration Service, then it will receive a command to uninstall itself (within approximately 10 minutes). The
        following properties of the SourceServer will be changed immediately: dataReplicationInfo.dataReplicationState
        will be set to DISCONNECTED; The totalStorageBytes property for each of dataReplicationInfo.replicatedDisks will
        be set to zero; dataReplicationInfo.lagDuration and dataReplicationInfo.etaDateTime will be nullified.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.disconnect_from_service(body=body, request_options=request_options))

    def initialize_service(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Initialize Application Migration Service.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(self._with_raw_response.initialize_service(request_options=request_options))

    def mark_as_archived(
        self,
        *,
        body: MarkAsArchivedRequest | MarkAsArchivedRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Archives specific Source Servers by setting the SourceServer.isArchived property to true for specified
        SourceServers by ID. This command only works for SourceServers with a lifecycle state that equals DISCONNECTED
        or CUTOVER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.mark_as_archived(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SourceServersWithRawResponse:
        return self._with_raw_response


class AsyncSourceServers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSourceServersWithRawResponse(client, server, auth)

    async def delete_source_server(
        self,
        *,
        body: DeleteSourceServerRequest | DeleteSourceServerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a single source server by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.delete_source_server(body=body, request_options=request_options))

    async def describe_source_servers(
        self,
        *,
        body: DescribeSourceServersRequest | DescribeSourceServersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeSourceServersResponse:
        """Retrieves all SourceServers or multiple SourceServers by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(await self._with_raw_response.describe_source_servers(body=body, request_options=request_options))

    async def disconnect_from_service(
        self,
        *,
        body: DisconnectFromServiceRequest | DisconnectFromServiceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Disconnects specific Source Servers from Application Migration Service. Data replication is stopped
        immediately. All AWS resources created by Application Migration Service for enabling the replication of these
        source servers will be terminated / deleted within 90 minutes. Launched Test or Cutover instances will NOT be
        terminated. If the agent on the source server has not been prevented from communicating with Application
        Migration Service, then it will receive a command to uninstall itself (within approximately 10 minutes). The
        following properties of the SourceServer will be changed immediately: dataReplicationInfo.dataReplicationState
        will be set to DISCONNECTED; The totalStorageBytes property for each of dataReplicationInfo.replicatedDisks will
        be set to zero; dataReplicationInfo.lagDuration and dataReplicationInfo.etaDateTime will be nullified.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.disconnect_from_service(body=body, request_options=request_options))

    async def initialize_service(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Initialize Application Migration Service.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(await self._with_raw_response.initialize_service(request_options=request_options))

    async def mark_as_archived(
        self,
        *,
        body: MarkAsArchivedRequest | MarkAsArchivedRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Archives specific Source Servers by setting the SourceServer.isArchived property to true for specified
        SourceServers by ID. This command only works for SourceServers with a lifecycle state that equals DISCONNECTED
        or CUTOVER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.mark_as_archived(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSourceServersWithRawResponse:
        return self._with_raw_response


class SourceServersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_source_server(
        self,
        *,
        body: DeleteSourceServerRequest | DeleteSourceServerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteSourceServerErrorBody]:
        """Deletes a single source server by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteSourceServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteSourceServerRequest | DeleteSourceServerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_source_server_error_mapper,
            request_options=request_options,
        )

    def describe_source_servers(
        self,
        *,
        body: DescribeSourceServersRequest | DescribeSourceServersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeSourceServersResponse, DescribeSourceServersErrorBody]:
        """Retrieves all SourceServers or multiple SourceServers by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DescribeSourceServers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeSourceServersRequest | DescribeSourceServersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeSourceServersResponse],
            error_mapper=describe_source_servers_error_mapper,
            request_options=request_options,
        )

    def disconnect_from_service(
        self,
        *,
        body: DisconnectFromServiceRequest | DisconnectFromServiceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, DisconnectFromServiceErrorBody]:
        """Disconnects specific Source Servers from Application Migration Service. Data replication is stopped
        immediately. All AWS resources created by Application Migration Service for enabling the replication of these
        source servers will be terminated / deleted within 90 minutes. Launched Test or Cutover instances will NOT be
        terminated. If the agent on the source server has not been prevented from communicating with Application
        Migration Service, then it will receive a command to uninstall itself (within approximately 10 minutes). The
        following properties of the SourceServer will be changed immediately: dataReplicationInfo.dataReplicationState
        will be set to DISCONNECTED; The totalStorageBytes property for each of dataReplicationInfo.replicatedDisks will
        be set to zero; dataReplicationInfo.lagDuration and dataReplicationInfo.etaDateTime will be nullified.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DisconnectFromService"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisconnectFromServiceRequest | DisconnectFromServiceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SourceServer],
            error_mapper=disconnect_from_service_error_mapper,
            request_options=request_options,
        )

    def initialize_service(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], InitializeServiceErrorBody]:
        """Initialize Application Migration Service.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/InitializeService"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=initialize_service_error_mapper,
            request_options=request_options,
        )

    def mark_as_archived(
        self,
        *,
        body: MarkAsArchivedRequest | MarkAsArchivedRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, MarkAsArchivedErrorBody]:
        """Archives specific Source Servers by setting the SourceServer.isArchived property to true for specified
        SourceServers by ID. This command only works for SourceServers with a lifecycle state that equals DISCONNECTED
        or CUTOVER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/MarkAsArchived"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MarkAsArchivedRequest | MarkAsArchivedRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SourceServer],
            error_mapper=mark_as_archived_error_mapper,
            request_options=request_options,
        )


class AsyncSourceServersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_source_server(
        self,
        *,
        body: DeleteSourceServerRequest | DeleteSourceServerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteSourceServerErrorBody]:
        """Deletes a single source server by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteSourceServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteSourceServerRequest | DeleteSourceServerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_source_server_error_mapper,
            request_options=request_options,
        )

    async def describe_source_servers(
        self,
        *,
        body: DescribeSourceServersRequest | DescribeSourceServersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeSourceServersResponse, DescribeSourceServersErrorBody]:
        """Retrieves all SourceServers or multiple SourceServers by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DescribeSourceServers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeSourceServersRequest | DescribeSourceServersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeSourceServersResponse],
            error_mapper=describe_source_servers_error_mapper,
            request_options=request_options,
        )

    async def disconnect_from_service(
        self,
        *,
        body: DisconnectFromServiceRequest | DisconnectFromServiceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, DisconnectFromServiceErrorBody]:
        """Disconnects specific Source Servers from Application Migration Service. Data replication is stopped
        immediately. All AWS resources created by Application Migration Service for enabling the replication of these
        source servers will be terminated / deleted within 90 minutes. Launched Test or Cutover instances will NOT be
        terminated. If the agent on the source server has not been prevented from communicating with Application
        Migration Service, then it will receive a command to uninstall itself (within approximately 10 minutes). The
        following properties of the SourceServer will be changed immediately: dataReplicationInfo.dataReplicationState
        will be set to DISCONNECTED; The totalStorageBytes property for each of dataReplicationInfo.replicatedDisks will
        be set to zero; dataReplicationInfo.lagDuration and dataReplicationInfo.etaDateTime will be nullified.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DisconnectFromService"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisconnectFromServiceRequest | DisconnectFromServiceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SourceServer],
            error_mapper=disconnect_from_service_error_mapper,
            request_options=request_options,
        )

    async def initialize_service(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], InitializeServiceErrorBody]:
        """Initialize Application Migration Service.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/InitializeService"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=initialize_service_error_mapper,
            request_options=request_options,
        )

    async def mark_as_archived(
        self,
        *,
        body: MarkAsArchivedRequest | MarkAsArchivedRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, MarkAsArchivedErrorBody]:
        """Archives specific Source Servers by setting the SourceServer.isArchived property to true for specified
        SourceServers by ID. This command only works for SourceServers with a lifecycle state that equals DISCONNECTED
        or CUTOVER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/MarkAsArchived"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MarkAsArchivedRequest | MarkAsArchivedRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SourceServer],
            error_mapper=mark_as_archived_error_mapper,
            request_options=request_options,
        )
