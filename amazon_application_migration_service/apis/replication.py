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
from ..errors.create_replication_configuration_template_error import (
    CreateReplicationConfigurationTemplateErrorBody,
    create_replication_configuration_template_error_mapper,
)
from ..errors.delete_replication_configuration_template_error import (
    DeleteReplicationConfigurationTemplateErrorBody,
    delete_replication_configuration_template_error_mapper,
)
from ..errors.describe_replication_configuration_templates_error import (
    DescribeReplicationConfigurationTemplatesErrorBody,
    describe_replication_configuration_templates_error_mapper,
)
from ..errors.get_replication_configuration_error import (
    GetReplicationConfigurationErrorBody,
    get_replication_configuration_error_mapper,
)
from ..errors.retry_data_replication_error import RetryDataReplicationErrorBody, retry_data_replication_error_mapper
from ..errors.update_replication_configuration_error import (
    UpdateReplicationConfigurationErrorBody,
    update_replication_configuration_error_mapper,
)
from ..errors.update_replication_configuration_template_error import (
    UpdateReplicationConfigurationTemplateErrorBody,
    update_replication_configuration_template_error_mapper,
)
from ..models.create_replication_configuration_template_request import (
    CreateReplicationConfigurationTemplateRequest,
    CreateReplicationConfigurationTemplateRequestDict,
)
from ..models.delete_replication_configuration_template_request import (
    DeleteReplicationConfigurationTemplateRequest,
    DeleteReplicationConfigurationTemplateRequestDict,
)
from ..models.describe_replication_configuration_templates_request import (
    DescribeReplicationConfigurationTemplatesRequest,
    DescribeReplicationConfigurationTemplatesRequestDict,
)
from ..models.describe_replication_configuration_templates_response import (
    DescribeReplicationConfigurationTemplatesResponse,
)
from ..models.get_replication_configuration_request import (
    GetReplicationConfigurationRequest,
    GetReplicationConfigurationRequestDict,
)
from ..models.replication_configuration import ReplicationConfiguration
from ..models.replication_configuration_template import ReplicationConfigurationTemplate
from ..models.retry_data_replication_request import RetryDataReplicationRequest, RetryDataReplicationRequestDict
from ..models.source_server import SourceServer
from ..models.update_replication_configuration_request import (
    UpdateReplicationConfigurationRequest,
    UpdateReplicationConfigurationRequestDict,
)
from ..models.update_replication_configuration_template_request import (
    UpdateReplicationConfigurationTemplateRequest,
    UpdateReplicationConfigurationTemplateRequestDict,
)
from ..server.server import Server


