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
from ..errors.create_launch_configuration_template_error import (
    CreateLaunchConfigurationTemplateErrorBody,
    create_launch_configuration_template_error_mapper,
)
from ..errors.delete_launch_configuration_template_error import (
    DeleteLaunchConfigurationTemplateErrorBody,
    delete_launch_configuration_template_error_mapper,
)
from ..errors.describe_launch_configuration_templates_error import (
    DescribeLaunchConfigurationTemplatesErrorBody,
    describe_launch_configuration_templates_error_mapper,
)
from ..errors.get_launch_configuration_error import (
    GetLaunchConfigurationErrorBody,
    get_launch_configuration_error_mapper,
)
from ..errors.update_launch_configuration_error import (
    UpdateLaunchConfigurationErrorBody,
    update_launch_configuration_error_mapper,
)
from ..errors.update_launch_configuration_template_error import (
    UpdateLaunchConfigurationTemplateErrorBody,
    update_launch_configuration_template_error_mapper,
)
from ..models.create_launch_configuration_template_request import (
    CreateLaunchConfigurationTemplateRequest,
    CreateLaunchConfigurationTemplateRequestDict,
)
from ..models.delete_launch_configuration_template_request import (
    DeleteLaunchConfigurationTemplateRequest,
    DeleteLaunchConfigurationTemplateRequestDict,
)
from ..models.describe_launch_configuration_templates_request import (
    DescribeLaunchConfigurationTemplatesRequest,
    DescribeLaunchConfigurationTemplatesRequestDict,
)
from ..models.describe_launch_configuration_templates_response import DescribeLaunchConfigurationTemplatesResponse
from ..models.get_launch_configuration_request import GetLaunchConfigurationRequest, GetLaunchConfigurationRequestDict
from ..models.launch_configuration import LaunchConfiguration
from ..models.launch_configuration_template import LaunchConfigurationTemplate
from ..models.update_launch_configuration_request import (
    UpdateLaunchConfigurationRequest,
    UpdateLaunchConfigurationRequestDict,
)
from ..models.update_launch_configuration_template_request import (
    UpdateLaunchConfigurationTemplateRequest,
    UpdateLaunchConfigurationTemplateRequestDict,
)
from ..server.server import Server


