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
from ..errors.archive_application_error import ArchiveApplicationErrorBody, archive_application_error_mapper
from ..errors.associate_source_servers_error import (
    AssociateSourceServersErrorBody,
    associate_source_servers_error_mapper,
)
from ..errors.create_application_error import CreateApplicationErrorBody, create_application_error_mapper
from ..errors.delete_application_error import DeleteApplicationErrorBody, delete_application_error_mapper
from ..errors.disassociate_source_servers_error import (
    DisassociateSourceServersErrorBody,
    disassociate_source_servers_error_mapper,
)
from ..errors.list_applications_error import ListApplicationsErrorBody, list_applications_error_mapper
from ..errors.unarchive_application_error import UnarchiveApplicationErrorBody, unarchive_application_error_mapper
from ..errors.update_application_error import UpdateApplicationErrorBody, update_application_error_mapper
from ..models.application import Application
from ..models.archive_application_request import ArchiveApplicationRequest, ArchiveApplicationRequestDict
from ..models.associate_source_servers_request import AssociateSourceServersRequest, AssociateSourceServersRequestDict
from ..models.create_application_request import CreateApplicationRequest, CreateApplicationRequestDict
from ..models.delete_application_request import DeleteApplicationRequest, DeleteApplicationRequestDict
from ..models.disassociate_source_servers_request import (
    DisassociateSourceServersRequest,
    DisassociateSourceServersRequestDict,
)
from ..models.list_applications_request import ListApplicationsRequest, ListApplicationsRequestDict
from ..models.list_applications_response import ListApplicationsResponse
from ..models.unarchive_application_request import UnarchiveApplicationRequest, UnarchiveApplicationRequestDict
from ..models.update_application_request import UpdateApplicationRequest, UpdateApplicationRequestDict
from ..server.server import Server


