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
from ..errors.list_source_server_actions_error import (
    ListSourceServerActionsErrorBody,
    list_source_server_actions_error_mapper,
)
from ..errors.list_template_actions_error import ListTemplateActionsErrorBody, list_template_actions_error_mapper
from ..models.list_source_server_actions_request import (
    ListSourceServerActionsRequest,
    ListSourceServerActionsRequestDict,
)
from ..models.list_source_server_actions_response import ListSourceServerActionsResponse
from ..models.list_template_actions_request import ListTemplateActionsRequest, ListTemplateActionsRequestDict
from ..models.list_template_actions_response import ListTemplateActionsResponse
from ..server.server import Server


class LifecycleHooks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LifecycleHooksWithRawResponse(client, server, auth)

    def list_source_server_actions(
        self,
        *,
        body: ListSourceServerActionsRequest | ListSourceServerActionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSourceServerActionsResponse:
        """List source server post migration custom actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.list_source_server_actions(body=body, request_options=request_options))

    def list_template_actions(
        self,
        *,
        body: ListTemplateActionsRequest | ListTemplateActionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTemplateActionsResponse:
        """List template post migration custom actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.list_template_actions(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> LifecycleHooksWithRawResponse:
        return self._with_raw_response


class AsyncLifecycleHooks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLifecycleHooksWithRawResponse(client, server, auth)

    async def list_source_server_actions(
        self,
        *,
        body: ListSourceServerActionsRequest | ListSourceServerActionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSourceServerActionsResponse:
        """List source server post migration custom actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_source_server_actions(body=body, request_options=request_options)
        )

    async def list_template_actions(
        self,
        *,
        body: ListTemplateActionsRequest | ListTemplateActionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTemplateActionsResponse:
        """List template post migration custom actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.list_template_actions(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLifecycleHooksWithRawResponse:
        return self._with_raw_response


class LifecycleHooksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_source_server_actions(
        self,
        *,
        body: ListSourceServerActionsRequest | ListSourceServerActionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSourceServerActionsResponse, ListSourceServerActionsErrorBody]:
        """List source server post migration custom actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListSourceServerActions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListSourceServerActionsRequest | ListSourceServerActionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSourceServerActionsResponse],
            error_mapper=list_source_server_actions_error_mapper,
            request_options=request_options,
        )

    def list_template_actions(
        self,
        *,
        body: ListTemplateActionsRequest | ListTemplateActionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTemplateActionsResponse, ListTemplateActionsErrorBody]:
        """List template post migration custom actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListTemplateActions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListTemplateActionsRequest | ListTemplateActionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTemplateActionsResponse],
            error_mapper=list_template_actions_error_mapper,
            request_options=request_options,
        )


class AsyncLifecycleHooksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_source_server_actions(
        self,
        *,
        body: ListSourceServerActionsRequest | ListSourceServerActionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSourceServerActionsResponse, ListSourceServerActionsErrorBody]:
        """List source server post migration custom actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListSourceServerActions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListSourceServerActionsRequest | ListSourceServerActionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSourceServerActionsResponse],
            error_mapper=list_source_server_actions_error_mapper,
            request_options=request_options,
        )

    async def list_template_actions(
        self,
        *,
        body: ListTemplateActionsRequest | ListTemplateActionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTemplateActionsResponse, ListTemplateActionsErrorBody]:
        """List template post migration custom actions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListTemplateActions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListTemplateActionsRequest | ListTemplateActionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTemplateActionsResponse],
            error_mapper=list_template_actions_error_mapper,
            request_options=request_options,
        )
