from .acceptance_type import AcceptanceType, AcceptanceTypeOrStr
from .access_level import AccessLevel, AccessLevelOrStr
from .action import Action, ActionOrStr
from .backfill_mode import BackfillMode, BackfillModeOrStr
from .backfill_mode_matchmaking_configuration import (
    BackfillModeMatchmakingConfiguration,
    BackfillModeMatchmakingConfigurationOrStr,
)
from .backfill_mode_update_matchmaking_configuration_input import (
    BackfillModeUpdateMatchmakingConfigurationInput,
    BackfillModeUpdateMatchmakingConfigurationInputOrStr,
)
from .balancing_strategy import BalancingStrategy, BalancingStrategyOrStr
from .billing_type import BillingType, BillingTypeOrStr
from .billing_type_create_container_fleet_input import (
    BillingTypeCreateContainerFleetInput,
    BillingTypeCreateContainerFleetInputOrStr,
)
from .certificate_type import CertificateType, CertificateTypeOrStr
from .claim_status import ClaimStatus, ClaimStatusOrStr
from .comparison_operator import ComparisonOperator, ComparisonOperatorOrStr
from .comparison_operator_put_scaling_policy_input import (
    ComparisonOperatorPutScalingPolicyInput,
    ComparisonOperatorPutScalingPolicyInputOrStr,
)
from .compute_status import ComputeStatus, ComputeStatusOrStr
from .compute_status_list_compute_input import ComputeStatusListComputeInput, ComputeStatusListComputeInputOrStr
from .compute_type import ComputeType, ComputeTypeOrStr
from .compute_type_fleet_attributes import ComputeTypeFleetAttributes, ComputeTypeFleetAttributesOrStr
from .condition import Condition, ConditionOrStr
from .container_group_type import ContainerGroupType, ContainerGroupTypeOrStr
from .container_group_type_create_container_group_definition_input import (
    ContainerGroupTypeCreateContainerGroupDefinitionInput,
    ContainerGroupTypeCreateContainerGroupDefinitionInputOrStr,
)
from .container_group_type_describe_container_group_port_mappings_input import (
    ContainerGroupTypeDescribeContainerGroupPortMappingsInput,
    ContainerGroupTypeDescribeContainerGroupPortMappingsInputOrStr,
)
from .container_group_type_describe_container_group_port_mappings_output import (
    ContainerGroupTypeDescribeContainerGroupPortMappingsOutput,
    ContainerGroupTypeDescribeContainerGroupPortMappingsOutputOrStr,
)
from .container_group_type_list_container_group_definitions_input import (
    ContainerGroupTypeListContainerGroupDefinitionsInput,
    ContainerGroupTypeListContainerGroupDefinitionsInputOrStr,
)
from .delete_option import DeleteOption, DeleteOptionOrStr
from .deployment_status import DeploymentStatus, DeploymentStatusOrStr
from .deployment_status_locational_deployment import (
    DeploymentStatusLocationalDeployment,
    DeploymentStatusLocationalDeploymentOrStr,
)
from .ec2_instance_type import Ec2InstanceType, Ec2InstanceTypeOrStr
from .ec2_instance_type_describe_ec2_instance_limits_input import (
    Ec2InstanceTypeDescribeEc2InstanceLimitsInput,
    Ec2InstanceTypeDescribeEc2InstanceLimitsInputOrStr,
)
from .ec2_instance_type_ec2_instance_limit import Ec2InstanceTypeEc2InstanceLimit, Ec2InstanceTypeEc2InstanceLimitOrStr
from .event_code import EventCode, EventCodeOrStr
from .export_files_status import ExportFilesStatus, ExportFilesStatusOrStr
from .filter import Filter, FilterOrStr
from .fleet_type import FleetType, FleetTypeOrStr
from .fleet_type_fleet_attributes import FleetTypeFleetAttributes, FleetTypeFleetAttributesOrStr
from .flex_match_mode import FlexMatchMode, FlexMatchModeOrStr
from .game_server_ip_protocol_supported import GameServerIpProtocolSupported, GameServerIpProtocolSupportedOrStr
from .game_server_protection_policy import GameServerProtectionPolicy, GameServerProtectionPolicyOrStr
from .game_server_protection_policy_game_server_group import (
    GameServerProtectionPolicyGameServerGroup,
    GameServerProtectionPolicyGameServerGroupOrStr,
)
from .health_check import HealthCheck, HealthCheckOrStr
from .impairment_strategy import ImpairmentStrategy, ImpairmentStrategyOrStr
from .include import Include, IncludeOrStr
from .instance_role_credentials_provider import InstanceRoleCredentialsProvider, InstanceRoleCredentialsProviderOrStr
from .instance_role_credentials_provider_fleet_attributes import (
    InstanceRoleCredentialsProviderFleetAttributes,
    InstanceRoleCredentialsProviderFleetAttributesOrStr,
)
from .instance_status import InstanceStatus, InstanceStatusOrStr
from .instance_status_game_server_instance import (
    InstanceStatusGameServerInstance,
    InstanceStatusGameServerInstanceOrStr,
)
from .instance_type import InstanceType, InstanceTypeOrStr
from .instance_type_fleet_capacity import InstanceTypeFleetCapacity, InstanceTypeFleetCapacityOrStr
from .instance_type_instance_definition import InstanceTypeInstanceDefinition, InstanceTypeInstanceDefinitionOrStr
from .log_destination import LogDestination, LogDestinationOrStr
from .log_destination_amazon_game_lift_container_fleet_api import (
    LogDestinationAmazonGameLiftContainerFleetApi,
    LogDestinationAmazonGameLiftContainerFleetApiOrStr,
)
from .metric_name import MetricName, MetricNameOrStr
from .new_game_session_protection_policy import NewGameSessionProtectionPolicy, NewGameSessionProtectionPolicyOrStr
from .new_game_session_protection_policy_amazon_game_lift_container_fleet_api import (
    NewGameSessionProtectionPolicyAmazonGameLiftContainerFleetApi,
    NewGameSessionProtectionPolicyAmazonGameLiftContainerFleetApiOrStr,
)
from .new_game_session_protection_policy_create_container_fleet_input import (
    NewGameSessionProtectionPolicyCreateContainerFleetInput,
    NewGameSessionProtectionPolicyCreateContainerFleetInputOrStr,
)
from .new_game_session_protection_policy_fleet_attributes import (
    NewGameSessionProtectionPolicyFleetAttributes,
    NewGameSessionProtectionPolicyFleetAttributesOrStr,
)
from .new_game_session_protection_policy_update_container_fleet_input import (
    NewGameSessionProtectionPolicyUpdateContainerFleetInput,
    NewGameSessionProtectionPolicyUpdateContainerFleetInputOrStr,
)
from .new_game_session_protection_policy_update_fleet_attributes_input import (
    NewGameSessionProtectionPolicyUpdateFleetAttributesInput,
    NewGameSessionProtectionPolicyUpdateFleetAttributesInputOrStr,
)
from .operating_system import OperatingSystem, OperatingSystemOrStr
from .operating_system_amazon_game_lift_container_group_definition_api import (
    OperatingSystemAmazonGameLiftContainerGroupDefinitionApi,
    OperatingSystemAmazonGameLiftContainerGroupDefinitionApiOrStr,
)
from .operating_system_compute import OperatingSystemCompute, OperatingSystemComputeOrStr
from .operating_system_create_build_input import OperatingSystemCreateBuildInput, OperatingSystemCreateBuildInputOrStr
from .operating_system_fleet_attributes import OperatingSystemFleetAttributes, OperatingSystemFleetAttributesOrStr
from .operating_system_instance import OperatingSystemInstance, OperatingSystemInstanceOrStr
from .operating_system_instance_access import OperatingSystemInstanceAccess, OperatingSystemInstanceAccessOrStr
from .operating_system_update_container_group_definition_input import (
    OperatingSystemUpdateContainerGroupDefinitionInput,
    OperatingSystemUpdateContainerGroupDefinitionInputOrStr,
)
from .placement_fallback_strategy import PlacementFallbackStrategy, PlacementFallbackStrategyOrStr
from .player_gateway_mode import PlayerGatewayMode, PlayerGatewayModeOrStr
from .player_gateway_mode_amazon_game_lift_container_fleet_api import (
    PlayerGatewayModeAmazonGameLiftContainerFleetApi,
    PlayerGatewayModeAmazonGameLiftContainerFleetApiOrStr,
)
from .player_gateway_mode_create_container_fleet_input import (
    PlayerGatewayModeCreateContainerFleetInput,
    PlayerGatewayModeCreateContainerFleetInputOrStr,
)
from .player_gateway_mode_fleet_attributes import (
    PlayerGatewayModeFleetAttributes,
    PlayerGatewayModeFleetAttributesOrStr,
)
from .player_gateway_status import PlayerGatewayStatus, PlayerGatewayStatusOrStr
from .player_gateway_status_amazon_game_lift_container_fleet_api import (
    PlayerGatewayStatusAmazonGameLiftContainerFleetApi,
    PlayerGatewayStatusAmazonGameLiftContainerFleetApiOrStr,
)
from .player_gateway_status_game_session import PlayerGatewayStatusGameSession, PlayerGatewayStatusGameSessionOrStr
from .player_gateway_status_game_session_connection_info import (
    PlayerGatewayStatusGameSessionConnectionInfo,
    PlayerGatewayStatusGameSessionConnectionInfoOrStr,
)
from .player_gateway_status_game_session_placement import (
    PlayerGatewayStatusGameSessionPlacement,
    PlayerGatewayStatusGameSessionPlacementOrStr,
)
from .player_session_creation_policy import PlayerSessionCreationPolicy, PlayerSessionCreationPolicyOrStr
from .player_session_creation_policy_update_game_session_input import (
    PlayerSessionCreationPolicyUpdateGameSessionInput,
    PlayerSessionCreationPolicyUpdateGameSessionInputOrStr,
)
from .policy_type import PolicyType, PolicyTypeOrStr
from .priority_order import PriorityOrder, PriorityOrderOrStr
from .protection_policy import ProtectionPolicy, ProtectionPolicyOrStr
from .protection_policy_update_game_session_input import (
    ProtectionPolicyUpdateGameSessionInput,
    ProtectionPolicyUpdateGameSessionInputOrStr,
)
from .protection_strategy import ProtectionStrategy, ProtectionStrategyOrStr
from .protocol import Protocol, ProtocolOrStr
from .protocol_amazon_game_lift_container_group_definition_api import (
    ProtocolAmazonGameLiftContainerGroupDefinitionApi,
    ProtocolAmazonGameLiftContainerGroupDefinitionApiOrStr,
)
from .protocol_amazon_game_lift_streamsessions_api import (
    ProtocolAmazonGameLiftStreamsessionsApi,
    ProtocolAmazonGameLiftStreamsessionsApiOrStr,
)
from .protocol_amazon_game_lift_streamurls_api import (
    ProtocolAmazonGameLiftStreamurlsApi,
    ProtocolAmazonGameLiftStreamurlsApiOrStr,
)
from .protocol_container_port_mapping import ProtocolContainerPortMapping, ProtocolContainerPortMappingOrStr
from .protocol_stream_session_summary import ProtocolStreamSessionSummary, ProtocolStreamSessionSummaryOrStr
from .remove_attribute import RemoveAttribute, RemoveAttributeOrStr
from .remove_attribute_amazon_game_lift_container_group_definition_api import (
    RemoveAttributeAmazonGameLiftContainerGroupDefinitionApi,
    RemoveAttributeAmazonGameLiftContainerGroupDefinitionApiOrStr,
)
from .resume_action import ResumeAction, ResumeActionOrStr
from .revocation_mode import RevocationMode, RevocationModeOrStr
from .routing_strategy_type import RoutingStrategyType, RoutingStrategyTypeOrStr
from .scaling_adjustment_type import ScalingAdjustmentType, ScalingAdjustmentTypeOrStr
from .scaling_adjustment_type_put_scaling_policy_input import (
    ScalingAdjustmentTypePutScalingPolicyInput,
    ScalingAdjustmentTypePutScalingPolicyInputOrStr,
)
from .sort_order import SortOrder, SortOrderOrStr
from .status import Status, StatusOrStr
from .status_activating import StatusActivating, StatusActivatingOrStr
from .status_active import StatusActive, StatusActiveOrStr
from .status_amazon_game_lift_applications_api import (
    StatusAmazonGameLiftApplicationsApi,
    StatusAmazonGameLiftApplicationsApiOrStr,
)
from .status_amazon_game_lift_container_fleet_api import (
    StatusAmazonGameLiftContainerFleetApi,
    StatusAmazonGameLiftContainerFleetApiOrStr,
)
from .status_amazon_game_lift_container_group_definition_api import (
    StatusAmazonGameLiftContainerGroupDefinitionApi,
    StatusAmazonGameLiftContainerGroupDefinitionApiOrStr,
)
from .status_amazon_game_lift_operations_api import (
    StatusAmazonGameLiftOperationsApi,
    StatusAmazonGameLiftOperationsApiOrStr,
)
from .status_amazon_game_lift_streamsessions_api import (
    StatusAmazonGameLiftStreamsessionsApi,
    StatusAmazonGameLiftStreamsessionsApiOrStr,
)
from .status_amazon_game_lift_streamurls_api import (
    StatusAmazonGameLiftStreamurlsApi,
    StatusAmazonGameLiftStreamurlsApiOrStr,
)
from .status_container_fleet_location_attributes import (
    StatusContainerFleetLocationAttributes,
    StatusContainerFleetLocationAttributesOrStr,
)
from .status_container_group_definition import StatusContainerGroupDefinition, StatusContainerGroupDefinitionOrStr
from .status_export_files_metadata import StatusExportFilesMetadata, StatusExportFilesMetadataOrStr
from .status_filter import StatusFilter, StatusFilterOrStr
from .status_fleet_attributes import StatusFleetAttributes, StatusFleetAttributesOrStr
from .status_game_server_group import StatusGameServerGroup, StatusGameServerGroupOrStr
from .status_game_session import StatusGameSession, StatusGameSessionOrStr
from .status_game_session_placement import StatusGameSessionPlacement, StatusGameSessionPlacementOrStr
from .status_instance import StatusInstance, StatusInstanceOrStr
from .status_list_builds_input import StatusListBuildsInput, StatusListBuildsInputOrStr
from .status_list_stream_urls import StatusListStreamUrls, StatusListStreamUrlsOrStr
from .status_location_state import StatusLocationState, StatusLocationStateOrStr
from .status_matchmaking_ticket import StatusMatchmakingTicket, StatusMatchmakingTicketOrStr
from .status_player_session import StatusPlayerSession, StatusPlayerSessionOrStr
from .status_reason import StatusReason, StatusReasonOrStr
from .status_reason_amazon_game_lift_applications_api import (
    StatusReasonAmazonGameLiftApplicationsApi,
    StatusReasonAmazonGameLiftApplicationsApiOrStr,
)
from .status_reason_amazon_game_lift_streamgroups_api import (
    StatusReasonAmazonGameLiftStreamgroupsApi,
    StatusReasonAmazonGameLiftStreamgroupsApiOrStr,
)
from .status_reason_amazon_game_lift_streamsessions_api import (
    StatusReasonAmazonGameLiftStreamsessionsApi,
    StatusReasonAmazonGameLiftStreamsessionsApiOrStr,
)
from .status_reason_amazon_game_lift_streamurls_api import (
    StatusReasonAmazonGameLiftStreamurlsApi,
    StatusReasonAmazonGameLiftStreamurlsApiOrStr,
)
from .status_reason_stream_session_summary import (
    StatusReasonStreamSessionSummary,
    StatusReasonStreamSessionSummaryOrStr,
)
from .status_replication_status import StatusReplicationStatus, StatusReplicationStatusOrStr
from .status_scaling_policy import StatusScalingPolicy, StatusScalingPolicyOrStr
from .status_shader_cache_summary import StatusShaderCacheSummary, StatusShaderCacheSummaryOrStr
from .status_stream_session_summary import StatusStreamSessionSummary, StatusStreamSessionSummaryOrStr
from .status_updatinglocations import StatusUpdatinglocations, StatusUpdatinglocationsOrStr
from .status_variant_ltvzng import StatusVariantLtvzng, StatusVariantLtvzngOrStr
from .stopped_action import StoppedAction, StoppedActionOrStr
from .stream_class import StreamClass, StreamClassOrStr
from .stream_class_streamgroups_request import StreamClassStreamgroupsRequest, StreamClassStreamgroupsRequestOrStr
from .suspend_action import SuspendAction, SuspendActionOrStr
from .suspended_action import SuspendedAction, SuspendedActionOrStr
from .termination_mode import TerminationMode, TerminationModeOrStr
from .type import Type, TypeOrStr
from .type_amazon_game_lift_applications_api import (
    TypeAmazonGameLiftApplicationsApi,
    TypeAmazonGameLiftApplicationsApiOrStr,
)
from .type_compute import TypeCompute, TypeComputeOrStr
from .type_instance import TypeInstance, TypeInstanceOrStr
from .update_status import UpdateStatus, UpdateStatusOrStr
from .update_status_describe_fleet_port_settings_output import (
    UpdateStatusDescribeFleetPortSettingsOutput,
    UpdateStatusDescribeFleetPortSettingsOutputOrStr,
)
from .update_status_scaling_policy import UpdateStatusScalingPolicy, UpdateStatusScalingPolicyOrStr
from .utilization_status import UtilizationStatus, UtilizationStatusOrStr
from .utilization_status_update_game_server_input import (
    UtilizationStatusUpdateGameServerInput,
    UtilizationStatusUpdateGameServerInputOrStr,
)
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_amazon_game_lift_container_fleet_api import (
    XAmzTargetAmazonGameLiftContainerFleetApi,
    XAmzTargetAmazonGameLiftContainerFleetApiOrStr,
)
from .x_amz_target_amazon_game_lift_container_group_definition_api import (
    XAmzTargetAmazonGameLiftContainerGroupDefinitionApi,
    XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr,
)
from .x_amz_target_claim_game_server import XAmzTargetClaimGameServer, XAmzTargetClaimGameServerOrStr
from .x_amz_target_create_alias import XAmzTargetCreateAlias, XAmzTargetCreateAliasOrStr
from .x_amz_target_create_build import XAmzTargetCreateBuild, XAmzTargetCreateBuildOrStr
from .x_amz_target_create_fleet import XAmzTargetCreateFleet, XAmzTargetCreateFleetOrStr
from .x_amz_target_create_fleet_locations import XAmzTargetCreateFleetLocations, XAmzTargetCreateFleetLocationsOrStr
from .x_amz_target_create_game_server_group import XAmzTargetCreateGameServerGroup, XAmzTargetCreateGameServerGroupOrStr
from .x_amz_target_create_game_session import XAmzTargetCreateGameSession, XAmzTargetCreateGameSessionOrStr
from .x_amz_target_create_game_session_queue import (
    XAmzTargetCreateGameSessionQueue,
    XAmzTargetCreateGameSessionQueueOrStr,
)
from .x_amz_target_create_location import XAmzTargetCreateLocation, XAmzTargetCreateLocationOrStr
from .x_amz_target_create_matchmaking_configuration import (
    XAmzTargetCreateMatchmakingConfiguration,
    XAmzTargetCreateMatchmakingConfigurationOrStr,
)
from .x_amz_target_create_matchmaking_rule_set import (
    XAmzTargetCreateMatchmakingRuleSet,
    XAmzTargetCreateMatchmakingRuleSetOrStr,
)
from .x_amz_target_create_player_session import XAmzTargetCreatePlayerSession, XAmzTargetCreatePlayerSessionOrStr
from .x_amz_target_create_player_sessions import XAmzTargetCreatePlayerSessions, XAmzTargetCreatePlayerSessionsOrStr
from .x_amz_target_create_script import XAmzTargetCreateScript, XAmzTargetCreateScriptOrStr
from .x_amz_target_create_vpc_peering_authorization import (
    XAmzTargetCreateVpcPeeringAuthorization,
    XAmzTargetCreateVpcPeeringAuthorizationOrStr,
)
from .x_amz_target_create_vpc_peering_connection import (
    XAmzTargetCreateVpcPeeringConnection,
    XAmzTargetCreateVpcPeeringConnectionOrStr,
)
from .x_amz_target_delete_alias import XAmzTargetDeleteAlias, XAmzTargetDeleteAliasOrStr
from .x_amz_target_delete_build import XAmzTargetDeleteBuild, XAmzTargetDeleteBuildOrStr
from .x_amz_target_delete_container_fleet import XAmzTargetDeleteContainerFleet, XAmzTargetDeleteContainerFleetOrStr
from .x_amz_target_delete_container_group_definition import (
    XAmzTargetDeleteContainerGroupDefinition,
    XAmzTargetDeleteContainerGroupDefinitionOrStr,
)
from .x_amz_target_delete_fleet import XAmzTargetDeleteFleet, XAmzTargetDeleteFleetOrStr
from .x_amz_target_delete_fleet_locations import XAmzTargetDeleteFleetLocations, XAmzTargetDeleteFleetLocationsOrStr
from .x_amz_target_delete_game_server_group import XAmzTargetDeleteGameServerGroup, XAmzTargetDeleteGameServerGroupOrStr
from .x_amz_target_delete_game_session_queue import (
    XAmzTargetDeleteGameSessionQueue,
    XAmzTargetDeleteGameSessionQueueOrStr,
)
from .x_amz_target_delete_location import XAmzTargetDeleteLocation, XAmzTargetDeleteLocationOrStr
from .x_amz_target_delete_matchmaking_configuration import (
    XAmzTargetDeleteMatchmakingConfiguration,
    XAmzTargetDeleteMatchmakingConfigurationOrStr,
)
from .x_amz_target_delete_matchmaking_rule_set import (
    XAmzTargetDeleteMatchmakingRuleSet,
    XAmzTargetDeleteMatchmakingRuleSetOrStr,
)
from .x_amz_target_delete_scaling_policy import XAmzTargetDeleteScalingPolicy, XAmzTargetDeleteScalingPolicyOrStr
from .x_amz_target_delete_script import XAmzTargetDeleteScript, XAmzTargetDeleteScriptOrStr
from .x_amz_target_delete_vpc_peering_authorization import (
    XAmzTargetDeleteVpcPeeringAuthorization,
    XAmzTargetDeleteVpcPeeringAuthorizationOrStr,
)
from .x_amz_target_delete_vpc_peering_connection import (
    XAmzTargetDeleteVpcPeeringConnection,
    XAmzTargetDeleteVpcPeeringConnectionOrStr,
)
from .x_amz_target_deregister_compute import XAmzTargetDeregisterCompute, XAmzTargetDeregisterComputeOrStr
from .x_amz_target_deregister_game_server import XAmzTargetDeregisterGameServer, XAmzTargetDeregisterGameServerOrStr
from .x_amz_target_describe_alias import XAmzTargetDescribeAlias, XAmzTargetDescribeAliasOrStr
from .x_amz_target_describe_build import XAmzTargetDescribeBuild, XAmzTargetDescribeBuildOrStr
from .x_amz_target_describe_compute import XAmzTargetDescribeCompute, XAmzTargetDescribeComputeOrStr
from .x_amz_target_describe_container_fleet import (
    XAmzTargetDescribeContainerFleet,
    XAmzTargetDescribeContainerFleetOrStr,
)
from .x_amz_target_describe_container_group_definition import (
    XAmzTargetDescribeContainerGroupDefinition,
    XAmzTargetDescribeContainerGroupDefinitionOrStr,
)
from .x_amz_target_describe_container_group_port_mappings import (
    XAmzTargetDescribeContainerGroupPortMappings,
    XAmzTargetDescribeContainerGroupPortMappingsOrStr,
)
from .x_amz_target_describe_ec2_instance_limits import (
    XAmzTargetDescribeEc2InstanceLimits,
    XAmzTargetDescribeEc2InstanceLimitsOrStr,
)
from .x_amz_target_describe_fleet_attributes import (
    XAmzTargetDescribeFleetAttributes,
    XAmzTargetDescribeFleetAttributesOrStr,
)
from .x_amz_target_describe_fleet_capacity import XAmzTargetDescribeFleetCapacity, XAmzTargetDescribeFleetCapacityOrStr
from .x_amz_target_describe_fleet_deployment import (
    XAmzTargetDescribeFleetDeployment,
    XAmzTargetDescribeFleetDeploymentOrStr,
)
from .x_amz_target_describe_fleet_events import XAmzTargetDescribeFleetEvents, XAmzTargetDescribeFleetEventsOrStr
from .x_amz_target_describe_fleet_location_attributes import (
    XAmzTargetDescribeFleetLocationAttributes,
    XAmzTargetDescribeFleetLocationAttributesOrStr,
)
from .x_amz_target_describe_fleet_location_capacity import (
    XAmzTargetDescribeFleetLocationCapacity,
    XAmzTargetDescribeFleetLocationCapacityOrStr,
)
from .x_amz_target_describe_fleet_location_utilization import (
    XAmzTargetDescribeFleetLocationUtilization,
    XAmzTargetDescribeFleetLocationUtilizationOrStr,
)
from .x_amz_target_describe_fleet_port_settings import (
    XAmzTargetDescribeFleetPortSettings,
    XAmzTargetDescribeFleetPortSettingsOrStr,
)
from .x_amz_target_describe_fleet_utilization import (
    XAmzTargetDescribeFleetUtilization,
    XAmzTargetDescribeFleetUtilizationOrStr,
)
from .x_amz_target_describe_game_server import XAmzTargetDescribeGameServer, XAmzTargetDescribeGameServerOrStr
from .x_amz_target_describe_game_server_group import (
    XAmzTargetDescribeGameServerGroup,
    XAmzTargetDescribeGameServerGroupOrStr,
)
from .x_amz_target_describe_game_server_instances import (
    XAmzTargetDescribeGameServerInstances,
    XAmzTargetDescribeGameServerInstancesOrStr,
)
from .x_amz_target_describe_game_session_details import (
    XAmzTargetDescribeGameSessionDetails,
    XAmzTargetDescribeGameSessionDetailsOrStr,
)
from .x_amz_target_describe_game_session_placement import (
    XAmzTargetDescribeGameSessionPlacement,
    XAmzTargetDescribeGameSessionPlacementOrStr,
)
from .x_amz_target_describe_game_session_queues import (
    XAmzTargetDescribeGameSessionQueues,
    XAmzTargetDescribeGameSessionQueuesOrStr,
)
from .x_amz_target_describe_game_sessions import XAmzTargetDescribeGameSessions, XAmzTargetDescribeGameSessionsOrStr
from .x_amz_target_describe_instances import XAmzTargetDescribeInstances, XAmzTargetDescribeInstancesOrStr
from .x_amz_target_describe_matchmaking import XAmzTargetDescribeMatchmaking, XAmzTargetDescribeMatchmakingOrStr
from .x_amz_target_describe_matchmaking_configurations import (
    XAmzTargetDescribeMatchmakingConfigurations,
    XAmzTargetDescribeMatchmakingConfigurationsOrStr,
)
from .x_amz_target_describe_matchmaking_rule_sets import (
    XAmzTargetDescribeMatchmakingRuleSets,
    XAmzTargetDescribeMatchmakingRuleSetsOrStr,
)
from .x_amz_target_describe_player_sessions import (
    XAmzTargetDescribePlayerSessions,
    XAmzTargetDescribePlayerSessionsOrStr,
)
from .x_amz_target_describe_runtime_configuration import (
    XAmzTargetDescribeRuntimeConfiguration,
    XAmzTargetDescribeRuntimeConfigurationOrStr,
)
from .x_amz_target_describe_scaling_policies import (
    XAmzTargetDescribeScalingPolicies,
    XAmzTargetDescribeScalingPoliciesOrStr,
)
from .x_amz_target_describe_script import XAmzTargetDescribeScript, XAmzTargetDescribeScriptOrStr
from .x_amz_target_describe_vpc_peering_authorizations import (
    XAmzTargetDescribeVpcPeeringAuthorizations,
    XAmzTargetDescribeVpcPeeringAuthorizationsOrStr,
)
from .x_amz_target_describe_vpc_peering_connections import (
    XAmzTargetDescribeVpcPeeringConnections,
    XAmzTargetDescribeVpcPeeringConnectionsOrStr,
)
from .x_amz_target_get_compute_access import XAmzTargetGetComputeAccess, XAmzTargetGetComputeAccessOrStr
from .x_amz_target_get_compute_auth_token import XAmzTargetGetComputeAuthToken, XAmzTargetGetComputeAuthTokenOrStr
from .x_amz_target_get_game_session_log_url import XAmzTargetGetGameSessionLogUrl, XAmzTargetGetGameSessionLogUrlOrStr
from .x_amz_target_get_instance_access import XAmzTargetGetInstanceAccess, XAmzTargetGetInstanceAccessOrStr
from .x_amz_target_get_player_connection_details import (
    XAmzTargetGetPlayerConnectionDetails,
    XAmzTargetGetPlayerConnectionDetailsOrStr,
)
from .x_amz_target_list_aliases import XAmzTargetListAliases, XAmzTargetListAliasesOrStr
from .x_amz_target_list_builds import XAmzTargetListBuilds, XAmzTargetListBuildsOrStr
from .x_amz_target_list_compute import XAmzTargetListCompute, XAmzTargetListComputeOrStr
from .x_amz_target_list_container_fleets import XAmzTargetListContainerFleets, XAmzTargetListContainerFleetsOrStr
from .x_amz_target_list_container_group_definition_versions import (
    XAmzTargetListContainerGroupDefinitionVersions,
    XAmzTargetListContainerGroupDefinitionVersionsOrStr,
)
from .x_amz_target_list_container_group_definitions import (
    XAmzTargetListContainerGroupDefinitions,
    XAmzTargetListContainerGroupDefinitionsOrStr,
)
from .x_amz_target_list_fleet_deployments import XAmzTargetListFleetDeployments, XAmzTargetListFleetDeploymentsOrStr
from .x_amz_target_list_fleets import XAmzTargetListFleets, XAmzTargetListFleetsOrStr
from .x_amz_target_list_game_server_groups import XAmzTargetListGameServerGroups, XAmzTargetListGameServerGroupsOrStr
from .x_amz_target_list_game_servers import XAmzTargetListGameServers, XAmzTargetListGameServersOrStr
from .x_amz_target_list_locations import XAmzTargetListLocations, XAmzTargetListLocationsOrStr
from .x_amz_target_list_scripts import XAmzTargetListScripts, XAmzTargetListScriptsOrStr
from .x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResource, XAmzTargetListTagsForResourceOrStr
from .x_amz_target_put_scaling_policy import XAmzTargetPutScalingPolicy, XAmzTargetPutScalingPolicyOrStr
from .x_amz_target_register_compute import XAmzTargetRegisterCompute, XAmzTargetRegisterComputeOrStr
from .x_amz_target_register_game_server import XAmzTargetRegisterGameServer, XAmzTargetRegisterGameServerOrStr
from .x_amz_target_request_upload_credentials import (
    XAmzTargetRequestUploadCredentials,
    XAmzTargetRequestUploadCredentialsOrStr,
)
from .x_amz_target_resolve_alias import XAmzTargetResolveAlias, XAmzTargetResolveAliasOrStr
from .x_amz_target_resume_game_server_group import XAmzTargetResumeGameServerGroup, XAmzTargetResumeGameServerGroupOrStr
from .x_amz_target_search_game_sessions import XAmzTargetSearchGameSessions, XAmzTargetSearchGameSessionsOrStr
from .x_amz_target_start_fleet_actions import XAmzTargetStartFleetActions, XAmzTargetStartFleetActionsOrStr
from .x_amz_target_start_game_session_placement import (
    XAmzTargetStartGameSessionPlacement,
    XAmzTargetStartGameSessionPlacementOrStr,
)
from .x_amz_target_start_match_backfill import XAmzTargetStartMatchBackfill, XAmzTargetStartMatchBackfillOrStr
from .x_amz_target_start_matchmaking import XAmzTargetStartMatchmaking, XAmzTargetStartMatchmakingOrStr
from .x_amz_target_stop_fleet_actions import XAmzTargetStopFleetActions, XAmzTargetStopFleetActionsOrStr
from .x_amz_target_stop_game_session_placement import (
    XAmzTargetStopGameSessionPlacement,
    XAmzTargetStopGameSessionPlacementOrStr,
)
from .x_amz_target_stop_matchmaking import XAmzTargetStopMatchmaking, XAmzTargetStopMatchmakingOrStr
from .x_amz_target_suspend_game_server_group import (
    XAmzTargetSuspendGameServerGroup,
    XAmzTargetSuspendGameServerGroupOrStr,
)
from .x_amz_target_tag_resource import XAmzTargetTagResource, XAmzTargetTagResourceOrStr
from .x_amz_target_terminate_game_session import XAmzTargetTerminateGameSession, XAmzTargetTerminateGameSessionOrStr
from .x_amz_target_untag_resource import XAmzTargetUntagResource, XAmzTargetUntagResourceOrStr
from .x_amz_target_update_alias import XAmzTargetUpdateAlias, XAmzTargetUpdateAliasOrStr
from .x_amz_target_update_build import XAmzTargetUpdateBuild, XAmzTargetUpdateBuildOrStr
from .x_amz_target_update_container_fleet import XAmzTargetUpdateContainerFleet, XAmzTargetUpdateContainerFleetOrStr
from .x_amz_target_update_container_group_definition import (
    XAmzTargetUpdateContainerGroupDefinition,
    XAmzTargetUpdateContainerGroupDefinitionOrStr,
)
from .x_amz_target_update_fleet_attributes import XAmzTargetUpdateFleetAttributes, XAmzTargetUpdateFleetAttributesOrStr
from .x_amz_target_update_fleet_capacity import XAmzTargetUpdateFleetCapacity, XAmzTargetUpdateFleetCapacityOrStr
from .x_amz_target_update_fleet_port_settings import (
    XAmzTargetUpdateFleetPortSettings,
    XAmzTargetUpdateFleetPortSettingsOrStr,
)
from .x_amz_target_update_game_server import XAmzTargetUpdateGameServer, XAmzTargetUpdateGameServerOrStr
from .x_amz_target_update_game_server_group import XAmzTargetUpdateGameServerGroup, XAmzTargetUpdateGameServerGroupOrStr
from .x_amz_target_update_game_session import XAmzTargetUpdateGameSession, XAmzTargetUpdateGameSessionOrStr
from .x_amz_target_update_game_session_queue import (
    XAmzTargetUpdateGameSessionQueue,
    XAmzTargetUpdateGameSessionQueueOrStr,
)
from .x_amz_target_update_matchmaking_configuration import (
    XAmzTargetUpdateMatchmakingConfiguration,
    XAmzTargetUpdateMatchmakingConfigurationOrStr,
)
from .x_amz_target_update_runtime_configuration import (
    XAmzTargetUpdateRuntimeConfiguration,
    XAmzTargetUpdateRuntimeConfigurationOrStr,
)
from .x_amz_target_update_script import XAmzTargetUpdateScript, XAmzTargetUpdateScriptOrStr
from .x_amz_target_validate_matchmaking_rule_set import (
    XAmzTargetValidateMatchmakingRuleSet,
    XAmzTargetValidateMatchmakingRuleSetOrStr,
)
from .zero_capacity_strategy import ZeroCapacityStrategy, ZeroCapacityStrategyOrStr