class Replication:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReplicationWithRawResponse(client, server, auth)

    def create_replication_configuration_template(
        self,
        *,
        body: (
            CreateReplicationConfigurationTemplateRequest | CreateReplicationConfigurationTemplateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReplicationConfigurationTemplate:
        """Creates a new ReplicationConfigurationTemplate.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | AccessDeniedException | RawError``."""
        return unwrap(
            self._with_raw_response.create_replication_configuration_template(
                body=body, request_options=request_options
            ),
        )

    def delete_replication_configuration_template(
        self,
        *,
        body: (
            DeleteReplicationConfigurationTemplateRequest | DeleteReplicationConfigurationTemplateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a single Replication Configuration Template by ID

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
            self._with_raw_response.delete_replication_configuration_template(
                body=body, request_options=request_options
            ),
        )

    def describe_replication_configuration_templates(
        self,
        *,
        body: (
            DescribeReplicationConfigurationTemplatesRequest
            | DescribeReplicationConfigurationTemplatesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeReplicationConfigurationTemplatesResponse:
        """Lists all ReplicationConfigurationTemplates, filtered by replication configuration template IDs.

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
            self._with_raw_response.describe_replication_configuration_templates(
                body=body, request_options=request_options
            ),
        )

    def get_replication_configuration(
        self,
        *,
        body: GetReplicationConfigurationRequest | GetReplicationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReplicationConfiguration:
        """Lists all ReplicationConfigurations, filtered by Source Server ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_replication_configuration(body=body, request_options=request_options))

    def retry_data_replication(
        self,
        *,
        body: RetryDataReplicationRequest | RetryDataReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Causes the data replication initiation sequence to begin immediately upon next Handshake for specified
        SourceServer IDs, regardless of when the previous initiation started. This command will not work if the
        SourceServer is not stalled or is in a DISCONNECTED or STOPPED state.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.retry_data_replication(body=body, request_options=request_options))

    def update_replication_configuration(
        self,
        *,
        body: UpdateReplicationConfigurationRequest | UpdateReplicationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReplicationConfiguration:
        """Allows you to update multiple ReplicationConfigurations by Source Server ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException UninitializedAccountException;
                ValidationException ``error`` is ``UninitializedAccountException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            self._with_raw_response.update_replication_configuration(body=body, request_options=request_options)
        )

    def update_replication_configuration_template(
        self,
        *,
        body: (
            UpdateReplicationConfigurationTemplateRequest | UpdateReplicationConfigurationTemplateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReplicationConfigurationTemplate:
        """Updates a ReplicationConfigurationTemplate by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException UninitializedAccountException; ValidationException
                ``error`` is ``UninitializedAccountException | AccessDeniedException | ResourceNotFoundException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_replication_configuration_template(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ReplicationWithRawResponse:
        return self._with_raw_response


class AsyncReplication:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReplicationWithRawResponse(client, server, auth)

    async def create_replication_configuration_template(
        self,
        *,
        body: (
            CreateReplicationConfigurationTemplateRequest | CreateReplicationConfigurationTemplateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReplicationConfigurationTemplate:
        """Creates a new ReplicationConfigurationTemplate.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | AccessDeniedException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_replication_configuration_template(
                body=body, request_options=request_options
            ),
        )

    async def delete_replication_configuration_template(
        self,
        *,
        body: (
            DeleteReplicationConfigurationTemplateRequest | DeleteReplicationConfigurationTemplateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a single Replication Configuration Template by ID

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
            await self._with_raw_response.delete_replication_configuration_template(
                body=body, request_options=request_options
            ),
        )

    async def describe_replication_configuration_templates(
        self,
        *,
        body: (
            DescribeReplicationConfigurationTemplatesRequest
            | DescribeReplicationConfigurationTemplatesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeReplicationConfigurationTemplatesResponse:
        """Lists all ReplicationConfigurationTemplates, filtered by replication configuration template IDs.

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
            await self._with_raw_response.describe_replication_configuration_templates(
                body=body, request_options=request_options
            ),
        )

    async def get_replication_configuration(
        self,
        *,
        body: GetReplicationConfigurationRequest | GetReplicationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReplicationConfiguration:
        """Lists all ReplicationConfigurations, filtered by Source Server ID.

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
            await self._with_raw_response.get_replication_configuration(body=body, request_options=request_options)
        )

    async def retry_data_replication(
        self,
        *,
        body: RetryDataReplicationRequest | RetryDataReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Causes the data replication initiation sequence to begin immediately upon next Handshake for specified
        SourceServer IDs, regardless of when the previous initiation started. This command will not work if the
        SourceServer is not stalled or is in a DISCONNECTED or STOPPED state.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.retry_data_replication(body=body, request_options=request_options))

    async def update_replication_configuration(
        self,
        *,
        body: UpdateReplicationConfigurationRequest | UpdateReplicationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReplicationConfiguration:
        """Allows you to update multiple ReplicationConfigurations by Source Server ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException UninitializedAccountException;
                ValidationException ``error`` is ``UninitializedAccountException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_replication_configuration(body=body, request_options=request_options)
        )

    async def update_replication_configuration_template(
        self,
        *,
        body: (
            UpdateReplicationConfigurationTemplateRequest | UpdateReplicationConfigurationTemplateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReplicationConfigurationTemplate:
        """Updates a ReplicationConfigurationTemplate by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException UninitializedAccountException; ValidationException
                ``error`` is ``UninitializedAccountException | AccessDeniedException | ResourceNotFoundException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_replication_configuration_template(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncReplicationWithRawResponse:
        return self._with_raw_response


class ReplicationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_replication_configuration_template(
        self,
        *,
        body: (
            CreateReplicationConfigurationTemplateRequest | CreateReplicationConfigurationTemplateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReplicationConfigurationTemplate, CreateReplicationConfigurationTemplateErrorBody]:
        """Creates a new ReplicationConfigurationTemplate.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateReplicationConfigurationTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CreateReplicationConfigurationTemplateRequest | CreateReplicationConfigurationTemplateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ReplicationConfigurationTemplate],
            error_mapper=create_replication_configuration_template_error_mapper,
            request_options=request_options,
        )

    def delete_replication_configuration_template(
        self,
        *,
        body: (
            DeleteReplicationConfigurationTemplateRequest | DeleteReplicationConfigurationTemplateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteReplicationConfigurationTemplateErrorBody]:
        """Deletes a single Replication Configuration Template by ID

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteReplicationConfigurationTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DeleteReplicationConfigurationTemplateRequest | DeleteReplicationConfigurationTemplateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_replication_configuration_template_error_mapper,
            request_options=request_options,
        )

    def describe_replication_configuration_templates(
        self,
        *,
        body: (
            DescribeReplicationConfigurationTemplatesRequest
            | DescribeReplicationConfigurationTemplatesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        DescribeReplicationConfigurationTemplatesResponse, DescribeReplicationConfigurationTemplatesErrorBody
    ]:
        """Lists all ReplicationConfigurationTemplates, filtered by replication configuration template IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DescribeReplicationConfigurationTemplates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DescribeReplicationConfigurationTemplatesRequest
                    | DescribeReplicationConfigurationTemplatesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeReplicationConfigurationTemplatesResponse],
            error_mapper=describe_replication_configuration_templates_error_mapper,
            request_options=request_options,
        )

    def get_replication_configuration(
        self,
        *,
        body: GetReplicationConfigurationRequest | GetReplicationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReplicationConfiguration, GetReplicationConfigurationErrorBody]:
        """Lists all ReplicationConfigurations, filtered by Source Server ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetReplicationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetReplicationConfigurationRequest | GetReplicationConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ReplicationConfiguration],
            error_mapper=get_replication_configuration_error_mapper,
            request_options=request_options,
        )

    def retry_data_replication(
        self,
        *,
        body: RetryDataReplicationRequest | RetryDataReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, RetryDataReplicationErrorBody]:
        """Causes the data replication initiation sequence to begin immediately upon next Handshake for specified
        SourceServer IDs, regardless of when the previous initiation started. This command will not work if the
        SourceServer is not stalled or is in a DISCONNECTED or STOPPED state.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/RetryDataReplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RetryDataReplicationRequest | RetryDataReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SourceServer],
            error_mapper=retry_data_replication_error_mapper,
            request_options=request_options,
        )

    def update_replication_configuration(
        self,
        *,
        body: UpdateReplicationConfigurationRequest | UpdateReplicationConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReplicationConfiguration, UpdateReplicationConfigurationErrorBody]:
        """Allows you to update multiple ReplicationConfigurations by Source Server ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateReplicationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateReplicationConfigurationRequest | UpdateReplicationConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ReplicationConfiguration],
            error_mapper=update_replication_configuration_error_mapper,
            request_options=request_options,
        )

    def update_replication_configuration_template(
        self,
        *,
        body: (
            UpdateReplicationConfigurationTemplateRequest | UpdateReplicationConfigurationTemplateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReplicationConfigurationTemplate, UpdateReplicationConfigurationTemplateErrorBody]:
        """Updates a ReplicationConfigurationTemplate by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateReplicationConfigurationTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateReplicationConfigurationTemplateRequest | UpdateReplicationConfigurationTemplateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ReplicationConfigurationTemplate],
            error_mapper=update_replication_configuration_template_error_mapper,
            request_options=request_options,
        )


class AsyncReplicationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_replication_configuration_template(
        self,
        *,
        body: (
            CreateReplicationConfigurationTemplateRequest | CreateReplicationConfigurationTemplateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReplicationConfigurationTemplate, CreateReplicationConfigurationTemplateErrorBody]:
        """Creates a new ReplicationConfigurationTemplate.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateReplicationConfigurationTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CreateReplicationConfigurationTemplateRequest | CreateReplicationConfigurationTemplateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ReplicationConfigurationTemplate],
            error_mapper=create_replication_configuration_template_error_mapper,
            request_options=request_options,
        )

    async def delete_replication_configuration_template(
        self,
        *,
        body: (
            DeleteReplicationConfigurationTemplateRequest | DeleteReplicationConfigurationTemplateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteReplicationConfigurationTemplateErrorBody]:
        """Deletes a single Replication Configuration Template by ID

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteReplicationConfigurationTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DeleteReplicationConfigurationTemplateRequest | DeleteReplicationConfigurationTemplateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_replication_configuration_template_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_configuration_templates(
        self,
        *,
        body: (
            DescribeReplicationConfigurationTemplatesRequest
            | DescribeReplicationConfigurationTemplatesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        DescribeReplicationConfigurationTemplatesResponse, DescribeReplicationConfigurationTemplatesErrorBody
    ]:
        """Lists all ReplicationConfigurationTemplates, filtered by replication configuration template IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DescribeReplicationConfigurationTemplates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DescribeReplicationConfigurationTemplatesRequest
                    | DescribeReplicationConfigurationTemplatesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeReplicationConfigurationTemplatesResponse],
            error_mapper=describe_replication_configuration_templates_error_mapper,
            request_options=request_options,
        )

    async def get_replication_configuration(
        self,
        *,
        body: GetReplicationConfigurationRequest | GetReplicationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReplicationConfiguration, GetReplicationConfigurationErrorBody]:
        """Lists all ReplicationConfigurations, filtered by Source Server ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetReplicationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetReplicationConfigurationRequest | GetReplicationConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ReplicationConfiguration],
            error_mapper=get_replication_configuration_error_mapper,
            request_options=request_options,
        )

    async def retry_data_replication(
        self,
        *,
        body: RetryDataReplicationRequest | RetryDataReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, RetryDataReplicationErrorBody]:
        """Causes the data replication initiation sequence to begin immediately upon next Handshake for specified
        SourceServer IDs, regardless of when the previous initiation started. This command will not work if the
        SourceServer is not stalled or is in a DISCONNECTED or STOPPED state.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/RetryDataReplication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RetryDataReplicationRequest | RetryDataReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SourceServer],
            error_mapper=retry_data_replication_error_mapper,
            request_options=request_options,
        )

    async def update_replication_configuration(
        self,
        *,
        body: UpdateReplicationConfigurationRequest | UpdateReplicationConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReplicationConfiguration, UpdateReplicationConfigurationErrorBody]:
        """Allows you to update multiple ReplicationConfigurations by Source Server ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateReplicationConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateReplicationConfigurationRequest | UpdateReplicationConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ReplicationConfiguration],
            error_mapper=update_replication_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_replication_configuration_template(
        self,
        *,
        body: (
            UpdateReplicationConfigurationTemplateRequest | UpdateReplicationConfigurationTemplateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReplicationConfigurationTemplate, UpdateReplicationConfigurationTemplateErrorBody]:
        """Updates a ReplicationConfigurationTemplate by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateReplicationConfigurationTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateReplicationConfigurationTemplateRequest | UpdateReplicationConfigurationTemplateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ReplicationConfigurationTemplate],
            error_mapper=update_replication_configuration_template_error_mapper,
            request_options=request_options,
        )
