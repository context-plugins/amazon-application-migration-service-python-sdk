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
from ..errors.associate_applications_error import AssociateApplicationsErrorBody, associate_applications_error_mapper
from ..errors.create_wave_error import CreateWaveErrorBody, create_wave_error_mapper
from ..errors.delete_wave_error import DeleteWaveErrorBody, delete_wave_error_mapper
from ..errors.list_waves_error import ListWavesErrorBody, list_waves_error_mapper
from ..errors.update_wave_error import UpdateWaveErrorBody, update_wave_error_mapper
from ..models.associate_applications_request import AssociateApplicationsRequest, AssociateApplicationsRequestDict
from ..models.create_wave_request import CreateWaveRequest, CreateWaveRequestDict
from ..models.delete_wave_request import DeleteWaveRequest, DeleteWaveRequestDict
from ..models.list_waves_request import ListWavesRequest, ListWavesRequestDict
from ..models.list_waves_response import ListWavesResponse
from ..models.update_wave_request import UpdateWaveRequest, UpdateWaveRequestDict
from ..models.wave import Wave
from ..server.server import Server


class Waves:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WavesWithRawResponse(client, server, auth)

    def associate_applications(
        self,
        *,
        body: AssociateApplicationsRequest | AssociateApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate applications to wave.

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
        return unwrap(self._with_raw_response.associate_applications(body=body, request_options=request_options))

    def create_wave(
        self,
        *,
        body: CreateWaveRequest | CreateWaveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Wave:
        """Create wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ServiceQuotaExceededException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ServiceQuotaExceededException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.create_wave(body=body, request_options=request_options))

    def delete_wave(
        self,
        *,
        body: DeleteWaveRequest | DeleteWaveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Delete wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.delete_wave(body=body, request_options=request_options))

    def list_waves(
        self,
        *,
        body: ListWavesRequest | ListWavesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWavesResponse:
        """Retrieves all waves or multiple waves by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException ``error`` is ``UninitializedAccountException | RawError``."""
        return unwrap(self._with_raw_response.list_waves(body=body, request_options=request_options))

    def update_wave(
        self,
        *,
        body: UpdateWaveRequest | UpdateWaveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Wave:
        """Update wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.update_wave(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> WavesWithRawResponse:
        return self._with_raw_response


class AsyncWaves:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWavesWithRawResponse(client, server, auth)

    async def associate_applications(
        self,
        *,
        body: AssociateApplicationsRequest | AssociateApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate applications to wave.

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
        return unwrap(await self._with_raw_response.associate_applications(body=body, request_options=request_options))

    async def create_wave(
        self,
        *,
        body: CreateWaveRequest | CreateWaveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Wave:
        """Create wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ServiceQuotaExceededException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ServiceQuotaExceededException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.create_wave(body=body, request_options=request_options))

    async def delete_wave(
        self,
        *,
        body: DeleteWaveRequest | DeleteWaveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Delete wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.delete_wave(body=body, request_options=request_options))

    async def list_waves(
        self,
        *,
        body: ListWavesRequest | ListWavesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWavesResponse:
        """Retrieves all waves or multiple waves by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException ``error`` is ``UninitializedAccountException | RawError``."""
        return unwrap(await self._with_raw_response.list_waves(body=body, request_options=request_options))

    async def update_wave(
        self,
        *,
        body: UpdateWaveRequest | UpdateWaveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Wave:
        """Update wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.update_wave(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncWavesWithRawResponse:
        return self._with_raw_response


class WavesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_applications(
        self,
        *,
        body: AssociateApplicationsRequest | AssociateApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateApplicationsErrorBody]:
        """Associate applications to wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/AssociateApplications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssociateApplicationsRequest | AssociateApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_applications_error_mapper,
            request_options=request_options,
        )

    def create_wave(
        self,
        *,
        body: CreateWaveRequest | CreateWaveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Wave, CreateWaveErrorBody]:
        """Create wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateWave"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateWaveRequest | CreateWaveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Wave],
            error_mapper=create_wave_error_mapper,
            request_options=request_options,
        )

    def delete_wave(
        self,
        *,
        body: DeleteWaveRequest | DeleteWaveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteWaveErrorBody]:
        """Delete wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteWave"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteWaveRequest | DeleteWaveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_wave_error_mapper,
            request_options=request_options,
        )

    def list_waves(
        self,
        *,
        body: ListWavesRequest | ListWavesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWavesResponse, ListWavesErrorBody]:
        """Retrieves all waves or multiple waves by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListWaves"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListWavesRequest | ListWavesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWavesResponse],
            error_mapper=list_waves_error_mapper,
            request_options=request_options,
        )

    def update_wave(
        self,
        *,
        body: UpdateWaveRequest | UpdateWaveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Wave, UpdateWaveErrorBody]:
        """Update wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateWave"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateWaveRequest | UpdateWaveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Wave],
            error_mapper=update_wave_error_mapper,
            request_options=request_options,
        )


class AsyncWavesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_applications(
        self,
        *,
        body: AssociateApplicationsRequest | AssociateApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateApplicationsErrorBody]:
        """Associate applications to wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/AssociateApplications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssociateApplicationsRequest | AssociateApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_applications_error_mapper,
            request_options=request_options,
        )

    async def create_wave(
        self,
        *,
        body: CreateWaveRequest | CreateWaveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Wave, CreateWaveErrorBody]:
        """Create wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateWave"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateWaveRequest | CreateWaveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Wave],
            error_mapper=create_wave_error_mapper,
            request_options=request_options,
        )

    async def delete_wave(
        self,
        *,
        body: DeleteWaveRequest | DeleteWaveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteWaveErrorBody]:
        """Delete wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteWave"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteWaveRequest | DeleteWaveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_wave_error_mapper,
            request_options=request_options,
        )

    async def list_waves(
        self,
        *,
        body: ListWavesRequest | ListWavesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWavesResponse, ListWavesErrorBody]:
        """Retrieves all waves or multiple waves by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListWaves"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListWavesRequest | ListWavesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWavesResponse],
            error_mapper=list_waves_error_mapper,
            request_options=request_options,
        )

    async def update_wave(
        self,
        *,
        body: UpdateWaveRequest | UpdateWaveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Wave, UpdateWaveErrorBody]:
        """Update wave.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateWave"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateWaveRequest | UpdateWaveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Wave],
            error_mapper=update_wave_error_mapper,
            request_options=request_options,
        )