class Launch:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LaunchWithRawResponse(client, server, auth)

    def create_launch_configuration_template(
        self,
        *,
        body: CreateLaunchConfigurationTemplateRequest | CreateLaunchConfigurationTemplateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> LaunchConfigurationTemplate:
        """Creates a new Launch Configuration Template.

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
            self._with_raw_response.create_launch_configuration_template(body=body, request_options=request_options)
        )

    def delete_launch_configuration_template(
        self,
        *,
        body: DeleteLaunchConfigurationTemplateRequest | DeleteLaunchConfigurationTemplateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a single Launch Configuration Template by ID.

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
            self._with_raw_response.delete_launch_configuration_template(body=body, request_options=request_options)
        )

    def describe_launch_configuration_templates(
        self,
        *,
        body: (
            DescribeLaunchConfigurationTemplatesRequest | DescribeLaunchConfigurationTemplatesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeLaunchConfigurationTemplatesResponse:
        """Lists all Launch Configuration Templates, filtered by Launch Configuration Template IDs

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
            self._with_raw_response.describe_launch_configuration_templates(body=body, request_options=request_options)
        )

    def get_launch_configuration(
        self,
        *,
        body: GetLaunchConfigurationRequest | GetLaunchConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> LaunchConfiguration:
        """Lists all LaunchConfigurations available, filtered by Source Server IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException UninitializedAccountException ``error`` is
                ``UninitializedAccountException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_launch_configuration(body=body, request_options=request_options))

    def update_launch_configuration(
        self,
        *,
        body: UpdateLaunchConfigurationRequest | UpdateLaunchConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> LaunchConfiguration:
        """Updates multiple LaunchConfigurations by Source Server ID. bootMode valid values are LEGACY_BIOS | UEFI |
        USE_SOURCE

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
        return unwrap(self._with_raw_response.update_launch_configuration(body=body, request_options=request_options))

    def update_launch_configuration_template(
        self,
        *,
        body: UpdateLaunchConfigurationTemplateRequest | UpdateLaunchConfigurationTemplateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> LaunchConfigurationTemplate:
        """Updates an existing Launch Configuration Template by ID.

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
            self._with_raw_response.update_launch_configuration_template(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LaunchWithRawResponse:
        return self._with_raw_response


class AsyncLaunch:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLaunchWithRawResponse(client, server, auth)

    async def create_launch_configuration_template(
        self,
        *,
        body: CreateLaunchConfigurationTemplateRequest | CreateLaunchConfigurationTemplateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> LaunchConfigurationTemplate:
        """Creates a new Launch Configuration Template.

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
            await self._with_raw_response.create_launch_configuration_template(
                body=body, request_options=request_options
            ),
        )

    async def delete_launch_configuration_template(
        self,
        *,
        body: DeleteLaunchConfigurationTemplateRequest | DeleteLaunchConfigurationTemplateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a single Launch Configuration Template by ID.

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
            await self._with_raw_response.delete_launch_configuration_template(
                body=body, request_options=request_options
            ),
        )

    async def describe_launch_configuration_templates(
        self,
        *,
        body: (
            DescribeLaunchConfigurationTemplatesRequest | DescribeLaunchConfigurationTemplatesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeLaunchConfigurationTemplatesResponse:
        """Lists all Launch Configuration Templates, filtered by Launch Configuration Template IDs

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
            await self._with_raw_response.describe_launch_configuration_templates(
                body=body, request_options=request_options
            ),
        )

    async def get_launch_configuration(
        self,
        *,
        body: GetLaunchConfigurationRequest | GetLaunchConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> LaunchConfiguration:
        """Lists all LaunchConfigurations available, filtered by Source Server IDs.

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
            await self._with_raw_response.get_launch_configuration(body=body, request_options=request_options)
        )

    async def update_launch_configuration(
        self,
        *,
        body: UpdateLaunchConfigurationRequest | UpdateLaunchConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> LaunchConfiguration:
        """Updates multiple LaunchConfigurations by Source Server ID. bootMode valid values are LEGACY_BIOS | UEFI |
        USE_SOURCE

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
            await self._with_raw_response.update_launch_configuration(body=body, request_options=request_options)
        )

    async def update_launch_configuration_template(
        self,
        *,
        body: UpdateLaunchConfigurationTemplateRequest | UpdateLaunchConfigurationTemplateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> LaunchConfigurationTemplate:
        """Updates an existing Launch Configuration Template by ID.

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
            await self._with_raw_response.update_launch_configuration_template(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLaunchWithRawResponse:
        return self._with_raw_response


class LaunchWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_launch_configuration_template(
        self,
        *,
        body: CreateLaunchConfigurationTemplateRequest | CreateLaunchConfigurationTemplateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[LaunchConfigurationTemplate, CreateLaunchConfigurationTemplateErrorBody]:
        """Creates a new Launch Configuration Template.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateLaunchConfigurationTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CreateLaunchConfigurationTemplateRequest | CreateLaunchConfigurationTemplateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[LaunchConfigurationTemplate],
            error_mapper=create_launch_configuration_template_error_mapper,
            request_options=request_options,
        )

    def delete_launch_configuration_template(
        self,
        *,
        body: DeleteLaunchConfigurationTemplateRequest | DeleteLaunchConfigurationTemplateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteLaunchConfigurationTemplateErrorBody]:
        """Deletes a single Launch Configuration Template by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteLaunchConfigurationTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DeleteLaunchConfigurationTemplateRequest | DeleteLaunchConfigurationTemplateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_launch_configuration_template_error_mapper,
            request_options=request_options,
        )

    def describe_launch_configuration_templates(
        self,
        *,
        body: (
            DescribeLaunchConfigurationTemplatesRequest | DescribeLaunchConfigurationTemplatesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeLaunchConfigurationTemplatesResponse, DescribeLaunchConfigurationTemplatesErrorBody]:
        """Lists all Launch Configuration Templates, filtered by Launch Configuration Template IDs

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DescribeLaunchConfigurationTemplates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeLaunchConfigurationTemplatesRequest | DescribeLaunchConfigurationTemplatesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeLaunchConfigurationTemplatesResponse],
            error_mapper=describe_launch_configuration_templates_error_mapper,
            request_options=request_options,
        )

    def get_launch_configuration(
        self,
        *,
        body: GetLaunchConfigurationRequest | GetLaunchConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[LaunchConfiguration, GetLaunchConfigurationErrorBody]:
        """Lists all LaunchConfigurations available, filtered by Source Server IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetLaunchConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetLaunchConfigurationRequest | GetLaunchConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[LaunchConfiguration],
            error_mapper=get_launch_configuration_error_mapper,
            request_options=request_options,
        )

    def update_launch_configuration(
        self,
        *,
        body: UpdateLaunchConfigurationRequest | UpdateLaunchConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[LaunchConfiguration, UpdateLaunchConfigurationErrorBody]:
        """Updates multiple LaunchConfigurations by Source Server ID. bootMode valid values are LEGACY_BIOS | UEFI |
        USE_SOURCE

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateLaunchConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateLaunchConfigurationRequest | UpdateLaunchConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[LaunchConfiguration],
            error_mapper=update_launch_configuration_error_mapper,
            request_options=request_options,
        )

    def update_launch_configuration_template(
        self,
        *,
        body: UpdateLaunchConfigurationTemplateRequest | UpdateLaunchConfigurationTemplateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[LaunchConfigurationTemplate, UpdateLaunchConfigurationTemplateErrorBody]:
        """Updates an existing Launch Configuration Template by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateLaunchConfigurationTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateLaunchConfigurationTemplateRequest | UpdateLaunchConfigurationTemplateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[LaunchConfigurationTemplate],
            error_mapper=update_launch_configuration_template_error_mapper,
            request_options=request_options,
        )


class AsyncLaunchWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_launch_configuration_template(
        self,
        *,
        body: CreateLaunchConfigurationTemplateRequest | CreateLaunchConfigurationTemplateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[LaunchConfigurationTemplate, CreateLaunchConfigurationTemplateErrorBody]:
        """Creates a new Launch Configuration Template.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateLaunchConfigurationTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CreateLaunchConfigurationTemplateRequest | CreateLaunchConfigurationTemplateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[LaunchConfigurationTemplate],
            error_mapper=create_launch_configuration_template_error_mapper,
            request_options=request_options,
        )

    async def delete_launch_configuration_template(
        self,
        *,
        body: DeleteLaunchConfigurationTemplateRequest | DeleteLaunchConfigurationTemplateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteLaunchConfigurationTemplateErrorBody]:
        """Deletes a single Launch Configuration Template by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteLaunchConfigurationTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DeleteLaunchConfigurationTemplateRequest | DeleteLaunchConfigurationTemplateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_launch_configuration_template_error_mapper,
            request_options=request_options,
        )

    async def describe_launch_configuration_templates(
        self,
        *,
        body: (
            DescribeLaunchConfigurationTemplatesRequest | DescribeLaunchConfigurationTemplatesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeLaunchConfigurationTemplatesResponse, DescribeLaunchConfigurationTemplatesErrorBody]:
        """Lists all Launch Configuration Templates, filtered by Launch Configuration Template IDs

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DescribeLaunchConfigurationTemplates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeLaunchConfigurationTemplatesRequest | DescribeLaunchConfigurationTemplatesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeLaunchConfigurationTemplatesResponse],
            error_mapper=describe_launch_configuration_templates_error_mapper,
            request_options=request_options,
        )

    async def get_launch_configuration(
        self,
        *,
        body: GetLaunchConfigurationRequest | GetLaunchConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[LaunchConfiguration, GetLaunchConfigurationErrorBody]:
        """Lists all LaunchConfigurations available, filtered by Source Server IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetLaunchConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetLaunchConfigurationRequest | GetLaunchConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[LaunchConfiguration],
            error_mapper=get_launch_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_launch_configuration(
        self,
        *,
        body: UpdateLaunchConfigurationRequest | UpdateLaunchConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[LaunchConfiguration, UpdateLaunchConfigurationErrorBody]:
        """Updates multiple LaunchConfigurations by Source Server ID. bootMode valid values are LEGACY_BIOS | UEFI |
        USE_SOURCE

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateLaunchConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateLaunchConfigurationRequest | UpdateLaunchConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[LaunchConfiguration],
            error_mapper=update_launch_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_launch_configuration_template(
        self,
        *,
        body: UpdateLaunchConfigurationTemplateRequest | UpdateLaunchConfigurationTemplateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[LaunchConfigurationTemplate, UpdateLaunchConfigurationTemplateErrorBody]:
        """Updates an existing Launch Configuration Template by ID.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateLaunchConfigurationTemplate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateLaunchConfigurationTemplateRequest | UpdateLaunchConfigurationTemplateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[LaunchConfigurationTemplate],
            error_mapper=update_launch_configuration_template_error_mapper,
            request_options=request_options,
        )
