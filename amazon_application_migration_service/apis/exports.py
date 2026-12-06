from __future__ import annotations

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
from ..errors.list_export_errors_error import ListExportErrorsErrorBody, list_export_errors_error_mapper
from ..models.list_export_errors_request import ListExportErrorsRequest, ListExportErrorsRequestDict
from ..models.list_export_errors_response import ListExportErrorsResponse
from ..server.server import Server


class Exports:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExportsWithRawResponse(client, server, auth)

    def list_export_errors(
        self,
        *,
        body: ListExportErrorsRequest | ListExportErrorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListExportErrorsResponse:
        """List export errors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(self._with_raw_response.list_export_errors(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ExportsWithRawResponse:
        return self._with_raw_response


class AsyncExports:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExportsWithRawResponse(client, server, auth)

    async def list_export_errors(
        self,
        *,
        body: ListExportErrorsRequest | ListExportErrorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListExportErrorsResponse:
        """List export errors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(await self._with_raw_response.list_export_errors(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncExportsWithRawResponse:
        return self._with_raw_response


class ExportsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_export_errors(
        self,
        *,
        body: ListExportErrorsRequest | ListExportErrorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExportErrorsResponse, ListExportErrorsErrorBody]:
        """List export errors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListExportErrors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListExportErrorsRequest | ListExportErrorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListExportErrorsResponse],
            error_mapper=list_export_errors_error_mapper,
            request_options=request_options,
        )


class AsyncExportsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_export_errors(
        self,
        *,
        body: ListExportErrorsRequest | ListExportErrorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExportErrorsResponse, ListExportErrorsErrorBody]:
        """List export errors.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListExportErrors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListExportErrorsRequest | ListExportErrorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListExportErrorsResponse],
            error_mapper=list_export_errors_error_mapper,
            request_options=request_options,
        )
