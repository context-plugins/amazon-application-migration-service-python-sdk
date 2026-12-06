from .archive_application_error import ArchiveApplicationErrorBody, archive_application_error_mapper
from .archive_wave_error import ArchiveWaveErrorBody, archive_wave_error_mapper
from .associate_applications_error import AssociateApplicationsErrorBody, associate_applications_error_mapper
from .associate_source_servers_error import AssociateSourceServersErrorBody, associate_source_servers_error_mapper
from .change_server_life_cycle_state_error import (
    ChangeServerLifeCycleStateErrorBody,
    change_server_life_cycle_state_error_mapper,
)
from .create_application_error import CreateApplicationErrorBody, create_application_error_mapper
from .create_connector_error import CreateConnectorErrorBody, create_connector_error_mapper
from .create_launch_configuration_template_error import (
    CreateLaunchConfigurationTemplateErrorBody,
    create_launch_configuration_template_error_mapper,
)
from .create_network_migration_definition_error import (
    CreateNetworkMigrationDefinitionErrorBody,
    create_network_migration_definition_error_mapper,
)
from .create_replication_configuration_template_error import (
    CreateReplicationConfigurationTemplateErrorBody,
    create_replication_configuration_template_error_mapper,
)
from .create_wave_error import CreateWaveErrorBody, create_wave_error_mapper
from .delete_application_error import DeleteApplicationErrorBody, delete_application_error_mapper
from .delete_connector_error import DeleteConnectorErrorBody, delete_connector_error_mapper
from .delete_job_error import DeleteJobErrorBody, delete_job_error_mapper
from .delete_launch_configuration_template_error import (
    DeleteLaunchConfigurationTemplateErrorBody,
    delete_launch_configuration_template_error_mapper,
)
from .delete_network_migration_definition_error import (
    DeleteNetworkMigrationDefinitionErrorBody,
    delete_network_migration_definition_error_mapper,
)
from .delete_replication_configuration_template_error import (
    DeleteReplicationConfigurationTemplateErrorBody,
    delete_replication_configuration_template_error_mapper,
)
from .delete_source_server_error import DeleteSourceServerErrorBody, delete_source_server_error_mapper
from .delete_vcenter_client_error import DeleteVcenterClientErrorBody, delete_vcenter_client_error_mapper
from .delete_wave_error import DeleteWaveErrorBody, delete_wave_error_mapper
from .describe_job_log_items_error import DescribeJobLogItemsErrorBody, describe_job_log_items_error_mapper
from .describe_jobs_error import DescribeJobsErrorBody, describe_jobs_error_mapper
from .describe_launch_configuration_templates_error import (
    DescribeLaunchConfigurationTemplatesErrorBody,
    describe_launch_configuration_templates_error_mapper,
)
from .describe_replication_configuration_templates_error import (
    DescribeReplicationConfigurationTemplatesErrorBody,
    describe_replication_configuration_templates_error_mapper,
)
from .describe_source_servers_error import DescribeSourceServersErrorBody, describe_source_servers_error_mapper
from .describe_vcenter_clients_error import DescribeVcenterClientsErrorBody, describe_vcenter_clients_error_mapper
from .disassociate_applications_error import DisassociateApplicationsErrorBody, disassociate_applications_error_mapper
from .disassociate_source_servers_error import (
    DisassociateSourceServersErrorBody,
    disassociate_source_servers_error_mapper,
)
from .disconnect_from_service_error import DisconnectFromServiceErrorBody, disconnect_from_service_error_mapper
from .finalize_cutover_error import FinalizeCutoverErrorBody, finalize_cutover_error_mapper
from .get_launch_configuration_error import GetLaunchConfigurationErrorBody, get_launch_configuration_error_mapper
from .get_network_migration_definition_error import (
    GetNetworkMigrationDefinitionErrorBody,
    get_network_migration_definition_error_mapper,
)
from .get_network_migration_mapper_segment_construct_error import (
    GetNetworkMigrationMapperSegmentConstructErrorBody,
    get_network_migration_mapper_segment_construct_error_mapper,
)
from .get_replication_configuration_error import (
    GetReplicationConfigurationErrorBody,
    get_replication_configuration_error_mapper,
)
from .initialize_service_error import InitializeServiceErrorBody, initialize_service_error_mapper
from .list_applications_error import ListApplicationsErrorBody, list_applications_error_mapper
from .list_connectors_error import ListConnectorsErrorBody, list_connectors_error_mapper
from .list_export_errors_error import ListExportErrorsErrorBody, list_export_errors_error_mapper
from .list_exports_error import ListExportsErrorBody, list_exports_error_mapper
from .list_import_errors_error import ListImportErrorsErrorBody, list_import_errors_error_mapper
from .list_import_file_enrichments_error import (
    ListImportFileEnrichmentsErrorBody,
    list_import_file_enrichments_error_mapper,
)
from .list_imports_error import ListImportsErrorBody, list_imports_error_mapper
from .list_managed_accounts_error import ListManagedAccountsErrorBody, list_managed_accounts_error_mapper
from .list_network_migration_analyses_error import (
    ListNetworkMigrationAnalysesErrorBody,
    list_network_migration_analyses_error_mapper,
)
from .list_network_migration_analysis_results_error import (
    ListNetworkMigrationAnalysisResultsErrorBody,
    list_network_migration_analysis_results_error_mapper,
)
from .list_network_migration_code_generation_segments_error import (
    ListNetworkMigrationCodeGenerationSegmentsErrorBody,
    list_network_migration_code_generation_segments_error_mapper,
)
from .list_network_migration_code_generations_error import (
    ListNetworkMigrationCodeGenerationsErrorBody,
    list_network_migration_code_generations_error_mapper,
)
from .list_network_migration_definitions_error import (
    ListNetworkMigrationDefinitionsErrorBody,
    list_network_migration_definitions_error_mapper,
)
from .list_network_migration_deployed_stacks_error import (
    ListNetworkMigrationDeployedStacksErrorBody,
    list_network_migration_deployed_stacks_error_mapper,
)
from .list_network_migration_deployments_error import (
    ListNetworkMigrationDeploymentsErrorBody,
    list_network_migration_deployments_error_mapper,
)
from .list_network_migration_executions_error import (
    ListNetworkMigrationExecutionsErrorBody,
    list_network_migration_executions_error_mapper,
)
from .list_network_migration_mapper_segment_constructs_error import (
    ListNetworkMigrationMapperSegmentConstructsErrorBody,
    list_network_migration_mapper_segment_constructs_error_mapper,
)
from .list_network_migration_mapper_segments_error import (
    ListNetworkMigrationMapperSegmentsErrorBody,
    list_network_migration_mapper_segments_error_mapper,
)
from .list_network_migration_mapping_updates_error import (
    ListNetworkMigrationMappingUpdatesErrorBody,
    list_network_migration_mapping_updates_error_mapper,
)
from .list_network_migration_mappings_error import (
    ListNetworkMigrationMappingsErrorBody,
    list_network_migration_mappings_error_mapper,
)
from .list_source_server_actions_error import ListSourceServerActionsErrorBody, list_source_server_actions_error_mapper
from .list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from .list_template_actions_error import ListTemplateActionsErrorBody, list_template_actions_error_mapper
from .list_waves_error import ListWavesErrorBody, list_waves_error_mapper
from .mark_as_archived_error import MarkAsArchivedErrorBody, mark_as_archived_error_mapper
from .pause_replication_error import PauseReplicationErrorBody, pause_replication_error_mapper
from .put_source_server_action_error import PutSourceServerActionErrorBody, put_source_server_action_error_mapper
from .put_template_action_error import PutTemplateActionErrorBody, put_template_action_error_mapper
from .remove_source_server_action_error import (
    RemoveSourceServerActionErrorBody,
    remove_source_server_action_error_mapper,
)
from .remove_template_action_error import RemoveTemplateActionErrorBody, remove_template_action_error_mapper
from .resume_replication_error import ResumeReplicationErrorBody, resume_replication_error_mapper
from .retry_data_replication_error import RetryDataReplicationErrorBody, retry_data_replication_error_mapper
from .start_cutover_error import StartCutoverErrorBody, start_cutover_error_mapper
from .start_export_error import StartExportErrorBody, start_export_error_mapper
from .start_import_error import StartImportErrorBody, start_import_error_mapper
from .start_import_file_enrichment_error import (
    StartImportFileEnrichmentErrorBody,
    start_import_file_enrichment_error_mapper,
)
from .start_network_migration_analysis_error import (
    StartNetworkMigrationAnalysisErrorBody,
    start_network_migration_analysis_error_mapper,
)
from .start_network_migration_code_generation_error import (
    StartNetworkMigrationCodeGenerationErrorBody,
    start_network_migration_code_generation_error_mapper,
)
from .start_network_migration_deployment_error import (
    StartNetworkMigrationDeploymentErrorBody,
    start_network_migration_deployment_error_mapper,
)
from .start_network_migration_mapping_error import (
    StartNetworkMigrationMappingErrorBody,
    start_network_migration_mapping_error_mapper,
)
from .start_network_migration_mapping_update_error import (
    StartNetworkMigrationMappingUpdateErrorBody,
    start_network_migration_mapping_update_error_mapper,
)
from .start_replication_error import StartReplicationErrorBody, start_replication_error_mapper
from .start_test_error import StartTestErrorBody, start_test_error_mapper
from .stop_replication_error import StopReplicationErrorBody, stop_replication_error_mapper
from .tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from .terminate_target_instances_error import TerminateTargetInstancesErrorBody, terminate_target_instances_error_mapper
from .unarchive_application_error import UnarchiveApplicationErrorBody, unarchive_application_error_mapper
from .unarchive_wave_error import UnarchiveWaveErrorBody, unarchive_wave_error_mapper
from .untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from .update_application_error import UpdateApplicationErrorBody, update_application_error_mapper
from .update_connector_error import UpdateConnectorErrorBody, update_connector_error_mapper
from .update_launch_configuration_error import (
    UpdateLaunchConfigurationErrorBody,
    update_launch_configuration_error_mapper,
)
from .update_launch_configuration_template_error import (
    UpdateLaunchConfigurationTemplateErrorBody,
    update_launch_configuration_template_error_mapper,
)
from .update_network_migration_definition_error import (
    UpdateNetworkMigrationDefinitionErrorBody,
    update_network_migration_definition_error_mapper,
)
from .update_network_migration_mapper_segment_error import (
    UpdateNetworkMigrationMapperSegmentErrorBody,
    update_network_migration_mapper_segment_error_mapper,
)
from .update_replication_configuration_error import (
    UpdateReplicationConfigurationErrorBody,
    update_replication_configuration_error_mapper,
)
from .update_replication_configuration_template_error import (
    UpdateReplicationConfigurationTemplateErrorBody,
    update_replication_configuration_template_error_mapper,
)
from .update_source_server_error import UpdateSourceServerErrorBody, update_source_server_error_mapper
from .update_source_server_replication_type_error import (
    UpdateSourceServerReplicationTypeErrorBody,
    update_source_server_replication_type_error_mapper,
)
from .update_wave_error import UpdateWaveErrorBody, update_wave_error_mapper