class Applications:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationsWithRawResponse(client, server, auth)

    def archive_application(
        self,
        *,
        body: ArchiveApplicationRequest | ArchiveApplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Application:
        """Archive application.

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
        return unwrap(self._with_raw_response.archive_application(body=body, request_options=request_options))

    def associate_source_servers(
        self,
        *,
        body: AssociateSourceServersRequest | AssociateSourceServersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate source servers to application.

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
        return unwrap(self._with_raw_response.associate_source_servers(body=body, request_options=request_options))

    def create_application(
        self,
        *,
        body: CreateApplicationRequest | CreateApplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Application:
        """Create application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ServiceQuotaExceededException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ServiceQuotaExceededException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.create_application(body=body, request_options=request_options))

    def delete_application(
        self,
        *,
        body: DeleteApplicationRequest | DeleteApplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Delete application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.delete_application(body=body, request_options=request_options))

    def disassociate_source_servers(
        self,
        *,
        body: DisassociateSourceServersRequest | DisassociateSourceServersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociate source servers from application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.disassociate_source_servers(body=body, request_options=request_options))

    def list_applications(
        self,
        *,
        body: ListApplicationsRequest | ListApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListApplicationsResponse:
        """Retrieves all applications or multiple applications by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException ``error`` is ``UninitializedAccountException | RawError``."""
        return unwrap(self._with_raw_response.list_applications(body=body, request_options=request_options))

    def unarchive_application(
        self,
        *,
        body: UnarchiveApplicationRequest | UnarchiveApplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Application:
        """Unarchive application.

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
        return unwrap(self._with_raw_response.unarchive_application(body=body, request_options=request_options))

    def update_application(
        self,
        *,
        body: UpdateApplicationRequest | UpdateApplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Application:
        """Update application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.update_application(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ApplicationsWithRawResponse:
        return self._with_raw_response


class AsyncApplications:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationsWithRawResponse(client, server, auth)

    async def archive_application(
        self,
        *,
        body: ArchiveApplicationRequest | ArchiveApplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Application:
        """Archive application.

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
        return unwrap(await self._with_raw_response.archive_application(body=body, request_options=request_options))

    async def associate_source_servers(
        self,
        *,
        body: AssociateSourceServersRequest | AssociateSourceServersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate source servers to application.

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
        return unwrap(
            await self._with_raw_response.associate_source_servers(body=body, request_options=request_options)
        )

    async def create_application(
        self,
        *,
        body: CreateApplicationRequest | CreateApplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Application:
        """Create application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ServiceQuotaExceededException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ServiceQuotaExceededException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.create_application(body=body, request_options=request_options))

    async def delete_application(
        self,
        *,
        body: DeleteApplicationRequest | DeleteApplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Delete application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.delete_application(body=body, request_options=request_options))

    async def disassociate_source_servers(
        self,
        *,
        body: DisassociateSourceServersRequest | DisassociateSourceServersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociate source servers from application.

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
            await self._with_raw_response.disassociate_source_servers(body=body, request_options=request_options)
        )

    async def list_applications(
        self,
        *,
        body: ListApplicationsRequest | ListApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListApplicationsResponse:
        """Retrieves all applications or multiple applications by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException ``error`` is ``UninitializedAccountException | RawError``."""
        return unwrap(await self._with_raw_response.list_applications(body=body, request_options=request_options))

    async def unarchive_application(
        self,
        *,
        body: UnarchiveApplicationRequest | UnarchiveApplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Application:
        """Unarchive application.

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
        return unwrap(await self._with_raw_response.unarchive_application(body=body, request_options=request_options))

    async def update_application(
        self,
        *,
        body: UpdateApplicationRequest | UpdateApplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Application:
        """Update application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.update_application(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncApplicationsWithRawResponse:
        return self._with_raw_response


class ApplicationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def archive_application(
        self,
        *,
        body: ArchiveApplicationRequest | ArchiveApplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Application, ArchiveApplicationErrorBody]:
        """Archive application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ArchiveApplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ArchiveApplicationRequest | ArchiveApplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Application],
            error_mapper=archive_application_error_mapper,
            request_options=request_options,
        )

    def associate_source_servers(
        self,
        *,
        body: AssociateSourceServersRequest | AssociateSourceServersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateSourceServersErrorBody]:
        """Associate source servers to application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/AssociateSourceServers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssociateSourceServersRequest | AssociateSourceServersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_source_servers_error_mapper,
            request_options=request_options,
        )

    def create_application(
        self,
        *,
        body: CreateApplicationRequest | CreateApplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Application, CreateApplicationErrorBody]:
        """Create application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateApplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateApplicationRequest | CreateApplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Application],
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    def delete_application(
        self,
        *,
        body: DeleteApplicationRequest | DeleteApplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteApplicationErrorBody]:
        """Delete application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteApplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteApplicationRequest | DeleteApplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    def disassociate_source_servers(
        self,
        *,
        body: DisassociateSourceServersRequest | DisassociateSourceServersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateSourceServersErrorBody]:
        """Disassociate source servers from application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DisassociateSourceServers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisassociateSourceServersRequest | DisassociateSourceServersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_source_servers_error_mapper,
            request_options=request_options,
        )

    def list_applications(
        self,
        *,
        body: ListApplicationsRequest | ListApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]:
        """Retrieves all applications or multiple applications by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListApplications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListApplicationsRequest | ListApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListApplicationsResponse],
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    def unarchive_application(
        self,
        *,
        body: UnarchiveApplicationRequest | UnarchiveApplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Application, UnarchiveApplicationErrorBody]:
        """Unarchive application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UnarchiveApplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UnarchiveApplicationRequest | UnarchiveApplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Application],
            error_mapper=unarchive_application_error_mapper,
            request_options=request_options,
        )

    def update_application(
        self,
        *,
        body: UpdateApplicationRequest | UpdateApplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Application, UpdateApplicationErrorBody]:
        """Update application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateApplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateApplicationRequest | UpdateApplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Application],
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def archive_application(
        self,
        *,
        body: ArchiveApplicationRequest | ArchiveApplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Application, ArchiveApplicationErrorBody]:
        """Archive application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ArchiveApplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ArchiveApplicationRequest | ArchiveApplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Application],
            error_mapper=archive_application_error_mapper,
            request_options=request_options,
        )

    async def associate_source_servers(
        self,
        *,
        body: AssociateSourceServersRequest | AssociateSourceServersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateSourceServersErrorBody]:
        """Associate source servers to application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/AssociateSourceServers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssociateSourceServersRequest | AssociateSourceServersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_source_servers_error_mapper,
            request_options=request_options,
        )

    async def create_application(
        self,
        *,
        body: CreateApplicationRequest | CreateApplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Application, CreateApplicationErrorBody]:
        """Create application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateApplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateApplicationRequest | CreateApplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Application],
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    async def delete_application(
        self,
        *,
        body: DeleteApplicationRequest | DeleteApplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteApplicationErrorBody]:
        """Delete application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteApplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteApplicationRequest | DeleteApplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    async def disassociate_source_servers(
        self,
        *,
        body: DisassociateSourceServersRequest | DisassociateSourceServersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateSourceServersErrorBody]:
        """Disassociate source servers from application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DisassociateSourceServers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisassociateSourceServersRequest | DisassociateSourceServersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_source_servers_error_mapper,
            request_options=request_options,
        )

    async def list_applications(
        self,
        *,
        body: ListApplicationsRequest | ListApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]:
        """Retrieves all applications or multiple applications by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListApplications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListApplicationsRequest | ListApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListApplicationsResponse],
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    async def unarchive_application(
        self,
        *,
        body: UnarchiveApplicationRequest | UnarchiveApplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Application, UnarchiveApplicationErrorBody]:
        """Unarchive application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UnarchiveApplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UnarchiveApplicationRequest | UnarchiveApplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Application],
            error_mapper=unarchive_application_error_mapper,
            request_options=request_options,
        )

    async def update_application(
        self,
        *,
        body: UpdateApplicationRequest | UpdateApplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Application, UpdateApplicationErrorBody]:
        """Update application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateApplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateApplicationRequest | UpdateApplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Application],
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )
