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
from ..errors.describe_job_log_items_error import DescribeJobLogItemsErrorBody, describe_job_log_items_error_mapper
from ..errors.describe_jobs_error import DescribeJobsErrorBody, describe_jobs_error_mapper
from ..errors.finalize_cutover_error import FinalizeCutoverErrorBody, finalize_cutover_error_mapper
from ..errors.start_cutover_error import StartCutoverErrorBody, start_cutover_error_mapper
from ..errors.start_test_error import StartTestErrorBody, start_test_error_mapper
from ..errors.terminate_target_instances_error import (
    TerminateTargetInstancesErrorBody,
    terminate_target_instances_error_mapper,
)
from ..models.describe_job_log_items_request import DescribeJobLogItemsRequest, DescribeJobLogItemsRequestDict
from ..models.describe_job_log_items_response import DescribeJobLogItemsResponse
from ..models.describe_jobs_request import DescribeJobsRequest, DescribeJobsRequestDict
from ..models.describe_jobs_response import DescribeJobsResponse
from ..models.finalize_cutover_request import FinalizeCutoverRequest, FinalizeCutoverRequestDict
from ..models.source_server import SourceServer
from ..models.start_cutover_request import StartCutoverRequest, StartCutoverRequestDict
from ..models.start_cutover_response import StartCutoverResponse
from ..models.start_test_request import StartTestRequest, StartTestRequestDict
from ..models.start_test_response import StartTestResponse
from ..models.terminate_target_instances_request import (
    TerminateTargetInstancesRequest,
    TerminateTargetInstancesRequestDict,
)
from ..models.terminate_target_instances_response import TerminateTargetInstancesResponse
from ..server.server import Server


class Jobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = JobsWithRawResponse(client, server, auth)

    def describe_job_log_items(
        self,
        *,
        body: DescribeJobLogItemsRequest | DescribeJobLogItemsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeJobLogItemsResponse:
        """Retrieves detailed job log items with paging.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_job_log_items(body=body, request_options=request_options))

    def describe_jobs(
        self,
        *,
        body: DescribeJobsRequest | DescribeJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeJobsResponse:
        """Returns a list of Jobs. Use the jobIDs and fromDate and toDate filters to limit which jobs are returned. The
        response is sorted by creationDateTime - latest date first. Jobs are normally created by the StartTest,
        StartCutover, and TerminateTargetInstances APIs. Jobs are also created by DiagnosticLaunch and
        TerminateDiagnosticInstances, which are APIs available only to *Support* and only used in response to relevant
        support tickets.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_jobs(body=body, request_options=request_options))

    def finalize_cutover(
        self,
        *,
        body: FinalizeCutoverRequest | FinalizeCutoverRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Finalizes the cutover immediately for specific Source Servers. All AWS resources created by Application
        Migration Service for enabling the replication of these source servers will be terminated / deleted within 90
        minutes. Launched Test or Cutover instances will NOT be terminated. The AWS Replication Agent will receive a
        command to uninstall itself (within 10 minutes). The following properties of the SourceServer will be changed
        immediately: dataReplicationInfo.dataReplicationState will be changed to DISCONNECTED; The
        SourceServer.lifeCycle.state will be changed to CUTOVER; The totalStorageBytes property for each of
        dataReplicationInfo.replicatedDisks will be set to zero; dataReplicationInfo.lagDuration and
        dataReplicationInfo.etaDateTime will be nullified.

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
        return unwrap(self._with_raw_response.finalize_cutover(body=body, request_options=request_options))

    def start_cutover(
        self,
        *,
        body: StartCutoverRequest | StartCutoverRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartCutoverResponse:
        """Launches a Cutover Instance for specific Source Servers. This command starts a LAUNCH job whose initiatedBy
        property is StartCutover and changes the SourceServer.lifeCycle.state property to CUTTING_OVER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.start_cutover(body=body, request_options=request_options))

    def start_test(
        self,
        *,
        body: StartTestRequest | StartTestRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartTestResponse:
        """Launches a Test Instance for specific Source Servers. This command starts a LAUNCH job whose initiatedBy
        property is StartTest and changes the SourceServer.lifeCycle.state property to TESTING.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.start_test(body=body, request_options=request_options))

    def terminate_target_instances(
        self,
        *,
        body: TerminateTargetInstancesRequest | TerminateTargetInstancesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TerminateTargetInstancesResponse:
        """Starts a job that terminates specific launched EC2 Test and Cutover instances. This command will not work for
        any Source Server with a lifecycle.state of TESTING, CUTTING_OVER, or CUTOVER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.terminate_target_instances(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> JobsWithRawResponse:
        return self._with_raw_response


class AsyncJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncJobsWithRawResponse(client, server, auth)

    async def describe_job_log_items(
        self,
        *,
        body: DescribeJobLogItemsRequest | DescribeJobLogItemsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeJobLogItemsResponse:
        """Retrieves detailed job log items with paging.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(await self._with_raw_response.describe_job_log_items(body=body, request_options=request_options))

    async def describe_jobs(
        self,
        *,
        body: DescribeJobsRequest | DescribeJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeJobsResponse:
        """Returns a list of Jobs. Use the jobIDs and fromDate and toDate filters to limit which jobs are returned. The
        response is sorted by creationDateTime - latest date first. Jobs are normally created by the StartTest,
        StartCutover, and TerminateTargetInstances APIs. Jobs are also created by DiagnosticLaunch and
        TerminateDiagnosticInstances, which are APIs available only to *Support* and only used in response to relevant
        support tickets.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: UninitializedAccountException; ValidationException ``error`` is ``UninitializedAccountException |
                RawError``."""
        return unwrap(await self._with_raw_response.describe_jobs(body=body, request_options=request_options))

    async def finalize_cutover(
        self,
        *,
        body: FinalizeCutoverRequest | FinalizeCutoverRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SourceServer:
        """Finalizes the cutover immediately for specific Source Servers. All AWS resources created by Application
        Migration Service for enabling the replication of these source servers will be terminated / deleted within 90
        minutes. Launched Test or Cutover instances will NOT be terminated. The AWS Replication Agent will receive a
        command to uninstall itself (within 10 minutes). The following properties of the SourceServer will be changed
        immediately: dataReplicationInfo.dataReplicationState will be changed to DISCONNECTED; The
        SourceServer.lifeCycle.state will be changed to CUTOVER; The totalStorageBytes property for each of
        dataReplicationInfo.replicatedDisks will be set to zero; dataReplicationInfo.lagDuration and
        dataReplicationInfo.etaDateTime will be nullified.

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
        return unwrap(await self._with_raw_response.finalize_cutover(body=body, request_options=request_options))

    async def start_cutover(
        self,
        *,
        body: StartCutoverRequest | StartCutoverRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartCutoverResponse:
        """Launches a Cutover Instance for specific Source Servers. This command starts a LAUNCH job whose initiatedBy
        property is StartCutover and changes the SourceServer.lifeCycle.state property to CUTTING_OVER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.start_cutover(body=body, request_options=request_options))

    async def start_test(
        self,
        *,
        body: StartTestRequest | StartTestRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartTestResponse:
        """Launches a Test Instance for specific Source Servers. This command starts a LAUNCH job whose initiatedBy
        property is StartTest and changes the SourceServer.lifeCycle.state property to TESTING.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.start_test(body=body, request_options=request_options))

    async def terminate_target_instances(
        self,
        *,
        body: TerminateTargetInstancesRequest | TerminateTargetInstancesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TerminateTargetInstancesResponse:
        """Starts a job that terminates specific launched EC2 Test and Cutover instances. This command will not work for
        any Source Server with a lifecycle.state of TESTING, CUTTING_OVER, or CUTOVER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException UninitializedAccountException; ValidationException ``error`` is
                ``UninitializedAccountException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.terminate_target_instances(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncJobsWithRawResponse:
        return self._with_raw_response


class JobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_job_log_items(
        self,
        *,
        body: DescribeJobLogItemsRequest | DescribeJobLogItemsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobLogItemsResponse, DescribeJobLogItemsErrorBody]:
        """Retrieves detailed job log items with paging.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DescribeJobLogItems"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeJobLogItemsRequest | DescribeJobLogItemsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeJobLogItemsResponse],
            error_mapper=describe_job_log_items_error_mapper,
            request_options=request_options,
        )

    def describe_jobs(
        self,
        *,
        body: DescribeJobsRequest | DescribeJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobsResponse, DescribeJobsErrorBody]:
        """Returns a list of Jobs. Use the jobIDs and fromDate and toDate filters to limit which jobs are returned. The
        response is sorted by creationDateTime - latest date first. Jobs are normally created by the StartTest,
        StartCutover, and TerminateTargetInstances APIs. Jobs are also created by DiagnosticLaunch and
        TerminateDiagnosticInstances, which are APIs available only to *Support* and only used in response to relevant
        support tickets.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DescribeJobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeJobsRequest | DescribeJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeJobsResponse],
            error_mapper=describe_jobs_error_mapper,
            request_options=request_options,
        )

    def finalize_cutover(
        self,
        *,
        body: FinalizeCutoverRequest | FinalizeCutoverRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, FinalizeCutoverErrorBody]:
        """Finalizes the cutover immediately for specific Source Servers. All AWS resources created by Application
        Migration Service for enabling the replication of these source servers will be terminated / deleted within 90
        minutes. Launched Test or Cutover instances will NOT be terminated. The AWS Replication Agent will receive a
        command to uninstall itself (within 10 minutes). The following properties of the SourceServer will be changed
        immediately: dataReplicationInfo.dataReplicationState will be changed to DISCONNECTED; The
        SourceServer.lifeCycle.state will be changed to CUTOVER; The totalStorageBytes property for each of
        dataReplicationInfo.replicatedDisks will be set to zero; dataReplicationInfo.lagDuration and
        dataReplicationInfo.etaDateTime will be nullified.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/FinalizeCutover"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinalizeCutoverRequest | FinalizeCutoverRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SourceServer],
            error_mapper=finalize_cutover_error_mapper,
            request_options=request_options,
        )

    def start_cutover(
        self,
        *,
        body: StartCutoverRequest | StartCutoverRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartCutoverResponse, StartCutoverErrorBody]:
        """Launches a Cutover Instance for specific Source Servers. This command starts a LAUNCH job whose initiatedBy
        property is StartCutover and changes the SourceServer.lifeCycle.state property to CUTTING_OVER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StartCutover"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartCutoverRequest | StartCutoverRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartCutoverResponse],
            error_mapper=start_cutover_error_mapper,
            request_options=request_options,
        )

    def start_test(
        self,
        *,
        body: StartTestRequest | StartTestRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartTestResponse, StartTestErrorBody]:
        """Launches a Test Instance for specific Source Servers. This command starts a LAUNCH job whose initiatedBy
        property is StartTest and changes the SourceServer.lifeCycle.state property to TESTING.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StartTest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartTestRequest | StartTestRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartTestResponse],
            error_mapper=start_test_error_mapper,
            request_options=request_options,
        )

    def terminate_target_instances(
        self,
        *,
        body: TerminateTargetInstancesRequest | TerminateTargetInstancesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TerminateTargetInstancesResponse, TerminateTargetInstancesErrorBody]:
        """Starts a job that terminates specific launched EC2 Test and Cutover instances. This command will not work for
        any Source Server with a lifecycle.state of TESTING, CUTTING_OVER, or CUTOVER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/TerminateTargetInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TerminateTargetInstancesRequest | TerminateTargetInstancesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TerminateTargetInstancesResponse],
            error_mapper=terminate_target_instances_error_mapper,
            request_options=request_options,
        )


class AsyncJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_job_log_items(
        self,
        *,
        body: DescribeJobLogItemsRequest | DescribeJobLogItemsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobLogItemsResponse, DescribeJobLogItemsErrorBody]:
        """Retrieves detailed job log items with paging.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DescribeJobLogItems"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeJobLogItemsRequest | DescribeJobLogItemsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeJobLogItemsResponse],
            error_mapper=describe_job_log_items_error_mapper,
            request_options=request_options,
        )

    async def describe_jobs(
        self,
        *,
        body: DescribeJobsRequest | DescribeJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobsResponse, DescribeJobsErrorBody]:
        """Returns a list of Jobs. Use the jobIDs and fromDate and toDate filters to limit which jobs are returned. The
        response is sorted by creationDateTime - latest date first. Jobs are normally created by the StartTest,
        StartCutover, and TerminateTargetInstances APIs. Jobs are also created by DiagnosticLaunch and
        TerminateDiagnosticInstances, which are APIs available only to *Support* and only used in response to relevant
        support tickets.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DescribeJobs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeJobsRequest | DescribeJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeJobsResponse],
            error_mapper=describe_jobs_error_mapper,
            request_options=request_options,
        )

    async def finalize_cutover(
        self,
        *,
        body: FinalizeCutoverRequest | FinalizeCutoverRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SourceServer, FinalizeCutoverErrorBody]:
        """Finalizes the cutover immediately for specific Source Servers. All AWS resources created by Application
        Migration Service for enabling the replication of these source servers will be terminated / deleted within 90
        minutes. Launched Test or Cutover instances will NOT be terminated. The AWS Replication Agent will receive a
        command to uninstall itself (within 10 minutes). The following properties of the SourceServer will be changed
        immediately: dataReplicationInfo.dataReplicationState will be changed to DISCONNECTED; The
        SourceServer.lifeCycle.state will be changed to CUTOVER; The totalStorageBytes property for each of
        dataReplicationInfo.replicatedDisks will be set to zero; dataReplicationInfo.lagDuration and
        dataReplicationInfo.etaDateTime will be nullified.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/FinalizeCutover"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinalizeCutoverRequest | FinalizeCutoverRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SourceServer],
            error_mapper=finalize_cutover_error_mapper,
            request_options=request_options,
        )

    async def start_cutover(
        self,
        *,
        body: StartCutoverRequest | StartCutoverRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartCutoverResponse, StartCutoverErrorBody]:
        """Launches a Cutover Instance for specific Source Servers. This command starts a LAUNCH job whose initiatedBy
        property is StartCutover and changes the SourceServer.lifeCycle.state property to CUTTING_OVER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StartCutover"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartCutoverRequest | StartCutoverRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartCutoverResponse],
            error_mapper=start_cutover_error_mapper,
            request_options=request_options,
        )

    async def start_test(
        self,
        *,
        body: StartTestRequest | StartTestRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartTestResponse, StartTestErrorBody]:
        """Launches a Test Instance for specific Source Servers. This command starts a LAUNCH job whose initiatedBy
        property is StartTest and changes the SourceServer.lifeCycle.state property to TESTING.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StartTest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartTestRequest | StartTestRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartTestResponse],
            error_mapper=start_test_error_mapper,
            request_options=request_options,
        )

    async def terminate_target_instances(
        self,
        *,
        body: TerminateTargetInstancesRequest | TerminateTargetInstancesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TerminateTargetInstancesResponse, TerminateTargetInstancesErrorBody]:
        """Starts a job that terminates specific launched EC2 Test and Cutover instances. This command will not work for
        any Source Server with a lifecycle.state of TESTING, CUTTING_OVER, or CUTOVER.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/TerminateTargetInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TerminateTargetInstancesRequest | TerminateTargetInstancesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TerminateTargetInstancesResponse],
            error_mapper=terminate_target_instances_error_mapper,
            request_options=request_options,
        )
