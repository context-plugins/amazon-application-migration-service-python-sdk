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
from ..errors.create_network_migration_definition_error import (
    CreateNetworkMigrationDefinitionErrorBody,
    create_network_migration_definition_error_mapper,
)
from ..errors.delete_network_migration_definition_error import (
    DeleteNetworkMigrationDefinitionErrorBody,
    delete_network_migration_definition_error_mapper,
)
from ..errors.get_network_migration_definition_error import (
    GetNetworkMigrationDefinitionErrorBody,
    get_network_migration_definition_error_mapper,
)
from ..errors.get_network_migration_mapper_segment_construct_error import (
    GetNetworkMigrationMapperSegmentConstructErrorBody,
    get_network_migration_mapper_segment_construct_error_mapper,
)
from ..errors.list_import_file_enrichments_error import (
    ListImportFileEnrichmentsErrorBody,
    list_import_file_enrichments_error_mapper,
)
from ..errors.list_network_migration_analyses_error import (
    ListNetworkMigrationAnalysesErrorBody,
    list_network_migration_analyses_error_mapper,
)
from ..errors.list_network_migration_analysis_results_error import (
    ListNetworkMigrationAnalysisResultsErrorBody,
    list_network_migration_analysis_results_error_mapper,
)
from ..errors.list_network_migration_code_generation_segments_error import (
    ListNetworkMigrationCodeGenerationSegmentsErrorBody,
    list_network_migration_code_generation_segments_error_mapper,
)
from ..errors.list_network_migration_code_generations_error import (
    ListNetworkMigrationCodeGenerationsErrorBody,
    list_network_migration_code_generations_error_mapper,
)
from ..errors.list_network_migration_definitions_error import (
    ListNetworkMigrationDefinitionsErrorBody,
    list_network_migration_definitions_error_mapper,
)
from ..errors.list_network_migration_deployed_stacks_error import (
    ListNetworkMigrationDeployedStacksErrorBody,
    list_network_migration_deployed_stacks_error_mapper,
)
from ..errors.list_network_migration_deployments_error import (
    ListNetworkMigrationDeploymentsErrorBody,
    list_network_migration_deployments_error_mapper,
)
from ..errors.list_network_migration_executions_error import (
    ListNetworkMigrationExecutionsErrorBody,
    list_network_migration_executions_error_mapper,
)
from ..errors.list_network_migration_mapper_segment_constructs_error import (
    ListNetworkMigrationMapperSegmentConstructsErrorBody,
    list_network_migration_mapper_segment_constructs_error_mapper,
)
from ..errors.list_network_migration_mapper_segments_error import (
    ListNetworkMigrationMapperSegmentsErrorBody,
    list_network_migration_mapper_segments_error_mapper,
)
from ..errors.list_network_migration_mapping_updates_error import (
    ListNetworkMigrationMappingUpdatesErrorBody,
    list_network_migration_mapping_updates_error_mapper,
)
from ..errors.list_network_migration_mappings_error import (
    ListNetworkMigrationMappingsErrorBody,
    list_network_migration_mappings_error_mapper,
)
from ..errors.start_import_file_enrichment_error import (
    StartImportFileEnrichmentErrorBody,
    start_import_file_enrichment_error_mapper,
)
from ..errors.start_network_migration_analysis_error import (
    StartNetworkMigrationAnalysisErrorBody,
    start_network_migration_analysis_error_mapper,
)
from ..errors.start_network_migration_code_generation_error import (
    StartNetworkMigrationCodeGenerationErrorBody,
    start_network_migration_code_generation_error_mapper,
)
from ..errors.start_network_migration_deployment_error import (
    StartNetworkMigrationDeploymentErrorBody,
    start_network_migration_deployment_error_mapper,
)
from ..errors.start_network_migration_mapping_error import (
    StartNetworkMigrationMappingErrorBody,
    start_network_migration_mapping_error_mapper,
)
from ..errors.start_network_migration_mapping_update_error import (
    StartNetworkMigrationMappingUpdateErrorBody,
    start_network_migration_mapping_update_error_mapper,
)
from ..errors.update_network_migration_definition_error import (
    UpdateNetworkMigrationDefinitionErrorBody,
    update_network_migration_definition_error_mapper,
)
from ..errors.update_network_migration_mapper_segment_error import (
    UpdateNetworkMigrationMapperSegmentErrorBody,
    update_network_migration_mapper_segment_error_mapper,
)
from ..models.get_network_migration_mapper_segment_construct_response import (
    GetNetworkMigrationMapperSegmentConstructResponse,
)
from ..models.list_import_file_enrichments_response import ListImportFileEnrichmentsResponse
from ..models.list_network_migration_analyses_response import ListNetworkMigrationAnalysesResponse
from ..models.list_network_migration_analysis_results_response import ListNetworkMigrationAnalysisResultsResponse
from ..models.list_network_migration_code_generation_segments_response import (
    ListNetworkMigrationCodeGenerationSegmentsResponse,
)
from ..models.list_network_migration_code_generations_response import ListNetworkMigrationCodeGenerationsResponse
from ..models.list_network_migration_definitions_response import ListNetworkMigrationDefinitionsResponse
from ..models.list_network_migration_deployed_stacks_response import ListNetworkMigrationDeployedStacksResponse
from ..models.list_network_migration_deployer_job_response import ListNetworkMigrationDeployerJobResponse
from ..models.list_network_migration_executions_response import ListNetworkMigrationExecutionsResponse
from ..models.list_network_migration_mapper_segment_constructs_response import (
    ListNetworkMigrationMapperSegmentConstructsResponse,
)
from ..models.list_network_migration_mapper_segments_response import ListNetworkMigrationMapperSegmentsResponse
from ..models.list_network_migration_mapping_updates_response import ListNetworkMigrationMappingUpdatesResponse
from ..models.list_network_migration_mappings_response import ListNetworkMigrationMappingsResponse
from ..models.network_migration_create_network_migration_definition_request import (
    NetworkMigrationCreateNetworkMigrationDefinitionRequest,
    NetworkMigrationCreateNetworkMigrationDefinitionRequestDict,
)
from ..models.network_migration_definition import NetworkMigrationDefinition
from ..models.network_migration_delete_network_migration_definition_request import (
    NetworkMigrationDeleteNetworkMigrationDefinitionRequest,
    NetworkMigrationDeleteNetworkMigrationDefinitionRequestDict,
)
from ..models.network_migration_get_network_migration_definition_request import (
    NetworkMigrationGetNetworkMigrationDefinitionRequest,
    NetworkMigrationGetNetworkMigrationDefinitionRequestDict,
)
from ..models.network_migration_get_network_migration_mapper_segment_construct_request import (
    NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest,
    NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequestDict,
)
from ..models.network_migration_list_import_file_enrichments_request import (
    NetworkMigrationListImportFileEnrichmentsRequest,
    NetworkMigrationListImportFileEnrichmentsRequestDict,
)
from ..models.network_migration_list_network_migration_analyses_request import (
    NetworkMigrationListNetworkMigrationAnalysesRequest,
    NetworkMigrationListNetworkMigrationAnalysesRequestDict,
)
from ..models.network_migration_list_network_migration_analysis_results_request import (
    NetworkMigrationListNetworkMigrationAnalysisResultsRequest,
    NetworkMigrationListNetworkMigrationAnalysisResultsRequestDict,
)
from ..models.network_migration_list_network_migration_code_generation_segments_request import (
    NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest,
    NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequestDict,
)
from ..models.network_migration_list_network_migration_code_generations_request import (
    NetworkMigrationListNetworkMigrationCodeGenerationsRequest,
    NetworkMigrationListNetworkMigrationCodeGenerationsRequestDict,
)
from ..models.network_migration_list_network_migration_definitions_request import (
    NetworkMigrationListNetworkMigrationDefinitionsRequest,
    NetworkMigrationListNetworkMigrationDefinitionsRequestDict,
)
from ..models.network_migration_list_network_migration_deployed_stacks_request import (
    NetworkMigrationListNetworkMigrationDeployedStacksRequest,
    NetworkMigrationListNetworkMigrationDeployedStacksRequestDict,
)
from ..models.network_migration_list_network_migration_deployments_request import (
    NetworkMigrationListNetworkMigrationDeploymentsRequest,
    NetworkMigrationListNetworkMigrationDeploymentsRequestDict,
)
from ..models.network_migration_list_network_migration_executions_request import (
    NetworkMigrationListNetworkMigrationExecutionsRequest,
    NetworkMigrationListNetworkMigrationExecutionsRequestDict,
)
from ..models.network_migration_list_network_migration_mapper_segment_constructs_request import (
    NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequest,
    NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequestDict,
)
from ..models.network_migration_list_network_migration_mapper_segments_request import (
    NetworkMigrationListNetworkMigrationMapperSegmentsRequest,
    NetworkMigrationListNetworkMigrationMapperSegmentsRequestDict,
)
from ..models.network_migration_list_network_migration_mapping_updates_request import (
    NetworkMigrationListNetworkMigrationMappingUpdatesRequest,
    NetworkMigrationListNetworkMigrationMappingUpdatesRequestDict,
)
from ..models.network_migration_list_network_migration_mappings_request import (
    NetworkMigrationListNetworkMigrationMappingsRequest,
    NetworkMigrationListNetworkMigrationMappingsRequestDict,
)
from ..models.network_migration_mapper_segment import NetworkMigrationMapperSegment
from ..models.network_migration_start_import_file_enrichment_request import (
    NetworkMigrationStartImportFileEnrichmentRequest,
    NetworkMigrationStartImportFileEnrichmentRequestDict,
)
from ..models.network_migration_start_network_migration_analysis_request import (
    NetworkMigrationStartNetworkMigrationAnalysisRequest,
    NetworkMigrationStartNetworkMigrationAnalysisRequestDict,
)
from ..models.network_migration_start_network_migration_code_generation_request import (
    NetworkMigrationStartNetworkMigrationCodeGenerationRequest,
    NetworkMigrationStartNetworkMigrationCodeGenerationRequestDict,
)
from ..models.network_migration_start_network_migration_deployment_request import (
    NetworkMigrationStartNetworkMigrationDeploymentRequest,
    NetworkMigrationStartNetworkMigrationDeploymentRequestDict,
)
from ..models.network_migration_start_network_migration_mapping_request import (
    NetworkMigrationStartNetworkMigrationMappingRequest,
    NetworkMigrationStartNetworkMigrationMappingRequestDict,
)
from ..models.network_migration_start_network_migration_mapping_update_request import (
    NetworkMigrationStartNetworkMigrationMappingUpdateRequest,
    NetworkMigrationStartNetworkMigrationMappingUpdateRequestDict,
)
from ..models.network_migration_update_network_migration_definition_request import (
    NetworkMigrationUpdateNetworkMigrationDefinitionRequest,
    NetworkMigrationUpdateNetworkMigrationDefinitionRequestDict,
)
from ..models.network_migration_update_network_migration_mapper_segment_request import (
    NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest,
    NetworkMigrationUpdateNetworkMigrationMapperSegmentRequestDict,
)
from ..models.start_import_file_enrichment_response import StartImportFileEnrichmentResponse
from ..models.start_network_migration_analysis_response import StartNetworkMigrationAnalysisResponse
from ..models.start_network_migration_code_generation_response import StartNetworkMigrationCodeGenerationResponse
from ..models.start_network_migration_deployer_job_response import StartNetworkMigrationDeployerJobResponse
from ..models.start_network_migration_mapping_response import StartNetworkMigrationMappingResponse
from ..models.start_network_migration_mapping_update_response import StartNetworkMigrationMappingUpdateResponse
from ..server.server import Server