__all__ = [
    "ArchiveApplicationErrorBody",
    "ArchiveWaveErrorBody",
    "AssociateApplicationsErrorBody",
    "AssociateSourceServersErrorBody",
    "ChangeServerLifeCycleStateErrorBody",
    "CreateApplicationErrorBody",
    "CreateConnectorErrorBody",
    "CreateLaunchConfigurationTemplateErrorBody",
    "CreateNetworkMigrationDefinitionErrorBody",
    "CreateReplicationConfigurationTemplateErrorBody",
    "CreateWaveErrorBody",
    "DeleteApplicationErrorBody",
    "DeleteConnectorErrorBody",
    "DeleteJobErrorBody",
    "DeleteLaunchConfigurationTemplateErrorBody",
    "DeleteNetworkMigrationDefinitionErrorBody",
    "DeleteReplicationConfigurationTemplateErrorBody",
    "DeleteSourceServerErrorBody",
    "DeleteVcenterClientErrorBody",
    "DeleteWaveErrorBody",
    "DescribeJobLogItemsErrorBody",
    "DescribeJobsErrorBody",
    "DescribeLaunchConfigurationTemplatesErrorBody",
    "DescribeReplicationConfigurationTemplatesErrorBody",
    "DescribeSourceServersErrorBody",
    "DescribeVcenterClientsErrorBody",
    "DisassociateApplicationsErrorBody",
    "DisassociateSourceServersErrorBody",
    "DisconnectFromServiceErrorBody",
    "FinalizeCutoverErrorBody",
    "GetLaunchConfigurationErrorBody",
    "GetNetworkMigrationDefinitionErrorBody",
    "GetNetworkMigrationMapperSegmentConstructErrorBody",
    "GetReplicationConfigurationErrorBody",
    "InitializeServiceErrorBody",
    "ListApplicationsErrorBody",
    "ListConnectorsErrorBody",
    "ListExportErrorsErrorBody",
    "ListExportsErrorBody",
    "ListImportErrorsErrorBody",
    "ListImportFileEnrichmentsErrorBody",
    "ListImportsErrorBody",
    "ListManagedAccountsErrorBody",
    "ListNetworkMigrationAnalysesErrorBody",
    "ListNetworkMigrationAnalysisResultsErrorBody",
    "ListNetworkMigrationCodeGenerationSegmentsErrorBody",
    "ListNetworkMigrationCodeGenerationsErrorBody",
    "ListNetworkMigrationDefinitionsErrorBody",
    "ListNetworkMigrationDeployedStacksErrorBody",
    "ListNetworkMigrationDeploymentsErrorBody",
    "ListNetworkMigrationExecutionsErrorBody",
    "ListNetworkMigrationMapperSegmentConstructsErrorBody",
    "ListNetworkMigrationMapperSegmentsErrorBody",
    "ListNetworkMigrationMappingUpdatesErrorBody",
    "ListNetworkMigrationMappingsErrorBody",
    "ListSourceServerActionsErrorBody",
    "ListTagsForResourceErrorBody",
    "ListTemplateActionsErrorBody",
    "ListWavesErrorBody",
    "MarkAsArchivedErrorBody",
    "PauseReplicationErrorBody",
    "PutSourceServerActionErrorBody",
    "PutTemplateActionErrorBody",
    "RemoveSourceServerActionErrorBody",
    "RemoveTemplateActionErrorBody",
    "ResumeReplicationErrorBody",
    "RetryDataReplicationErrorBody",
    "StartCutoverErrorBody",
    "StartExportErrorBody",
    "StartImportErrorBody",
    "StartImportFileEnrichmentErrorBody",
    "StartNetworkMigrationAnalysisErrorBody",
    "StartNetworkMigrationCodeGenerationErrorBody",
    "StartNetworkMigrationDeploymentErrorBody",
    "StartNetworkMigrationMappingErrorBody",
    "StartNetworkMigrationMappingUpdateErrorBody",
    "StartReplicationErrorBody",
    "StartTestErrorBody",
    "StopReplicationErrorBody",
    "TagResourceErrorBody",
    "TerminateTargetInstancesErrorBody",
    "UnarchiveApplicationErrorBody",
    "UnarchiveWaveErrorBody",
    "UntagResourceErrorBody",
    "UpdateApplicationErrorBody",
    "UpdateConnectorErrorBody",
    "UpdateLaunchConfigurationErrorBody",
    "UpdateLaunchConfigurationTemplateErrorBody",
    "UpdateNetworkMigrationDefinitionErrorBody",
    "UpdateNetworkMigrationMapperSegmentErrorBody",
    "UpdateReplicationConfigurationErrorBody",
    "UpdateReplicationConfigurationTemplateErrorBody",
    "UpdateSourceServerErrorBody",
    "UpdateSourceServerReplicationTypeErrorBody",
    "UpdateWaveErrorBody",
    "archive_application_error_mapper",
    "archive_wave_error_mapper",
    "associate_applications_error_mapper",
    "associate_source_servers_error_mapper",
    "change_server_life_cycle_state_error_mapper",
    "create_application_error_mapper",
    "create_connector_error_mapper",
    "create_launch_configuration_template_error_mapper",
    "create_network_migration_definition_error_mapper",
    "create_replication_configuration_template_error_mapper",
    "create_wave_error_mapper",
    "delete_application_error_mapper",
    "delete_connector_error_mapper",
    "delete_job_error_mapper",
    "delete_launch_configuration_template_error_mapper",
    "delete_network_migration_definition_error_mapper",
    "delete_replication_configuration_template_error_mapper",
    "delete_source_server_error_mapper",
    "delete_vcenter_client_error_mapper",
    "delete_wave_error_mapper",
    "describe_job_log_items_error_mapper",
    "describe_jobs_error_mapper",
    "describe_launch_configuration_templates_error_mapper",
    "describe_replication_configuration_templates_error_mapper",
    "describe_source_servers_error_mapper",
    "describe_vcenter_clients_error_mapper",
    "disassociate_applications_error_mapper",
    "disassociate_source_servers_error_mapper",
    "disconnect_from_service_error_mapper",
    "finalize_cutover_error_mapper",
    "get_launch_configuration_error_mapper",
    "get_network_migration_definition_error_mapper",
    "get_network_migration_mapper_segment_construct_error_mapper",
    "get_replication_configuration_error_mapper",
    "initialize_service_error_mapper",
    "list_applications_error_mapper",
    "list_connectors_error_mapper",
    "list_export_errors_error_mapper",
    "list_exports_error_mapper",
    "list_import_errors_error_mapper",
    "list_import_file_enrichments_error_mapper",
    "list_imports_error_mapper",
    "list_managed_accounts_error_mapper",
    "list_network_migration_analyses_error_mapper",
    "list_network_migration_analysis_results_error_mapper",
    "list_network_migration_code_generation_segments_error_mapper",
    "list_network_migration_code_generations_error_mapper",
    "list_network_migration_definitions_error_mapper",
    "list_network_migration_deployed_stacks_error_mapper",
    "list_network_migration_deployments_error_mapper",
    "list_network_migration_executions_error_mapper",
    "list_network_migration_mapper_segment_constructs_error_mapper",
    "list_network_migration_mapper_segments_error_mapper",
    "list_network_migration_mapping_updates_error_mapper",
    "list_network_migration_mappings_error_mapper",
    "list_source_server_actions_error_mapper",
    "list_tags_for_resource_error_mapper",
    "list_template_actions_error_mapper",
    "list_waves_error_mapper",
    "mark_as_archived_error_mapper",
    "pause_replication_error_mapper",
    "put_source_server_action_error_mapper",
    "put_template_action_error_mapper",
    "remove_source_server_action_error_mapper",
    "remove_template_action_error_mapper",
    "resume_replication_error_mapper",
    "retry_data_replication_error_mapper",
    "start_cutover_error_mapper",
    "start_export_error_mapper",
    "start_import_error_mapper",
    "start_import_file_enrichment_error_mapper",
    "start_network_migration_analysis_error_mapper",
    "start_network_migration_code_generation_error_mapper",
    "start_network_migration_deployment_error_mapper",
    "start_network_migration_mapping_error_mapper",
    "start_network_migration_mapping_update_error_mapper",
    "start_replication_error_mapper",
    "start_test_error_mapper",
    "stop_replication_error_mapper",
    "tag_resource_error_mapper",
    "terminate_target_instances_error_mapper",
    "unarchive_application_error_mapper",
    "unarchive_wave_error_mapper",
    "untag_resource_error_mapper",
    "update_application_error_mapper",
    "update_connector_error_mapper",
    "update_launch_configuration_error_mapper",
    "update_launch_configuration_template_error_mapper",
    "update_network_migration_definition_error_mapper",
    "update_network_migration_mapper_segment_error_mapper",
    "update_replication_configuration_error_mapper",
    "update_replication_configuration_template_error_mapper",
    "update_source_server_error_mapper",
    "update_source_server_replication_type_error_mapper",
    "update_wave_error_mapper",
]