__all__ = [
    "AcceptanceType",
    "AcceptanceTypeOrStr",
    "AccessLevel",
    "AccessLevelOrStr",
    "Action",
    "ActionOrStr",
    "BackfillMode",
    "BackfillModeMatchmakingConfiguration",
    "BackfillModeMatchmakingConfigurationOrStr",
    "BackfillModeOrStr",
    "BackfillModeUpdateMatchmakingConfigurationInput",
    "BackfillModeUpdateMatchmakingConfigurationInputOrStr",
    "BalancingStrategy",
    "BalancingStrategyOrStr",
    "BillingType",
    "BillingTypeCreateContainerFleetInput",
    "BillingTypeCreateContainerFleetInputOrStr",
    "BillingTypeOrStr",
    "CertificateType",
    "CertificateTypeOrStr",
    "ClaimStatus",
    "ClaimStatusOrStr",
    "ComparisonOperator",
    "ComparisonOperatorOrStr",
    "ComparisonOperatorPutScalingPolicyInput",
    "ComparisonOperatorPutScalingPolicyInputOrStr",
    "ComputeStatus",
    "ComputeStatusListComputeInput",
    "ComputeStatusListComputeInputOrStr",
    "ComputeStatusOrStr",
    "ComputeType",
    "ComputeTypeFleetAttributes",
    "ComputeTypeFleetAttributesOrStr",
    "ComputeTypeOrStr",
    "Condition",
    "ConditionOrStr",
    "ContainerGroupType",
    "ContainerGroupTypeCreateContainerGroupDefinitionInput",
    "ContainerGroupTypeCreateContainerGroupDefinitionInputOrStr",
    "ContainerGroupTypeDescribeContainerGroupPortMappingsInput",
    "ContainerGroupTypeDescribeContainerGroupPortMappingsInputOrStr",
    "ContainerGroupTypeDescribeContainerGroupPortMappingsOutput",
    "ContainerGroupTypeDescribeContainerGroupPortMappingsOutputOrStr",
    "ContainerGroupTypeListContainerGroupDefinitionsInput",
    "ContainerGroupTypeListContainerGroupDefinitionsInputOrStr",
    "ContainerGroupTypeOrStr",
    "DeleteOption",
    "DeleteOptionOrStr",
    "DeploymentStatus",
    "DeploymentStatusLocationalDeployment",
    "DeploymentStatusLocationalDeploymentOrStr",
    "DeploymentStatusOrStr",
    "Ec2InstanceType",
    "Ec2InstanceTypeDescribeEc2InstanceLimitsInput",
    "Ec2InstanceTypeDescribeEc2InstanceLimitsInputOrStr",
    "Ec2InstanceTypeEc2InstanceLimit",
    "Ec2InstanceTypeEc2InstanceLimitOrStr",
    "Ec2InstanceTypeOrStr",
    "EventCode",
    "EventCodeOrStr",
    "ExportFilesStatus",
    "ExportFilesStatusOrStr",
    "Filter",
    "FilterOrStr",
    "FleetType",
    "FleetTypeFleetAttributes",
    "FleetTypeFleetAttributesOrStr",
    "FleetTypeOrStr",
    "FlexMatchMode",
    "FlexMatchModeOrStr",
    "GameServerIpProtocolSupported",
    "GameServerIpProtocolSupportedOrStr",
    "GameServerProtectionPolicy",
    "GameServerProtectionPolicyGameServerGroup",
    "GameServerProtectionPolicyGameServerGroupOrStr",
    "GameServerProtectionPolicyOrStr",
    "HealthCheck",
    "HealthCheckOrStr",
    "ImpairmentStrategy",
    "ImpairmentStrategyOrStr",
    "Include",
    "IncludeOrStr",
    "InstanceRoleCredentialsProvider",
    "InstanceRoleCredentialsProviderFleetAttributes",
    "InstanceRoleCredentialsProviderFleetAttributesOrStr",
    "InstanceRoleCredentialsProviderOrStr",
    "InstanceStatus",
    "InstanceStatusGameServerInstance",
    "InstanceStatusGameServerInstanceOrStr",
    "InstanceStatusOrStr",
    "InstanceType",
    "InstanceTypeFleetCapacity",
    "InstanceTypeFleetCapacityOrStr",
    "InstanceTypeInstanceDefinition",
    "InstanceTypeInstanceDefinitionOrStr",
    "InstanceTypeOrStr",
    "LogDestination",
    "LogDestinationAmazonGameLiftContainerFleetApi",
    "LogDestinationAmazonGameLiftContainerFleetApiOrStr",
    "LogDestinationOrStr",
    "MetricName",
    "MetricNameOrStr",
    "NewGameSessionProtectionPolicy",
    "NewGameSessionProtectionPolicyAmazonGameLiftContainerFleetApi",
    "NewGameSessionProtectionPolicyAmazonGameLiftContainerFleetApiOrStr",
    "NewGameSessionProtectionPolicyCreateContainerFleetInput",
    "NewGameSessionProtectionPolicyCreateContainerFleetInputOrStr",
    "NewGameSessionProtectionPolicyFleetAttributes",
    "NewGameSessionProtectionPolicyFleetAttributesOrStr",
    "NewGameSessionProtectionPolicyOrStr",
    "NewGameSessionProtectionPolicyUpdateContainerFleetInput",
    "NewGameSessionProtectionPolicyUpdateContainerFleetInputOrStr",
    "NewGameSessionProtectionPolicyUpdateFleetAttributesInput",
    "NewGameSessionProtectionPolicyUpdateFleetAttributesInputOrStr",
    "OperatingSystem",
    "OperatingSystemAmazonGameLiftContainerGroupDefinitionApi",
    "OperatingSystemAmazonGameLiftContainerGroupDefinitionApiOrStr",
    "OperatingSystemCompute",
    "OperatingSystemComputeOrStr",
    "OperatingSystemCreateBuildInput",
    "OperatingSystemCreateBuildInputOrStr",
    "OperatingSystemFleetAttributes",
    "OperatingSystemFleetAttributesOrStr",
    "OperatingSystemInstance",
    "OperatingSystemInstanceAccess",
    "OperatingSystemInstanceAccessOrStr",
    "OperatingSystemInstanceOrStr",
    "OperatingSystemOrStr",
    "OperatingSystemUpdateContainerGroupDefinitionInput",
    "OperatingSystemUpdateContainerGroupDefinitionInputOrStr",
    "PlacementFallbackStrategy",
    "PlacementFallbackStrategyOrStr",
    "PlayerGatewayMode",
    "PlayerGatewayModeAmazonGameLiftContainerFleetApi",
    "PlayerGatewayModeAmazonGameLiftContainerFleetApiOrStr",
    "PlayerGatewayModeCreateContainerFleetInput",
    "PlayerGatewayModeCreateContainerFleetInputOrStr",
    "PlayerGatewayModeFleetAttributes",
    "PlayerGatewayModeFleetAttributesOrStr",
    "PlayerGatewayModeOrStr",
    "PlayerGatewayStatus",
    "PlayerGatewayStatusAmazonGameLiftContainerFleetApi",
    "PlayerGatewayStatusAmazonGameLiftContainerFleetApiOrStr",
    "PlayerGatewayStatusGameSession",
    "PlayerGatewayStatusGameSessionConnectionInfo",
    "PlayerGatewayStatusGameSessionConnectionInfoOrStr",
    "PlayerGatewayStatusGameSessionOrStr",
    "PlayerGatewayStatusGameSessionPlacement",
    "PlayerGatewayStatusGameSessionPlacementOrStr",
    "PlayerGatewayStatusOrStr",
    "PlayerSessionCreationPolicy",
    "PlayerSessionCreationPolicyOrStr",
    "PlayerSessionCreationPolicyUpdateGameSessionInput",
    "PlayerSessionCreationPolicyUpdateGameSessionInputOrStr",
    "PolicyType",
    "PolicyTypeOrStr",
    "PriorityOrder",
    "PriorityOrderOrStr",
    "ProtectionPolicy",
    "ProtectionPolicyOrStr",
    "ProtectionPolicyUpdateGameSessionInput",
    "ProtectionPolicyUpdateGameSessionInputOrStr",
    "ProtectionStrategy",
    "ProtectionStrategyOrStr",
    "Protocol",
    "ProtocolAmazonGameLiftContainerGroupDefinitionApi",
    "ProtocolAmazonGameLiftContainerGroupDefinitionApiOrStr",
    "ProtocolAmazonGameLiftStreamsessionsApi",
    "ProtocolAmazonGameLiftStreamsessionsApiOrStr",
    "ProtocolAmazonGameLiftStreamurlsApi",
    "ProtocolAmazonGameLiftStreamurlsApiOrStr",
    "ProtocolContainerPortMapping",
    "ProtocolContainerPortMappingOrStr",
    "ProtocolOrStr",
    "ProtocolStreamSessionSummary",
    "ProtocolStreamSessionSummaryOrStr",
    "RemoveAttribute",
    "RemoveAttributeAmazonGameLiftContainerGroupDefinitionApi",
    "RemoveAttributeAmazonGameLiftContainerGroupDefinitionApiOrStr",
    "RemoveAttributeOrStr",
    "ResumeAction",
    "ResumeActionOrStr",
    "RevocationMode",
    "RevocationModeOrStr",
    "RoutingStrategyType",
    "RoutingStrategyTypeOrStr",
    "ScalingAdjustmentType",
    "ScalingAdjustmentTypeOrStr",
    "ScalingAdjustmentTypePutScalingPolicyInput",
    "ScalingAdjustmentTypePutScalingPolicyInputOrStr",
    "SortOrder",
    "SortOrderOrStr",
    "Status",
    "StatusActivating",
    "StatusActivatingOrStr",
    "StatusActive",
    "StatusActiveOrStr",
    "StatusAmazonGameLiftApplicationsApi",
    "StatusAmazonGameLiftApplicationsApiOrStr",
    "StatusAmazonGameLiftContainerFleetApi",
    "StatusAmazonGameLiftContainerFleetApiOrStr",
    "StatusAmazonGameLiftContainerGroupDefinitionApi",
    "StatusAmazonGameLiftContainerGroupDefinitionApiOrStr",
    "StatusAmazonGameLiftOperationsApi",
    "StatusAmazonGameLiftOperationsApiOrStr",
    "StatusAmazonGameLiftStreamsessionsApi",
    "StatusAmazonGameLiftStreamsessionsApiOrStr",
    "StatusAmazonGameLiftStreamurlsApi",
    "StatusAmazonGameLiftStreamurlsApiOrStr",
    "StatusContainerFleetLocationAttributes",
    "StatusContainerFleetLocationAttributesOrStr",
    "StatusContainerGroupDefinition",
    "StatusContainerGroupDefinitionOrStr",
    "StatusExportFilesMetadata",
    "StatusExportFilesMetadataOrStr",
    "StatusFilter",
    "StatusFilterOrStr",
    "StatusFleetAttributes",
    "StatusFleetAttributesOrStr",
    "StatusGameServerGroup",
    "StatusGameServerGroupOrStr",
    "StatusGameSession",
    "StatusGameSessionOrStr",
    "StatusGameSessionPlacement",
    "StatusGameSessionPlacementOrStr",
    "StatusInstance",
    "StatusInstanceOrStr",
    "StatusListBuildsInput",
    "StatusListBuildsInputOrStr",
    "StatusListStreamUrls",
    "StatusListStreamUrlsOrStr",
    "StatusLocationState",
    "StatusLocationStateOrStr",
    "StatusMatchmakingTicket",
    "StatusMatchmakingTicketOrStr",
    "StatusOrStr",
    "StatusPlayerSession",
    "StatusPlayerSessionOrStr",
    "StatusReason",
    "StatusReasonAmazonGameLiftApplicationsApi",
    "StatusReasonAmazonGameLiftApplicationsApiOrStr",
    "StatusReasonAmazonGameLiftStreamgroupsApi",
    "StatusReasonAmazonGameLiftStreamgroupsApiOrStr",
    "StatusReasonAmazonGameLiftStreamsessionsApi",
    "StatusReasonAmazonGameLiftStreamsessionsApiOrStr",
    "StatusReasonAmazonGameLiftStreamurlsApi",
    "StatusReasonAmazonGameLiftStreamurlsApiOrStr",
    "StatusReasonOrStr",
    "StatusReasonStreamSessionSummary",
    "StatusReasonStreamSessionSummaryOrStr",
    "StatusReplicationStatus",
    "StatusReplicationStatusOrStr",
    "StatusScalingPolicy",
    "StatusScalingPolicyOrStr",
    "StatusShaderCacheSummary",
    "StatusShaderCacheSummaryOrStr",
    "StatusStreamSessionSummary",
    "StatusStreamSessionSummaryOrStr",
    "StatusUpdatinglocations",
    "StatusUpdatinglocationsOrStr",
    "StatusVariantLtvzng",
    "StatusVariantLtvzngOrStr",
    "StoppedAction",
    "StoppedActionOrStr",
    "StreamClass",
    "StreamClassOrStr",
    "StreamClassStreamgroupsRequest",
    "StreamClassStreamgroupsRequestOrStr",
    "SuspendAction",
    "SuspendActionOrStr",
    "SuspendedAction",
    "SuspendedActionOrStr",
    "TerminationMode",
    "TerminationModeOrStr",
    "Type",
    "TypeAmazonGameLiftApplicationsApi",
    "TypeAmazonGameLiftApplicationsApiOrStr",
    "TypeCompute",
    "TypeComputeOrStr",
    "TypeInstance",
    "TypeInstanceOrStr",
    "TypeOrStr",
    "UpdateStatus",
    "UpdateStatusDescribeFleetPortSettingsOutput",
    "UpdateStatusDescribeFleetPortSettingsOutputOrStr",
    "UpdateStatusOrStr",
    "UpdateStatusScalingPolicy",
    "UpdateStatusScalingPolicyOrStr",
    "UtilizationStatus",
    "UtilizationStatusOrStr",
    "UtilizationStatusUpdateGameServerInput",
    "UtilizationStatusUpdateGameServerInputOrStr",
    "XAmzTarget",
    "XAmzTargetAmazonGameLiftContainerFleetApi",
    "XAmzTargetAmazonGameLiftContainerFleetApiOrStr",
    "XAmzTargetAmazonGameLiftContainerGroupDefinitionApi",
    "XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr",
    "XAmzTargetClaimGameServer",
    "XAmzTargetClaimGameServerOrStr",
    "XAmzTargetCreateAlias",
    "XAmzTargetCreateAliasOrStr",
    "XAmzTargetCreateBuild",
    "XAmzTargetCreateBuildOrStr",
    "XAmzTargetCreateFleet",
    "XAmzTargetCreateFleetLocations",
    "XAmzTargetCreateFleetLocationsOrStr",
    "XAmzTargetCreateFleetOrStr",
    "XAmzTargetCreateGameServerGroup",
    "XAmzTargetCreateGameServerGroupOrStr",
    "XAmzTargetCreateGameSession",
    "XAmzTargetCreateGameSessionOrStr",
    "XAmzTargetCreateGameSessionQueue",
    "XAmzTargetCreateGameSessionQueueOrStr",
    "XAmzTargetCreateLocation",
    "XAmzTargetCreateLocationOrStr",
    "XAmzTargetCreateMatchmakingConfiguration",
    "XAmzTargetCreateMatchmakingConfigurationOrStr",
    "XAmzTargetCreateMatchmakingRuleSet",
    "XAmzTargetCreateMatchmakingRuleSetOrStr",
    "XAmzTargetCreatePlayerSession",
    "XAmzTargetCreatePlayerSessionOrStr",
    "XAmzTargetCreatePlayerSessions",
    "XAmzTargetCreatePlayerSessionsOrStr",
    "XAmzTargetCreateScript",
    "XAmzTargetCreateScriptOrStr",
    "XAmzTargetCreateVpcPeeringAuthorization",
    "XAmzTargetCreateVpcPeeringAuthorizationOrStr",
    "XAmzTargetCreateVpcPeeringConnection",
    "XAmzTargetCreateVpcPeeringConnectionOrStr",
    "XAmzTargetDeleteAlias",
    "XAmzTargetDeleteAliasOrStr",
    "XAmzTargetDeleteBuild",
    "XAmzTargetDeleteBuildOrStr",
    "XAmzTargetDeleteContainerFleet",
    "XAmzTargetDeleteContainerFleetOrStr",
    "XAmzTargetDeleteContainerGroupDefinition",
    "XAmzTargetDeleteContainerGroupDefinitionOrStr",
    "XAmzTargetDeleteFleet",
    "XAmzTargetDeleteFleetLocations",
    "XAmzTargetDeleteFleetLocationsOrStr",
    "XAmzTargetDeleteFleetOrStr",
    "XAmzTargetDeleteGameServerGroup",
    "XAmzTargetDeleteGameServerGroupOrStr",
    "XAmzTargetDeleteGameSessionQueue",
    "XAmzTargetDeleteGameSessionQueueOrStr",
    "XAmzTargetDeleteLocation",
    "XAmzTargetDeleteLocationOrStr",
    "XAmzTargetDeleteMatchmakingConfiguration",
    "XAmzTargetDeleteMatchmakingConfigurationOrStr",
    "XAmzTargetDeleteMatchmakingRuleSet",
    "XAmzTargetDeleteMatchmakingRuleSetOrStr",
    "XAmzTargetDeleteScalingPolicy",
    "XAmzTargetDeleteScalingPolicyOrStr",
    "XAmzTargetDeleteScript",
    "XAmzTargetDeleteScriptOrStr",
    "XAmzTargetDeleteVpcPeeringAuthorization",
    "XAmzTargetDeleteVpcPeeringAuthorizationOrStr",
    "XAmzTargetDeleteVpcPeeringConnection",
    "XAmzTargetDeleteVpcPeeringConnectionOrStr",
    "XAmzTargetDeregisterCompute",
    "XAmzTargetDeregisterComputeOrStr",
    "XAmzTargetDeregisterGameServer",
    "XAmzTargetDeregisterGameServerOrStr",
    "XAmzTargetDescribeAlias",
    "XAmzTargetDescribeAliasOrStr",
    "XAmzTargetDescribeBuild",
    "XAmzTargetDescribeBuildOrStr",
    "XAmzTargetDescribeCompute",
    "XAmzTargetDescribeComputeOrStr",
    "XAmzTargetDescribeContainerFleet",
    "XAmzTargetDescribeContainerFleetOrStr",
    "XAmzTargetDescribeContainerGroupDefinition",
    "XAmzTargetDescribeContainerGroupDefinitionOrStr",
    "XAmzTargetDescribeContainerGroupPortMappings",
    "XAmzTargetDescribeContainerGroupPortMappingsOrStr",
    "XAmzTargetDescribeEc2InstanceLimits",
    "XAmzTargetDescribeEc2InstanceLimitsOrStr",
    "XAmzTargetDescribeFleetAttributes",
    "XAmzTargetDescribeFleetAttributesOrStr",
    "XAmzTargetDescribeFleetCapacity",
    "XAmzTargetDescribeFleetCapacityOrStr",
    "XAmzTargetDescribeFleetDeployment",
    "XAmzTargetDescribeFleetDeploymentOrStr",
    "XAmzTargetDescribeFleetEvents",
    "XAmzTargetDescribeFleetEventsOrStr",
    "XAmzTargetDescribeFleetLocationAttributes",
    "XAmzTargetDescribeFleetLocationAttributesOrStr",
    "XAmzTargetDescribeFleetLocationCapacity",
    "XAmzTargetDescribeFleetLocationCapacityOrStr",
    "XAmzTargetDescribeFleetLocationUtilization",
    "XAmzTargetDescribeFleetLocationUtilizationOrStr",
    "XAmzTargetDescribeFleetPortSettings",
    "XAmzTargetDescribeFleetPortSettingsOrStr",
    "XAmzTargetDescribeFleetUtilization",
    "XAmzTargetDescribeFleetUtilizationOrStr",
    "XAmzTargetDescribeGameServer",
    "XAmzTargetDescribeGameServerGroup",
    "XAmzTargetDescribeGameServerGroupOrStr",
    "XAmzTargetDescribeGameServerInstances",
    "XAmzTargetDescribeGameServerInstancesOrStr",
    "XAmzTargetDescribeGameServerOrStr",
    "XAmzTargetDescribeGameSessionDetails",
    "XAmzTargetDescribeGameSessionDetailsOrStr",
    "XAmzTargetDescribeGameSessionPlacement",
    "XAmzTargetDescribeGameSessionPlacementOrStr",
    "XAmzTargetDescribeGameSessionQueues",
    "XAmzTargetDescribeGameSessionQueuesOrStr",
    "XAmzTargetDescribeGameSessions",
    "XAmzTargetDescribeGameSessionsOrStr",
    "XAmzTargetDescribeInstances",
    "XAmzTargetDescribeInstancesOrStr",
    "XAmzTargetDescribeMatchmaking",
    "XAmzTargetDescribeMatchmakingConfigurations",
    "XAmzTargetDescribeMatchmakingConfigurationsOrStr",
    "XAmzTargetDescribeMatchmakingOrStr",
    "XAmzTargetDescribeMatchmakingRuleSets",
    "XAmzTargetDescribeMatchmakingRuleSetsOrStr",
    "XAmzTargetDescribePlayerSessions",
    "XAmzTargetDescribePlayerSessionsOrStr",
    "XAmzTargetDescribeRuntimeConfiguration",
    "XAmzTargetDescribeRuntimeConfigurationOrStr",
    "XAmzTargetDescribeScalingPolicies",
    "XAmzTargetDescribeScalingPoliciesOrStr",
    "XAmzTargetDescribeScript",
    "XAmzTargetDescribeScriptOrStr",
    "XAmzTargetDescribeVpcPeeringAuthorizations",
    "XAmzTargetDescribeVpcPeeringAuthorizationsOrStr",
    "XAmzTargetDescribeVpcPeeringConnections",
    "XAmzTargetDescribeVpcPeeringConnectionsOrStr",
    "XAmzTargetGetComputeAccess",
    "XAmzTargetGetComputeAccessOrStr",
    "XAmzTargetGetComputeAuthToken",
    "XAmzTargetGetComputeAuthTokenOrStr",
    "XAmzTargetGetGameSessionLogUrl",
    "XAmzTargetGetGameSessionLogUrlOrStr",
    "XAmzTargetGetInstanceAccess",
    "XAmzTargetGetInstanceAccessOrStr",
    "XAmzTargetGetPlayerConnectionDetails",
    "XAmzTargetGetPlayerConnectionDetailsOrStr",
    "XAmzTargetListAliases",
    "XAmzTargetListAliasesOrStr",
    "XAmzTargetListBuilds",
    "XAmzTargetListBuildsOrStr",
    "XAmzTargetListCompute",
    "XAmzTargetListComputeOrStr",
    "XAmzTargetListContainerFleets",
    "XAmzTargetListContainerFleetsOrStr",
    "XAmzTargetListContainerGroupDefinitionVersions",
    "XAmzTargetListContainerGroupDefinitionVersionsOrStr",
    "XAmzTargetListContainerGroupDefinitions",
    "XAmzTargetListContainerGroupDefinitionsOrStr",
    "XAmzTargetListFleetDeployments",
    "XAmzTargetListFleetDeploymentsOrStr",
    "XAmzTargetListFleets",
    "XAmzTargetListFleetsOrStr",
    "XAmzTargetListGameServerGroups",
    "XAmzTargetListGameServerGroupsOrStr",
    "XAmzTargetListGameServers",
    "XAmzTargetListGameServersOrStr",
    "XAmzTargetListLocations",
    "XAmzTargetListLocationsOrStr",
    "XAmzTargetListScripts",
    "XAmzTargetListScriptsOrStr",
    "XAmzTargetListTagsForResource",
    "XAmzTargetListTagsForResourceOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetPutScalingPolicy",
    "XAmzTargetPutScalingPolicyOrStr",
    "XAmzTargetRegisterCompute",
    "XAmzTargetRegisterComputeOrStr",
    "XAmzTargetRegisterGameServer",
    "XAmzTargetRegisterGameServerOrStr",
    "XAmzTargetRequestUploadCredentials",
    "XAmzTargetRequestUploadCredentialsOrStr",
    "XAmzTargetResolveAlias",
    "XAmzTargetResolveAliasOrStr",
    "XAmzTargetResumeGameServerGroup",
    "XAmzTargetResumeGameServerGroupOrStr",
    "XAmzTargetSearchGameSessions",
    "XAmzTargetSearchGameSessionsOrStr",
    "XAmzTargetStartFleetActions",
    "XAmzTargetStartFleetActionsOrStr",
    "XAmzTargetStartGameSessionPlacement",
    "XAmzTargetStartGameSessionPlacementOrStr",
    "XAmzTargetStartMatchBackfill",
    "XAmzTargetStartMatchBackfillOrStr",
    "XAmzTargetStartMatchmaking",
    "XAmzTargetStartMatchmakingOrStr",
    "XAmzTargetStopFleetActions",
    "XAmzTargetStopFleetActionsOrStr",
    "XAmzTargetStopGameSessionPlacement",
    "XAmzTargetStopGameSessionPlacementOrStr",
    "XAmzTargetStopMatchmaking",
    "XAmzTargetStopMatchmakingOrStr",
    "XAmzTargetSuspendGameServerGroup",
    "XAmzTargetSuspendGameServerGroupOrStr",
    "XAmzTargetTagResource",
    "XAmzTargetTagResourceOrStr",
    "XAmzTargetTerminateGameSession",
    "XAmzTargetTerminateGameSessionOrStr",
    "XAmzTargetUntagResource",
    "XAmzTargetUntagResourceOrStr",
    "XAmzTargetUpdateAlias",
    "XAmzTargetUpdateAliasOrStr",
    "XAmzTargetUpdateBuild",
    "XAmzTargetUpdateBuildOrStr",
    "XAmzTargetUpdateContainerFleet",
    "XAmzTargetUpdateContainerFleetOrStr",
    "XAmzTargetUpdateContainerGroupDefinition",
    "XAmzTargetUpdateContainerGroupDefinitionOrStr",
    "XAmzTargetUpdateFleetAttributes",
    "XAmzTargetUpdateFleetAttributesOrStr",
    "XAmzTargetUpdateFleetCapacity",
    "XAmzTargetUpdateFleetCapacityOrStr",
    "XAmzTargetUpdateFleetPortSettings",
    "XAmzTargetUpdateFleetPortSettingsOrStr",
    "XAmzTargetUpdateGameServer",
    "XAmzTargetUpdateGameServerGroup",
    "XAmzTargetUpdateGameServerGroupOrStr",
    "XAmzTargetUpdateGameServerOrStr",
    "XAmzTargetUpdateGameSession",
    "XAmzTargetUpdateGameSessionOrStr",
    "XAmzTargetUpdateGameSessionQueue",
    "XAmzTargetUpdateGameSessionQueueOrStr",
    "XAmzTargetUpdateMatchmakingConfiguration",
    "XAmzTargetUpdateMatchmakingConfigurationOrStr",
    "XAmzTargetUpdateRuntimeConfiguration",
    "XAmzTargetUpdateRuntimeConfigurationOrStr",
    "XAmzTargetUpdateScript",
    "XAmzTargetUpdateScriptOrStr",
    "XAmzTargetValidateMatchmakingRuleSet",
    "XAmzTargetValidateMatchmakingRuleSetOrStr",
    "ZeroCapacityStrategy",
    "ZeroCapacityStrategyOrStr",
]