class NetworkMigration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NetworkMigrationWithRawResponse(client, server, auth)

    def create_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationCreateNetworkMigrationDefinitionRequest
            | NetworkMigrationCreateNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NetworkMigrationDefinition:
        """Creates a new network migration definition that specifies the source and target network configuration for a
        migration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | RawError``."""
        return unwrap(
            self._with_raw_response.create_network_migration_definition(body=body, request_options=request_options)
        )

    def delete_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationDeleteNetworkMigrationDefinitionRequest
            | NetworkMigrationDeleteNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a network migration definition. This operation removes the migration definition and all associated
        metadata.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_network_migration_definition(body=body, request_options=request_options)
        )

    def get_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationGetNetworkMigrationDefinitionRequest
            | NetworkMigrationGetNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NetworkMigrationDefinition:
        """Retrieves the details of a network migration definition including source and target configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ``error`` is ``AccessDeniedException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.get_network_migration_definition(body=body, request_options=request_options)
        )

    def get_network_migration_mapper_segment_construct(
        self,
        *,
        body: (
            NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest
            | NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetNetworkMigrationMapperSegmentConstructResponse:
        """Retrieves detailed information about a specific construct within a mapper segment, including its properties
        and configuration data.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.get_network_migration_mapper_segment_construct(
                body=body, request_options=request_options
            ),
        )

    def list_import_file_enrichments(
        self,
        *,
        body: (
            NetworkMigrationListImportFileEnrichmentsRequest
            | NetworkMigrationListImportFileEnrichmentsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListImportFileEnrichmentsResponse:
        """Lists import file enrichment jobs with optional filtering by job IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(self._with_raw_response.list_import_file_enrichments(body=body, request_options=request_options))

    def list_network_migration_analyses(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationAnalysesRequest
            | NetworkMigrationListNetworkMigrationAnalysesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationAnalysesResponse:
        """Lists network migration analysis jobs for a specified execution. Returns information about analysis job
        status and results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_network_migration_analyses(body=body, request_options=request_options)
        )

    def list_network_migration_analysis_results(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationAnalysisResultsRequest
            | NetworkMigrationListNetworkMigrationAnalysisResultsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationAnalysisResultsResponse:
        """Lists the results of network migration analyses, showing connectivity and compatibility findings for migrated
        resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_network_migration_analysis_results(body=body, request_options=request_options)
        )

    def list_network_migration_code_generation_segments(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest
            | NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationCodeGenerationSegmentsResponse:
        """Lists code generation segments, which represent individual infrastructure components generated as code
        templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_network_migration_code_generation_segments(
                body=body, request_options=request_options
            ),
        )

    def list_network_migration_code_generations(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationCodeGenerationsRequest
            | NetworkMigrationListNetworkMigrationCodeGenerationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationCodeGenerationsResponse:
        """Lists network migration code generation jobs, which convert network mappings into infrastructure-as-code
        templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_network_migration_code_generations(body=body, request_options=request_options)
        )

    def list_network_migration_definitions(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationDefinitionsRequest
            | NetworkMigrationListNetworkMigrationDefinitionsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationDefinitionsResponse:
        """Lists all network migration definitions in the account, with optional filtering.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ``error`` is ``AccessDeniedException | RawError``."""
        return unwrap(
            self._with_raw_response.list_network_migration_definitions(body=body, request_options=request_options)
        )

    def list_network_migration_deployed_stacks(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationDeployedStacksRequest
            | NetworkMigrationListNetworkMigrationDeployedStacksRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationDeployedStacksResponse:
        """Lists CloudFormation stacks that have been deployed as part of the network migration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_network_migration_deployed_stacks(body=body, request_options=request_options)
        )

    def list_network_migration_deployments(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationDeploymentsRequest
            | NetworkMigrationListNetworkMigrationDeploymentsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationDeployerJobResponse:
        """Lists network migration deployment jobs and their current status.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_network_migration_deployments(body=body, request_options=request_options)
        )

    def list_network_migration_executions(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationExecutionsRequest
            | NetworkMigrationListNetworkMigrationExecutionsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationExecutionsResponse:
        """Lists network migration execution instances for a given definition, showing the status and progress of each
        execution.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ``error`` is ``AccessDeniedException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.list_network_migration_executions(body=body, request_options=request_options)
        )

    def list_network_migration_mapper_segment_constructs(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequest
            | NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationMapperSegmentConstructsResponse:
        """Lists constructs within a mapper segment, representing individual infrastructure components like VPCs,
        subnets, or security groups.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_network_migration_mapper_segment_constructs(
                body=body, request_options=request_options
            ),
        )

    def list_network_migration_mapper_segments(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMapperSegmentsRequest
            | NetworkMigrationListNetworkMigrationMapperSegmentsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationMapperSegmentsResponse:
        """Lists mapper segments, which represent logical groupings of network resources to be migrated together.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_network_migration_mapper_segments(body=body, request_options=request_options)
        )

    def list_network_migration_mapping_updates(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMappingUpdatesRequest
            | NetworkMigrationListNetworkMigrationMappingUpdatesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationMappingUpdatesResponse:
        """Lists mapping update jobs, which apply customer modifications to the generated network mappings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_network_migration_mapping_updates(body=body, request_options=request_options)
        )

    def list_network_migration_mappings(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMappingsRequest
            | NetworkMigrationListNetworkMigrationMappingsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationMappingsResponse:
        """Lists network migration mapping jobs, which analyze and create relationships between source and target
        network resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_network_migration_mappings(body=body, request_options=request_options)
        )

    def start_import_file_enrichment(
        self,
        *,
        body: (
            NetworkMigrationStartImportFileEnrichmentRequest
            | NetworkMigrationStartImportFileEnrichmentRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartImportFileEnrichmentResponse:
        """Starts an import file enrichment job to process and enrich network migration import files with additional
        metadata and IP assignment strategies.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | ThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.start_import_file_enrichment(body=body, request_options=request_options))

    def start_network_migration_analysis(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationAnalysisRequest
            | NetworkMigrationStartNetworkMigrationAnalysisRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartNetworkMigrationAnalysisResponse:
        """Starts a network migration analysis job to evaluate connectivity and compatibility of the migration mappings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.start_network_migration_analysis(body=body, request_options=request_options)
        )

    def start_network_migration_code_generation(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationCodeGenerationRequest
            | NetworkMigrationStartNetworkMigrationCodeGenerationRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartNetworkMigrationCodeGenerationResponse:
        """Starts a code generation job to convert network migration mappings into infrastructure-as-code templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.start_network_migration_code_generation(body=body, request_options=request_options)
        )

    def start_network_migration_deployment(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationDeploymentRequest
            | NetworkMigrationStartNetworkMigrationDeploymentRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartNetworkMigrationDeployerJobResponse:
        """Starts a deployment job to create the target network infrastructure based on the generated code templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.start_network_migration_deployment(body=body, request_options=request_options)
        )

    def start_network_migration_mapping(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationMappingRequest
            | NetworkMigrationStartNetworkMigrationMappingRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartNetworkMigrationMappingResponse:
        """Starts the network migration mapping process for a given network migration execution.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.start_network_migration_mapping(body=body, request_options=request_options)
        )

    def start_network_migration_mapping_update(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationMappingUpdateRequest
            | NetworkMigrationStartNetworkMigrationMappingUpdateRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartNetworkMigrationMappingUpdateResponse:
        """Starts a job to apply customer modifications to network migration mappings, such as changing properties.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.start_network_migration_mapping_update(body=body, request_options=request_options)
        )

    def update_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationUpdateNetworkMigrationDefinitionRequest
            | NetworkMigrationUpdateNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NetworkMigrationDefinition:
        """Updates an existing network migration definition with new source or target configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.update_network_migration_definition(body=body, request_options=request_options)
        )

    def update_network_migration_mapper_segment(
        self,
        *,
        body: (
            NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest
            | NetworkMigrationUpdateNetworkMigrationMapperSegmentRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NetworkMigrationMapperSegment:
        """Updates a mapper segment's configuration, such as changing its scope tags.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            self._with_raw_response.update_network_migration_mapper_segment(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> NetworkMigrationWithRawResponse:
        return self._with_raw_response


class AsyncNetworkMigration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNetworkMigrationWithRawResponse(client, server, auth)

    async def create_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationCreateNetworkMigrationDefinitionRequest
            | NetworkMigrationCreateNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NetworkMigrationDefinition:
        """Creates a new network migration definition that specifies the source and target network configuration for a
        migration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_network_migration_definition(
                body=body, request_options=request_options
            ),
        )

    async def delete_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationDeleteNetworkMigrationDefinitionRequest
            | NetworkMigrationDeleteNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a network migration definition. This operation removes the migration definition and all associated
        metadata.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_network_migration_definition(
                body=body, request_options=request_options
            ),
        )

    async def get_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationGetNetworkMigrationDefinitionRequest
            | NetworkMigrationGetNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NetworkMigrationDefinition:
        """Retrieves the details of a network migration definition including source and target configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ``error`` is ``AccessDeniedException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_network_migration_definition(body=body, request_options=request_options)
        )

    async def get_network_migration_mapper_segment_construct(
        self,
        *,
        body: (
            NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest
            | NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetNetworkMigrationMapperSegmentConstructResponse:
        """Retrieves detailed information about a specific construct within a mapper segment, including its properties
        and configuration data.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_network_migration_mapper_segment_construct(
                body=body, request_options=request_options
            ),
        )

    async def list_import_file_enrichments(
        self,
        *,
        body: (
            NetworkMigrationListImportFileEnrichmentsRequest
            | NetworkMigrationListImportFileEnrichmentsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListImportFileEnrichmentsResponse:
        """Lists import file enrichment jobs with optional filtering by job IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``ValidationException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_import_file_enrichments(body=body, request_options=request_options)
        )

    async def list_network_migration_analyses(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationAnalysesRequest
            | NetworkMigrationListNetworkMigrationAnalysesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationAnalysesResponse:
        """Lists network migration analysis jobs for a specified execution. Returns information about analysis job
        status and results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_network_migration_analyses(body=body, request_options=request_options)
        )

    async def list_network_migration_analysis_results(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationAnalysisResultsRequest
            | NetworkMigrationListNetworkMigrationAnalysisResultsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationAnalysisResultsResponse:
        """Lists the results of network migration analyses, showing connectivity and compatibility findings for migrated
        resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_network_migration_analysis_results(
                body=body, request_options=request_options
            ),
        )

    async def list_network_migration_code_generation_segments(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest
            | NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationCodeGenerationSegmentsResponse:
        """Lists code generation segments, which represent individual infrastructure components generated as code
        templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_network_migration_code_generation_segments(
                body=body, request_options=request_options
            ),
        )

    async def list_network_migration_code_generations(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationCodeGenerationsRequest
            | NetworkMigrationListNetworkMigrationCodeGenerationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationCodeGenerationsResponse:
        """Lists network migration code generation jobs, which convert network mappings into infrastructure-as-code
        templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_network_migration_code_generations(
                body=body, request_options=request_options
            ),
        )

    async def list_network_migration_definitions(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationDefinitionsRequest
            | NetworkMigrationListNetworkMigrationDefinitionsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationDefinitionsResponse:
        """Lists all network migration definitions in the account, with optional filtering.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ``error`` is ``AccessDeniedException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_network_migration_definitions(body=body, request_options=request_options)
        )

    async def list_network_migration_deployed_stacks(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationDeployedStacksRequest
            | NetworkMigrationListNetworkMigrationDeployedStacksRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationDeployedStacksResponse:
        """Lists CloudFormation stacks that have been deployed as part of the network migration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_network_migration_deployed_stacks(
                body=body, request_options=request_options
            ),
        )

    async def list_network_migration_deployments(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationDeploymentsRequest
            | NetworkMigrationListNetworkMigrationDeploymentsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationDeployerJobResponse:
        """Lists network migration deployment jobs and their current status.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_network_migration_deployments(body=body, request_options=request_options)
        )

    async def list_network_migration_executions(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationExecutionsRequest
            | NetworkMigrationListNetworkMigrationExecutionsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationExecutionsResponse:
        """Lists network migration execution instances for a given definition, showing the status and progress of each
        execution.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ``error`` is ``AccessDeniedException |
                ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_network_migration_executions(body=body, request_options=request_options)
        )

    async def list_network_migration_mapper_segment_constructs(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequest
            | NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationMapperSegmentConstructsResponse:
        """Lists constructs within a mapper segment, representing individual infrastructure components like VPCs,
        subnets, or security groups.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_network_migration_mapper_segment_constructs(
                body=body, request_options=request_options
            ),
        )

    async def list_network_migration_mapper_segments(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMapperSegmentsRequest
            | NetworkMigrationListNetworkMigrationMapperSegmentsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationMapperSegmentsResponse:
        """Lists mapper segments, which represent logical groupings of network resources to be migrated together.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_network_migration_mapper_segments(
                body=body, request_options=request_options
            ),
        )

    async def list_network_migration_mapping_updates(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMappingUpdatesRequest
            | NetworkMigrationListNetworkMigrationMappingUpdatesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationMappingUpdatesResponse:
        """Lists mapping update jobs, which apply customer modifications to the generated network mappings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_network_migration_mapping_updates(
                body=body, request_options=request_options
            ),
        )

    async def list_network_migration_mappings(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMappingsRequest
            | NetworkMigrationListNetworkMigrationMappingsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNetworkMigrationMappingsResponse:
        """Lists network migration mapping jobs, which analyze and create relationships between source and target
        network resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_network_migration_mappings(body=body, request_options=request_options)
        )

    async def start_import_file_enrichment(
        self,
        *,
        body: (
            NetworkMigrationStartImportFileEnrichmentRequest
            | NetworkMigrationStartImportFileEnrichmentRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartImportFileEnrichmentResponse:
        """Starts an import file enrichment job to process and enrich network migration import files with additional
        metadata and IP assignment strategies.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | ThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_import_file_enrichment(body=body, request_options=request_options)
        )

    async def start_network_migration_analysis(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationAnalysisRequest
            | NetworkMigrationStartNetworkMigrationAnalysisRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartNetworkMigrationAnalysisResponse:
        """Starts a network migration analysis job to evaluate connectivity and compatibility of the migration mappings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_network_migration_analysis(body=body, request_options=request_options)
        )

    async def start_network_migration_code_generation(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationCodeGenerationRequest
            | NetworkMigrationStartNetworkMigrationCodeGenerationRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartNetworkMigrationCodeGenerationResponse:
        """Starts a code generation job to convert network migration mappings into infrastructure-as-code templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_network_migration_code_generation(
                body=body, request_options=request_options
            ),
        )

    async def start_network_migration_deployment(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationDeploymentRequest
            | NetworkMigrationStartNetworkMigrationDeploymentRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartNetworkMigrationDeployerJobResponse:
        """Starts a deployment job to create the target network infrastructure based on the generated code templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_network_migration_deployment(body=body, request_options=request_options)
        )

    async def start_network_migration_mapping(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationMappingRequest
            | NetworkMigrationStartNetworkMigrationMappingRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartNetworkMigrationMappingResponse:
        """Starts the network migration mapping process for a given network migration execution.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_network_migration_mapping(body=body, request_options=request_options)
        )

    async def start_network_migration_mapping_update(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationMappingUpdateRequest
            | NetworkMigrationStartNetworkMigrationMappingUpdateRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartNetworkMigrationMappingUpdateResponse:
        """Starts a job to apply customer modifications to network migration mappings, such as changing properties.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_network_migration_mapping_update(
                body=body, request_options=request_options
            ),
        )

    async def update_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationUpdateNetworkMigrationDefinitionRequest
            | NetworkMigrationUpdateNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NetworkMigrationDefinition:
        """Updates an existing network migration definition with new source or target configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_network_migration_definition(
                body=body, request_options=request_options
            ),
        )

    async def update_network_migration_mapper_segment(
        self,
        *,
        body: (
            NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest
            | NetworkMigrationUpdateNetworkMigrationMapperSegmentRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NetworkMigrationMapperSegment:
        """Updates a mapper segment's configuration, such as changing its scope tags.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_network_migration_mapper_segment(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncNetworkMigrationWithRawResponse:
        return self._with_raw_response


class NetworkMigrationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationCreateNetworkMigrationDefinitionRequest
            | NetworkMigrationCreateNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[NetworkMigrationDefinition, CreateNetworkMigrationDefinitionErrorBody]:
        """Creates a new network migration definition that specifies the source and target network configuration for a
        migration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/CreateNetworkMigrationDefinition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationCreateNetworkMigrationDefinitionRequest
                    | NetworkMigrationCreateNetworkMigrationDefinitionRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[NetworkMigrationDefinition],
            error_mapper=create_network_migration_definition_error_mapper,
            request_options=request_options,
        )

    def delete_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationDeleteNetworkMigrationDefinitionRequest
            | NetworkMigrationDeleteNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteNetworkMigrationDefinitionErrorBody]:
        """Deletes a network migration definition. This operation removes the migration definition and all associated
        metadata.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/DeleteNetworkMigrationDefinition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationDeleteNetworkMigrationDefinitionRequest
                    | NetworkMigrationDeleteNetworkMigrationDefinitionRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_network_migration_definition_error_mapper,
            request_options=request_options,
        )

    def get_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationGetNetworkMigrationDefinitionRequest
            | NetworkMigrationGetNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[NetworkMigrationDefinition, GetNetworkMigrationDefinitionErrorBody]:
        """Retrieves the details of a network migration definition including source and target configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/GetNetworkMigrationDefinition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationGetNetworkMigrationDefinitionRequest
                    | NetworkMigrationGetNetworkMigrationDefinitionRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[NetworkMigrationDefinition],
            error_mapper=get_network_migration_definition_error_mapper,
            request_options=request_options,
        )

    def get_network_migration_mapper_segment_construct(
        self,
        *,
        body: (
            NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest
            | NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        GetNetworkMigrationMapperSegmentConstructResponse, GetNetworkMigrationMapperSegmentConstructErrorBody
    ]:
        """Retrieves detailed information about a specific construct within a mapper segment, including its properties
        and configuration data.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/GetNetworkMigrationMapperSegmentConstruct"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest
                    | NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetNetworkMigrationMapperSegmentConstructResponse],
            error_mapper=get_network_migration_mapper_segment_construct_error_mapper,
            request_options=request_options,
        )

    def list_import_file_enrichments(
        self,
        *,
        body: (
            NetworkMigrationListImportFileEnrichmentsRequest
            | NetworkMigrationListImportFileEnrichmentsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImportFileEnrichmentsResponse, ListImportFileEnrichmentsErrorBody]:
        """Lists import file enrichment jobs with optional filtering by job IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListImportFileEnrichments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListImportFileEnrichmentsRequest
                    | NetworkMigrationListImportFileEnrichmentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListImportFileEnrichmentsResponse],
            error_mapper=list_import_file_enrichments_error_mapper,
            request_options=request_options,
        )

    def list_network_migration_analyses(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationAnalysesRequest
            | NetworkMigrationListNetworkMigrationAnalysesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationAnalysesResponse, ListNetworkMigrationAnalysesErrorBody]:
        """Lists network migration analysis jobs for a specified execution. Returns information about analysis job
        status and results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationAnalyses"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationAnalysesRequest
                    | NetworkMigrationListNetworkMigrationAnalysesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNetworkMigrationAnalysesResponse],
            error_mapper=list_network_migration_analyses_error_mapper,
            request_options=request_options,
        )

    def list_network_migration_analysis_results(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationAnalysisResultsRequest
            | NetworkMigrationListNetworkMigrationAnalysisResultsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationAnalysisResultsResponse, ListNetworkMigrationAnalysisResultsErrorBody]:
        """Lists the results of network migration analyses, showing connectivity and compatibility findings for migrated
        resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationAnalysisResults"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationAnalysisResultsRequest
                    | NetworkMigrationListNetworkMigrationAnalysisResultsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNetworkMigrationAnalysisResultsResponse],
            error_mapper=list_network_migration_analysis_results_error_mapper,
            request_options=request_options,
        )

    def list_network_migration_code_generation_segments(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest
            | NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListNetworkMigrationCodeGenerationSegmentsResponse, ListNetworkMigrationCodeGenerationSegmentsErrorBody
    ]:
        """Lists code generation segments, which represent individual infrastructure components generated as code
        templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationCodeGenerationSegments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest
                    | NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNetworkMigrationCodeGenerationSegmentsResponse],
            error_mapper=list_network_migration_code_generation_segments_error_mapper,
            request_options=request_options,
        )

    def list_network_migration_code_generations(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationCodeGenerationsRequest
            | NetworkMigrationListNetworkMigrationCodeGenerationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationCodeGenerationsResponse, ListNetworkMigrationCodeGenerationsErrorBody]:
        """Lists network migration code generation jobs, which convert network mappings into infrastructure-as-code
        templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationCodeGenerations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationCodeGenerationsRequest
                    | NetworkMigrationListNetworkMigrationCodeGenerationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNetworkMigrationCodeGenerationsResponse],
            error_mapper=list_network_migration_code_generations_error_mapper,
            request_options=request_options,
        )

    def list_network_migration_definitions(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationDefinitionsRequest
            | NetworkMigrationListNetworkMigrationDefinitionsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationDefinitionsResponse, ListNetworkMigrationDefinitionsErrorBody]:
        """Lists all network migration definitions in the account, with optional filtering.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationDefinitions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationDefinitionsRequest
                    | NetworkMigrationListNetworkMigrationDefinitionsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNetworkMigrationDefinitionsResponse],
            error_mapper=list_network_migration_definitions_error_mapper,
            request_options=request_options,
        )

    def list_network_migration_deployed_stacks(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationDeployedStacksRequest
            | NetworkMigrationListNetworkMigrationDeployedStacksRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationDeployedStacksResponse, ListNetworkMigrationDeployedStacksErrorBody]:
        """Lists CloudFormation stacks that have been deployed as part of the network migration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationDeployedStacks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationDeployedStacksRequest
                    | NetworkMigrationListNetworkMigrationDeployedStacksRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNetworkMigrationDeployedStacksResponse],
            error_mapper=list_network_migration_deployed_stacks_error_mapper,
            request_options=request_options,
        )

    def list_network_migration_deployments(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationDeploymentsRequest
            | NetworkMigrationListNetworkMigrationDeploymentsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationDeployerJobResponse, ListNetworkMigrationDeploymentsErrorBody]:
        """Lists network migration deployment jobs and their current status.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationDeployments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationDeploymentsRequest
                    | NetworkMigrationListNetworkMigrationDeploymentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNetworkMigrationDeployerJobResponse],
            error_mapper=list_network_migration_deployments_error_mapper,
            request_options=request_options,
        )

    def list_network_migration_executions(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationExecutionsRequest
            | NetworkMigrationListNetworkMigrationExecutionsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationExecutionsResponse, ListNetworkMigrationExecutionsErrorBody]:
        """Lists network migration execution instances for a given definition, showing the status and progress of each
        execution.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationExecutions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationExecutionsRequest
                    | NetworkMigrationListNetworkMigrationExecutionsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNetworkMigrationExecutionsResponse],
            error_mapper=list_network_migration_executions_error_mapper,
            request_options=request_options,
        )

    def list_network_migration_mapper_segment_constructs(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequest
            | NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListNetworkMigrationMapperSegmentConstructsResponse, ListNetworkMigrationMapperSegmentConstructsErrorBody
    ]:
        """Lists constructs within a mapper segment, representing individual infrastructure components like VPCs,
        subnets, or security groups.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationMapperSegmentConstructs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequest
                    | NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNetworkMigrationMapperSegmentConstructsResponse],
            error_mapper=list_network_migration_mapper_segment_constructs_error_mapper,
            request_options=request_options,
        )

    def list_network_migration_mapper_segments(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMapperSegmentsRequest
            | NetworkMigrationListNetworkMigrationMapperSegmentsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationMapperSegmentsResponse, ListNetworkMigrationMapperSegmentsErrorBody]:
        """Lists mapper segments, which represent logical groupings of network resources to be migrated together.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationMapperSegments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationMapperSegmentsRequest
                    | NetworkMigrationListNetworkMigrationMapperSegmentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNetworkMigrationMapperSegmentsResponse],
            error_mapper=list_network_migration_mapper_segments_error_mapper,
            request_options=request_options,
        )

    def list_network_migration_mapping_updates(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMappingUpdatesRequest
            | NetworkMigrationListNetworkMigrationMappingUpdatesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationMappingUpdatesResponse, ListNetworkMigrationMappingUpdatesErrorBody]:
        """Lists mapping update jobs, which apply customer modifications to the generated network mappings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationMappingUpdates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationMappingUpdatesRequest
                    | NetworkMigrationListNetworkMigrationMappingUpdatesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNetworkMigrationMappingUpdatesResponse],
            error_mapper=list_network_migration_mapping_updates_error_mapper,
            request_options=request_options,
        )

    def list_network_migration_mappings(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMappingsRequest
            | NetworkMigrationListNetworkMigrationMappingsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationMappingsResponse, ListNetworkMigrationMappingsErrorBody]:
        """Lists network migration mapping jobs, which analyze and create relationships between source and target
        network resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationMappings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationMappingsRequest
                    | NetworkMigrationListNetworkMigrationMappingsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNetworkMigrationMappingsResponse],
            error_mapper=list_network_migration_mappings_error_mapper,
            request_options=request_options,
        )

    def start_import_file_enrichment(
        self,
        *,
        body: (
            NetworkMigrationStartImportFileEnrichmentRequest
            | NetworkMigrationStartImportFileEnrichmentRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartImportFileEnrichmentResponse, StartImportFileEnrichmentErrorBody]:
        """Starts an import file enrichment job to process and enrich network migration import files with additional
        metadata and IP assignment strategies.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/StartImportFileEnrichment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationStartImportFileEnrichmentRequest
                    | NetworkMigrationStartImportFileEnrichmentRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartImportFileEnrichmentResponse],
            error_mapper=start_import_file_enrichment_error_mapper,
            request_options=request_options,
        )

    def start_network_migration_analysis(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationAnalysisRequest
            | NetworkMigrationStartNetworkMigrationAnalysisRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNetworkMigrationAnalysisResponse, StartNetworkMigrationAnalysisErrorBody]:
        """Starts a network migration analysis job to evaluate connectivity and compatibility of the migration mappings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/StartNetworkMigrationAnalysis"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationStartNetworkMigrationAnalysisRequest
                    | NetworkMigrationStartNetworkMigrationAnalysisRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartNetworkMigrationAnalysisResponse],
            error_mapper=start_network_migration_analysis_error_mapper,
            request_options=request_options,
        )

    def start_network_migration_code_generation(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationCodeGenerationRequest
            | NetworkMigrationStartNetworkMigrationCodeGenerationRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNetworkMigrationCodeGenerationResponse, StartNetworkMigrationCodeGenerationErrorBody]:
        """Starts a code generation job to convert network migration mappings into infrastructure-as-code templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/StartNetworkMigrationCodeGeneration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationStartNetworkMigrationCodeGenerationRequest
                    | NetworkMigrationStartNetworkMigrationCodeGenerationRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartNetworkMigrationCodeGenerationResponse],
            error_mapper=start_network_migration_code_generation_error_mapper,
            request_options=request_options,
        )

    def start_network_migration_deployment(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationDeploymentRequest
            | NetworkMigrationStartNetworkMigrationDeploymentRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNetworkMigrationDeployerJobResponse, StartNetworkMigrationDeploymentErrorBody]:
        """Starts a deployment job to create the target network infrastructure based on the generated code templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/StartNetworkMigrationDeployment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationStartNetworkMigrationDeploymentRequest
                    | NetworkMigrationStartNetworkMigrationDeploymentRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartNetworkMigrationDeployerJobResponse],
            error_mapper=start_network_migration_deployment_error_mapper,
            request_options=request_options,
        )

    def start_network_migration_mapping(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationMappingRequest
            | NetworkMigrationStartNetworkMigrationMappingRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNetworkMigrationMappingResponse, StartNetworkMigrationMappingErrorBody]:
        """Starts the network migration mapping process for a given network migration execution.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/StartNetworkMigrationMapping"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationStartNetworkMigrationMappingRequest
                    | NetworkMigrationStartNetworkMigrationMappingRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartNetworkMigrationMappingResponse],
            error_mapper=start_network_migration_mapping_error_mapper,
            request_options=request_options,
        )

    def start_network_migration_mapping_update(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationMappingUpdateRequest
            | NetworkMigrationStartNetworkMigrationMappingUpdateRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNetworkMigrationMappingUpdateResponse, StartNetworkMigrationMappingUpdateErrorBody]:
        """Starts a job to apply customer modifications to network migration mappings, such as changing properties.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/StartNetworkMigrationMappingUpdate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationStartNetworkMigrationMappingUpdateRequest
                    | NetworkMigrationStartNetworkMigrationMappingUpdateRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartNetworkMigrationMappingUpdateResponse],
            error_mapper=start_network_migration_mapping_update_error_mapper,
            request_options=request_options,
        )

    def update_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationUpdateNetworkMigrationDefinitionRequest
            | NetworkMigrationUpdateNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[NetworkMigrationDefinition, UpdateNetworkMigrationDefinitionErrorBody]:
        """Updates an existing network migration definition with new source or target configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/UpdateNetworkMigrationDefinition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationUpdateNetworkMigrationDefinitionRequest
                    | NetworkMigrationUpdateNetworkMigrationDefinitionRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[NetworkMigrationDefinition],
            error_mapper=update_network_migration_definition_error_mapper,
            request_options=request_options,
        )

    def update_network_migration_mapper_segment(
        self,
        *,
        body: (
            NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest
            | NetworkMigrationUpdateNetworkMigrationMapperSegmentRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[NetworkMigrationMapperSegment, UpdateNetworkMigrationMapperSegmentErrorBody]:
        """Updates a mapper segment's configuration, such as changing its scope tags.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/UpdateNetworkMigrationMapperSegment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest
                    | NetworkMigrationUpdateNetworkMigrationMapperSegmentRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[NetworkMigrationMapperSegment],
            error_mapper=update_network_migration_mapper_segment_error_mapper,
            request_options=request_options,
        )


class AsyncNetworkMigrationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationCreateNetworkMigrationDefinitionRequest
            | NetworkMigrationCreateNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[NetworkMigrationDefinition, CreateNetworkMigrationDefinitionErrorBody]:
        """Creates a new network migration definition that specifies the source and target network configuration for a
        migration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/CreateNetworkMigrationDefinition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationCreateNetworkMigrationDefinitionRequest
                    | NetworkMigrationCreateNetworkMigrationDefinitionRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[NetworkMigrationDefinition],
            error_mapper=create_network_migration_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationDeleteNetworkMigrationDefinitionRequest
            | NetworkMigrationDeleteNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteNetworkMigrationDefinitionErrorBody]:
        """Deletes a network migration definition. This operation removes the migration definition and all associated
        metadata.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/DeleteNetworkMigrationDefinition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationDeleteNetworkMigrationDefinitionRequest
                    | NetworkMigrationDeleteNetworkMigrationDefinitionRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_network_migration_definition_error_mapper,
            request_options=request_options,
        )

    async def get_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationGetNetworkMigrationDefinitionRequest
            | NetworkMigrationGetNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[NetworkMigrationDefinition, GetNetworkMigrationDefinitionErrorBody]:
        """Retrieves the details of a network migration definition including source and target configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/GetNetworkMigrationDefinition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationGetNetworkMigrationDefinitionRequest
                    | NetworkMigrationGetNetworkMigrationDefinitionRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[NetworkMigrationDefinition],
            error_mapper=get_network_migration_definition_error_mapper,
            request_options=request_options,
        )

    async def get_network_migration_mapper_segment_construct(
        self,
        *,
        body: (
            NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest
            | NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        GetNetworkMigrationMapperSegmentConstructResponse, GetNetworkMigrationMapperSegmentConstructErrorBody
    ]:
        """Retrieves detailed information about a specific construct within a mapper segment, including its properties
        and configuration data.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/GetNetworkMigrationMapperSegmentConstruct"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequest
                    | NetworkMigrationGetNetworkMigrationMapperSegmentConstructRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetNetworkMigrationMapperSegmentConstructResponse],
            error_mapper=get_network_migration_mapper_segment_construct_error_mapper,
            request_options=request_options,
        )

    async def list_import_file_enrichments(
        self,
        *,
        body: (
            NetworkMigrationListImportFileEnrichmentsRequest
            | NetworkMigrationListImportFileEnrichmentsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImportFileEnrichmentsResponse, ListImportFileEnrichmentsErrorBody]:
        """Lists import file enrichment jobs with optional filtering by job IDs.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListImportFileEnrichments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListImportFileEnrichmentsRequest
                    | NetworkMigrationListImportFileEnrichmentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListImportFileEnrichmentsResponse],
            error_mapper=list_import_file_enrichments_error_mapper,
            request_options=request_options,
        )

    async def list_network_migration_analyses(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationAnalysesRequest
            | NetworkMigrationListNetworkMigrationAnalysesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationAnalysesResponse, ListNetworkMigrationAnalysesErrorBody]:
        """Lists network migration analysis jobs for a specified execution. Returns information about analysis job
        status and results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationAnalyses"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationAnalysesRequest
                    | NetworkMigrationListNetworkMigrationAnalysesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNetworkMigrationAnalysesResponse],
            error_mapper=list_network_migration_analyses_error_mapper,
            request_options=request_options,
        )

    async def list_network_migration_analysis_results(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationAnalysisResultsRequest
            | NetworkMigrationListNetworkMigrationAnalysisResultsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationAnalysisResultsResponse, ListNetworkMigrationAnalysisResultsErrorBody]:
        """Lists the results of network migration analyses, showing connectivity and compatibility findings for migrated
        resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationAnalysisResults"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationAnalysisResultsRequest
                    | NetworkMigrationListNetworkMigrationAnalysisResultsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNetworkMigrationAnalysisResultsResponse],
            error_mapper=list_network_migration_analysis_results_error_mapper,
            request_options=request_options,
        )

    async def list_network_migration_code_generation_segments(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest
            | NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListNetworkMigrationCodeGenerationSegmentsResponse, ListNetworkMigrationCodeGenerationSegmentsErrorBody
    ]:
        """Lists code generation segments, which represent individual infrastructure components generated as code
        templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationCodeGenerationSegments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequest
                    | NetworkMigrationListNetworkMigrationCodeGenerationSegmentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNetworkMigrationCodeGenerationSegmentsResponse],
            error_mapper=list_network_migration_code_generation_segments_error_mapper,
            request_options=request_options,
        )

    async def list_network_migration_code_generations(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationCodeGenerationsRequest
            | NetworkMigrationListNetworkMigrationCodeGenerationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationCodeGenerationsResponse, ListNetworkMigrationCodeGenerationsErrorBody]:
        """Lists network migration code generation jobs, which convert network mappings into infrastructure-as-code
        templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationCodeGenerations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationCodeGenerationsRequest
                    | NetworkMigrationListNetworkMigrationCodeGenerationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNetworkMigrationCodeGenerationsResponse],
            error_mapper=list_network_migration_code_generations_error_mapper,
            request_options=request_options,
        )

    async def list_network_migration_definitions(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationDefinitionsRequest
            | NetworkMigrationListNetworkMigrationDefinitionsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationDefinitionsResponse, ListNetworkMigrationDefinitionsErrorBody]:
        """Lists all network migration definitions in the account, with optional filtering.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationDefinitions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationDefinitionsRequest
                    | NetworkMigrationListNetworkMigrationDefinitionsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNetworkMigrationDefinitionsResponse],
            error_mapper=list_network_migration_definitions_error_mapper,
            request_options=request_options,
        )

    async def list_network_migration_deployed_stacks(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationDeployedStacksRequest
            | NetworkMigrationListNetworkMigrationDeployedStacksRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationDeployedStacksResponse, ListNetworkMigrationDeployedStacksErrorBody]:
        """Lists CloudFormation stacks that have been deployed as part of the network migration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationDeployedStacks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationDeployedStacksRequest
                    | NetworkMigrationListNetworkMigrationDeployedStacksRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNetworkMigrationDeployedStacksResponse],
            error_mapper=list_network_migration_deployed_stacks_error_mapper,
            request_options=request_options,
        )

    async def list_network_migration_deployments(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationDeploymentsRequest
            | NetworkMigrationListNetworkMigrationDeploymentsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationDeployerJobResponse, ListNetworkMigrationDeploymentsErrorBody]:
        """Lists network migration deployment jobs and their current status.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationDeployments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationDeploymentsRequest
                    | NetworkMigrationListNetworkMigrationDeploymentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNetworkMigrationDeployerJobResponse],
            error_mapper=list_network_migration_deployments_error_mapper,
            request_options=request_options,
        )

    async def list_network_migration_executions(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationExecutionsRequest
            | NetworkMigrationListNetworkMigrationExecutionsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationExecutionsResponse, ListNetworkMigrationExecutionsErrorBody]:
        """Lists network migration execution instances for a given definition, showing the status and progress of each
        execution.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationExecutions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationExecutionsRequest
                    | NetworkMigrationListNetworkMigrationExecutionsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNetworkMigrationExecutionsResponse],
            error_mapper=list_network_migration_executions_error_mapper,
            request_options=request_options,
        )

    async def list_network_migration_mapper_segment_constructs(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequest
            | NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListNetworkMigrationMapperSegmentConstructsResponse, ListNetworkMigrationMapperSegmentConstructsErrorBody
    ]:
        """Lists constructs within a mapper segment, representing individual infrastructure components like VPCs,
        subnets, or security groups.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationMapperSegmentConstructs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequest
                    | NetworkMigrationListNetworkMigrationMapperSegmentConstructsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNetworkMigrationMapperSegmentConstructsResponse],
            error_mapper=list_network_migration_mapper_segment_constructs_error_mapper,
            request_options=request_options,
        )

    async def list_network_migration_mapper_segments(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMapperSegmentsRequest
            | NetworkMigrationListNetworkMigrationMapperSegmentsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationMapperSegmentsResponse, ListNetworkMigrationMapperSegmentsErrorBody]:
        """Lists mapper segments, which represent logical groupings of network resources to be migrated together.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationMapperSegments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationMapperSegmentsRequest
                    | NetworkMigrationListNetworkMigrationMapperSegmentsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNetworkMigrationMapperSegmentsResponse],
            error_mapper=list_network_migration_mapper_segments_error_mapper,
            request_options=request_options,
        )

    async def list_network_migration_mapping_updates(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMappingUpdatesRequest
            | NetworkMigrationListNetworkMigrationMappingUpdatesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationMappingUpdatesResponse, ListNetworkMigrationMappingUpdatesErrorBody]:
        """Lists mapping update jobs, which apply customer modifications to the generated network mappings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationMappingUpdates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationMappingUpdatesRequest
                    | NetworkMigrationListNetworkMigrationMappingUpdatesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNetworkMigrationMappingUpdatesResponse],
            error_mapper=list_network_migration_mapping_updates_error_mapper,
            request_options=request_options,
        )

    async def list_network_migration_mappings(
        self,
        *,
        body: (
            NetworkMigrationListNetworkMigrationMappingsRequest
            | NetworkMigrationListNetworkMigrationMappingsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkMigrationMappingsResponse, ListNetworkMigrationMappingsErrorBody]:
        """Lists network migration mapping jobs, which analyze and create relationships between source and target
        network resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/ListNetworkMigrationMappings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationListNetworkMigrationMappingsRequest
                    | NetworkMigrationListNetworkMigrationMappingsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNetworkMigrationMappingsResponse],
            error_mapper=list_network_migration_mappings_error_mapper,
            request_options=request_options,
        )

    async def start_import_file_enrichment(
        self,
        *,
        body: (
            NetworkMigrationStartImportFileEnrichmentRequest
            | NetworkMigrationStartImportFileEnrichmentRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartImportFileEnrichmentResponse, StartImportFileEnrichmentErrorBody]:
        """Starts an import file enrichment job to process and enrich network migration import files with additional
        metadata and IP assignment strategies.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/StartImportFileEnrichment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationStartImportFileEnrichmentRequest
                    | NetworkMigrationStartImportFileEnrichmentRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartImportFileEnrichmentResponse],
            error_mapper=start_import_file_enrichment_error_mapper,
            request_options=request_options,
        )

    async def start_network_migration_analysis(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationAnalysisRequest
            | NetworkMigrationStartNetworkMigrationAnalysisRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNetworkMigrationAnalysisResponse, StartNetworkMigrationAnalysisErrorBody]:
        """Starts a network migration analysis job to evaluate connectivity and compatibility of the migration mappings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/StartNetworkMigrationAnalysis"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationStartNetworkMigrationAnalysisRequest
                    | NetworkMigrationStartNetworkMigrationAnalysisRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartNetworkMigrationAnalysisResponse],
            error_mapper=start_network_migration_analysis_error_mapper,
            request_options=request_options,
        )

    async def start_network_migration_code_generation(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationCodeGenerationRequest
            | NetworkMigrationStartNetworkMigrationCodeGenerationRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNetworkMigrationCodeGenerationResponse, StartNetworkMigrationCodeGenerationErrorBody]:
        """Starts a code generation job to convert network migration mappings into infrastructure-as-code templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/StartNetworkMigrationCodeGeneration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationStartNetworkMigrationCodeGenerationRequest
                    | NetworkMigrationStartNetworkMigrationCodeGenerationRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartNetworkMigrationCodeGenerationResponse],
            error_mapper=start_network_migration_code_generation_error_mapper,
            request_options=request_options,
        )

    async def start_network_migration_deployment(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationDeploymentRequest
            | NetworkMigrationStartNetworkMigrationDeploymentRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNetworkMigrationDeployerJobResponse, StartNetworkMigrationDeploymentErrorBody]:
        """Starts a deployment job to create the target network infrastructure based on the generated code templates.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/StartNetworkMigrationDeployment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationStartNetworkMigrationDeploymentRequest
                    | NetworkMigrationStartNetworkMigrationDeploymentRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartNetworkMigrationDeployerJobResponse],
            error_mapper=start_network_migration_deployment_error_mapper,
            request_options=request_options,
        )

    async def start_network_migration_mapping(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationMappingRequest
            | NetworkMigrationStartNetworkMigrationMappingRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNetworkMigrationMappingResponse, StartNetworkMigrationMappingErrorBody]:
        """Starts the network migration mapping process for a given network migration execution.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/StartNetworkMigrationMapping"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationStartNetworkMigrationMappingRequest
                    | NetworkMigrationStartNetworkMigrationMappingRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartNetworkMigrationMappingResponse],
            error_mapper=start_network_migration_mapping_error_mapper,
            request_options=request_options,
        )

    async def start_network_migration_mapping_update(
        self,
        *,
        body: (
            NetworkMigrationStartNetworkMigrationMappingUpdateRequest
            | NetworkMigrationStartNetworkMigrationMappingUpdateRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNetworkMigrationMappingUpdateResponse, StartNetworkMigrationMappingUpdateErrorBody]:
        """Starts a job to apply customer modifications to network migration mappings, such as changing properties.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/StartNetworkMigrationMappingUpdate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationStartNetworkMigrationMappingUpdateRequest
                    | NetworkMigrationStartNetworkMigrationMappingUpdateRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartNetworkMigrationMappingUpdateResponse],
            error_mapper=start_network_migration_mapping_update_error_mapper,
            request_options=request_options,
        )

    async def update_network_migration_definition(
        self,
        *,
        body: (
            NetworkMigrationUpdateNetworkMigrationDefinitionRequest
            | NetworkMigrationUpdateNetworkMigrationDefinitionRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[NetworkMigrationDefinition, UpdateNetworkMigrationDefinitionErrorBody]:
        """Updates an existing network migration definition with new source or target configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/UpdateNetworkMigrationDefinition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationUpdateNetworkMigrationDefinitionRequest
                    | NetworkMigrationUpdateNetworkMigrationDefinitionRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[NetworkMigrationDefinition],
            error_mapper=update_network_migration_definition_error_mapper,
            request_options=request_options,
        )

    async def update_network_migration_mapper_segment(
        self,
        *,
        body: (
            NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest
            | NetworkMigrationUpdateNetworkMigrationMapperSegmentRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[NetworkMigrationMapperSegment, UpdateNetworkMigrationMapperSegmentErrorBody]:
        """Updates a mapper segment's configuration, such as changing its scope tags.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/network-migration/UpdateNetworkMigrationMapperSegment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkMigrationUpdateNetworkMigrationMapperSegmentRequest
                    | NetworkMigrationUpdateNetworkMigrationMapperSegmentRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[NetworkMigrationMapperSegment],
            error_mapper=update_network_migration_mapper_segment_error_mapper,
            request_options=request_options,
        )
