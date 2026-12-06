from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.describe_vcenter_clients_error import (
    DescribeVcenterClientsErrorBody,
    describe_vcenter_clients_error_mapper,
)
from ..models.describe_vcenter_clients_response import DescribeVcenterClientsResponse
from ..server.server import Server


class VcenterClients:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VcenterClientsWithRawResponse(client, server, auth)

    def describe_vcenter_clients(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeVcenterClientsResponse:
        """Returns a list of the installed vCenter clients.

        Args:
            max_results: Maximum results to be returned in DescribeVcenterClients.
            next_token: Next pagination token to be provided for DescribeVcenterClients.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_vcenter_clients(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> VcenterClientsWithRawResponse:
        return self._with_raw_response


class AsyncVcenterClients:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVcenterClientsWithRawResponse(client, server, auth)

    async def describe_vcenter_clients(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeVcenterClientsResponse:
        """Returns a list of the installed vCenter clients.

        Args:
            max_results: Maximum results to be returned in DescribeVcenterClients.
            next_token: Next pagination token to be provided for DescribeVcenterClients.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_vcenter_clients(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncVcenterClientsWithRawResponse:
        return self._with_raw_response


class VcenterClientsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_vcenter_clients(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeVcenterClientsResponse, DescribeVcenterClientsErrorBody]:
        """Returns a list of the installed vCenter clients.

        Args:
            max_results: Maximum results to be returned in DescribeVcenterClients.
            next_token: Next pagination token to be provided for DescribeVcenterClients.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/DescribeVcenterClients"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeVcenterClientsResponse],
            error_mapper=describe_vcenter_clients_error_mapper,
            request_options=request_options,
        )


class AsyncVcenterClientsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_vcenter_clients(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeVcenterClientsResponse, DescribeVcenterClientsErrorBody]:
        """Returns a list of the installed vCenter clients.

        Args:
            max_results: Maximum results to be returned in DescribeVcenterClients.
            next_token: Next pagination token to be provided for DescribeVcenterClients.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/DescribeVcenterClients"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeVcenterClientsResponse],
            error_mapper=describe_vcenter_clients_error_mapper,
            request_options=request_options,
        )
