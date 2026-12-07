from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .connection_port_range import ConnectionPortRange, ConnectionPortRangeDict
from .container_fleet_location_attributes import ContainerFleetLocationAttributes, ContainerFleetLocationAttributesDict
from .deployment_details import DeploymentDetails, DeploymentDetailsDict
from .enums.billing_type import BillingTypeOrStr
from .enums.new_game_session_protection_policy_amazon_game_lift_container_fleet_api import (
    NewGameSessionProtectionPolicyAmazonGameLiftContainerFleetApiOrStr,
)
from .enums.player_gateway_mode_amazon_game_lift_container_fleet_api import (
    PlayerGatewayModeAmazonGameLiftContainerFleetApiOrStr,
)
from .enums.status_amazon_game_lift_container_fleet_api import StatusAmazonGameLiftContainerFleetApiOrStr
from .game_session_creation_limit_policy import GameSessionCreationLimitPolicy, GameSessionCreationLimitPolicyDict
from .ip_permission import IpPermission, IpPermissionDict
from .log_configuration import LogConfiguration, LogConfigurationDict


class ContainerFleet(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the container fleet to retrieve."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers fleet resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912. In a GameLift fleet ARN, the resource ID
    matches the FleetId value."""

    fleet_role_arn: Optional[str] = Field(default=UNSET, alias="FleetRoleArn")
    """The unique identifier for an Identity and Access Management (IAM) role with permissions to run your containers on
    resources that are managed by Amazon GameLift Servers. See Set up an IAM service role. This fleet property can't be
    changed."""

    game_server_container_group_definition_name: Optional[str] = Field(
        default=UNSET, alias="GameServerContainerGroupDefinitionName"
    )
    """The name of the fleet's game server container group definition, which describes how to deploy containers with
    your game server build and support software onto each fleet instance."""

    game_server_container_group_definition_arn: Optional[str] = Field(
        default=UNSET, alias="GameServerContainerGroupDefinitionArn"
    )
    """The Amazon Resource Name (ARN) that is assigned to the fleet's game server container group. The ARN value also
    identifies the specific container group definition version in use."""

    per_instance_container_group_definition_name: Optional[str] = Field(
        default=UNSET, alias="PerInstanceContainerGroupDefinitionName"
    )
    """The name of the fleet's per-instance container group definition."""

    per_instance_container_group_definition_arn: Optional[str] = Field(
        default=UNSET, alias="PerInstanceContainerGroupDefinitionArn"
    )
    """The Amazon Resource Name (ARN) that is assigned to the fleet's per-instance container group. The ARN value also
    identifies the specific container group definition version in use."""

    instance_connection_port_range: Optional[ConnectionPortRange] = Field(
        default=UNSET, alias="InstanceConnectionPortRange"
    )
    instance_inbound_permissions: Optional[list[IpPermission]] = Field(
        default=UNSET, alias="InstanceInboundPermissions"
    )
    """The IP address ranges and port settings that allow inbound traffic to access game server processes and other
    processes on this fleet."""

    game_server_container_groups_per_instance: Optional[int] = Field(
        default=UNSET, alias="GameServerContainerGroupsPerInstance"
    )
    """The number of times to replicate the game server container group on each fleet instance."""

    maximum_game_server_container_groups_per_instance: Optional[int] = Field(
        default=UNSET, alias="MaximumGameServerContainerGroupsPerInstance"
    )
    """The calculated maximum number of game server container groups that can be deployed on each fleet instance. The
    calculation depends on the resource needs of the container group and the CPU and memory resources of the fleet's
    instance type."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The Amazon EC2 instance type to use for all instances in the fleet. Instance type determines the computing
    resources and processing power that's available to host your game servers. This includes CPU, memory, storage, and
    networking capacity. You can't update this fleet property."""

    billing_type: Optional[BillingTypeOrStr] = Field(default=UNSET, alias="BillingType")
    """Indicates whether the fleet uses On-Demand or Spot instances for this fleet. Learn more about when to use
    On-Demand versus Spot Instances. You can't update this fleet property. By default, this property is set to
    ON_DEMAND."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A meaningful description of the container fleet."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    metric_groups: Optional[list[str]] = Field(default=UNSET, alias="MetricGroups")
    """The name of an Amazon Web Services CloudWatch metric group to add this fleet to. Metric groups aggregate metrics
    for multiple fleets."""

    new_game_session_protection_policy: Optional[
        NewGameSessionProtectionPolicyAmazonGameLiftContainerFleetApiOrStr
    ] = Field(default=UNSET, alias="NewGameSessionProtectionPolicy")
    """Determines whether Amazon GameLift Servers can shut down game sessions on the fleet that are actively running and
    hosting players. Amazon GameLift Servers might prompt an instance shutdown when scaling down fleet capacity or when
    retiring unhealthy instances. You can also set game session protection for individual game sessions using
    UpdateGameSession. NoProtection -- Game sessions can be shut down during active gameplay. FullProtection -- Game
    sessions in ACTIVE status can't be shut down."""

    game_session_creation_limit_policy: Optional[GameSessionCreationLimitPolicy] = Field(
        default=UNSET, alias="GameSessionCreationLimitPolicy"
    )
    status: Optional[StatusAmazonGameLiftContainerFleetApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the container fleet. PENDING -- A new container fleet has been requested. CREATING -- A new
    container fleet resource is being created. CREATED -- A new container fleet resource has been created. No fleet
    instances have been deployed. ACTIVATING -- New container fleet instances are being deployed. ACTIVE -- The
    container fleet has been deployed and is ready to host game sessions. UPDATING -- The container fleet is being
    updated. A deployment is in progress. EXPIRED -- The container fleet has been expired. The fleet is scaled down to
    zero instances and cannot host new game"""

    deployment_details: Optional[DeploymentDetails] = Field(default=UNSET, alias="DeploymentDetails")
    log_configuration: Optional[LogConfiguration] = Field(default=UNSET, alias="LogConfiguration")
    location_attributes: Optional[list[ContainerFleetLocationAttributes]] = Field(
        default=UNSET, alias="LocationAttributes"
    )
    """Information about the container fleet's remote locations where fleet instances are deployed."""

    player_gateway_mode: Optional[PlayerGatewayModeAmazonGameLiftContainerFleetApiOrStr] = Field(
        default=UNSET, alias="PlayerGatewayMode"
    )
    """Indicates whether player gateway is enabled for this container fleet. Player gateway provides benefits such as
    DDoS protection with negligible impact to latency. If ENABLED or REQUIRED, game clients can use player gateway to
    connect with the game server. If DISABLED, game clients cannot use player gateway. Instead, they have to directly
    connect to the game server."""


class ContainerFleetDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    fleet_role_arn: NotRequired[str]
    game_server_container_group_definition_name: NotRequired[str]
    game_server_container_group_definition_arn: NotRequired[str]
    per_instance_container_group_definition_name: NotRequired[str]
    per_instance_container_group_definition_arn: NotRequired[str]
    instance_connection_port_range: NotRequired[ConnectionPortRangeDict]
    instance_inbound_permissions: NotRequired[list[IpPermissionDict]]
    game_server_container_groups_per_instance: NotRequired[int]
    maximum_game_server_container_groups_per_instance: NotRequired[int]
    instance_type: NotRequired[str]
    billing_type: NotRequired[BillingTypeOrStr]
    description: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    metric_groups: NotRequired[list[str]]
    new_game_session_protection_policy: NotRequired[NewGameSessionProtectionPolicyAmazonGameLiftContainerFleetApiOrStr]
    game_session_creation_limit_policy: NotRequired[GameSessionCreationLimitPolicyDict]
    status: NotRequired[StatusAmazonGameLiftContainerFleetApiOrStr]
    deployment_details: NotRequired[DeploymentDetailsDict]
    log_configuration: NotRequired[LogConfigurationDict]
    location_attributes: NotRequired[list[ContainerFleetLocationAttributesDict]]
    player_gateway_mode: NotRequired[PlayerGatewayModeAmazonGameLiftContainerFleetApiOrStr]
