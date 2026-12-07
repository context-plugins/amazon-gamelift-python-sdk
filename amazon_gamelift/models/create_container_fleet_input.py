from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_port_range import ConnectionPortRange, ConnectionPortRangeDict
from .enums.billing_type_create_container_fleet_input import BillingTypeCreateContainerFleetInputOrStr
from .enums.new_game_session_protection_policy_create_container_fleet_input import (
    NewGameSessionProtectionPolicyCreateContainerFleetInputOrStr,
)
from .enums.player_gateway_mode_create_container_fleet_input import PlayerGatewayModeCreateContainerFleetInputOrStr
from .game_session_creation_limit_policy import GameSessionCreationLimitPolicy, GameSessionCreationLimitPolicyDict
from .ip_permission import IpPermission, IpPermissionDict
from .location_configuration import LocationConfiguration, LocationConfigurationDict
from .log_configuration import LogConfiguration, LogConfigurationDict
from .tag_model import TagModel, TagModelDict


class CreateContainerFleetInput(SdkBaseModel):
    fleet_role_arn: str = Field(alias="FleetRoleArn")
    """The unique identifier for an Identity and Access Management (IAM) role with permissions to run your containers on
    resources that are managed by Amazon GameLift Servers. Use an IAM service role with the GameLiftContainerFleetPolicy
    managed policy attached. For more information, see Set up an IAM service role. You can't change this fleet property
    after the fleet is created. IAM role ARN values use the following pattern: arn:aws:iam::[Amazon Web Services
    account]:role/[role name]."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A meaningful description of the container fleet."""

    game_server_container_group_definition_name: Optional[str] = Field(
        default=UNSET, alias="GameServerContainerGroupDefinitionName"
    )
    """A container group definition resource that describes how to deploy containers with your game server build and
    support software onto each fleet instance. You can specify the container group definition's name to use the latest
    version. Alternatively, provide an ARN value with a specific version number. Create a container group definition by
    calling CreateContainerGroupDefinition. This operation creates a ContainerGroupDefinition resource."""

    per_instance_container_group_definition_name: Optional[str] = Field(
        default=UNSET, alias="PerInstanceContainerGroupDefinitionName"
    )
    """The name of a container group definition resource that describes a set of auxiliary software. A fleet instance
    has one process for executables in this container group. A per-instance container group is optional. You can update
    the fleet to add or remove a per-instance container group at any time. You can specify the container group
    definition's name to use the latest version. Alternatively, provide an ARN value with a specific version number.
    Create a container group definition by calling
    https://docs.aws.amazon.com/gamelift/latest/apireference/API_CreateContainerGroupDefinition.html. This ope"""

    instance_connection_port_range: Optional[ConnectionPortRange] = Field(
        default=UNSET, alias="InstanceConnectionPortRange"
    )
    instance_inbound_permissions: Optional[list[IpPermission]] = Field(
        default=UNSET, alias="InstanceInboundPermissions"
    )
    """The IP address ranges and port settings that allow inbound traffic to access game server processes and other
    processes on this fleet. As a best practice, when remotely accessing a fleet instance, we recommend opening ports
    only when you need them and closing them when you're finished. By default, Amazon GameLift Servers calculates an
    optimal port range based on your fleet configuration. To use the calculated range, don't set this parameter. The
    values are: Protocol: UDP Port range: 4192 to a number calculated based on your fleet configuration. Amazon GameLift
    Servers uses the following formula"""

    game_server_container_groups_per_instance: Optional[int] = Field(
        default=UNSET, alias="GameServerContainerGroupsPerInstance"
    )
    """The number of times to replicate the game server container group on each fleet instance. By default, Amazon
    GameLift Servers calculates the maximum number of game server container groups that can fit on each instance. This
    calculation is based on the CPU and memory resources of the fleet's instance type. To use the calculated maximum,
    don't set this parameter. If you set this number manually, Amazon GameLift Servers uses your value as long as it's
    less than the calculated maximum."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The Amazon EC2 instance type to use for all instances in the fleet. For multi-location fleets, the instance type
    must be available in the home region and all remote locations. Instance type determines the computing resources and
    processing power that's available to host your game servers. This includes CPU, memory, storage, and networking
    capacity. By default, Amazon GameLift Servers uses the c5.large instance type. If this instance type does not have
    sufficient resources for your container groups, you can choose a different instance type that better fits your
    needs. See Amazon Elastic Compute"""

    billing_type: Optional[BillingTypeCreateContainerFleetInputOrStr] = Field(default=UNSET, alias="BillingType")
    """Indicates whether to use On-Demand or Spot instances for this fleet. Learn more about when to use On-Demand
    versus Spot Instances. This fleet property can't be changed after the fleet is created. By default, this property is
    set to ON_DEMAND. You can't update this fleet property later."""

    locations: Optional[list[LocationConfiguration]] = Field(default=UNSET, alias="Locations")
    """A set of locations to deploy container fleet instances to. You can add any Amazon Web Services Region or Local
    Zone that's supported by Amazon GameLift Servers. Provide a list of one or more Amazon Web Services Region codes,
    such as us-west-2, or Local Zone names. Also include the fleet's home Region, which is the Amazon Web Services
    Region where the fleet is created. For a list of supported Regions and Local Zones, see Amazon GameLift Servers
    service locations for managed hosting."""

    metric_groups: Optional[list[str]] = Field(default=UNSET, alias="MetricGroups")
    """The name of an Amazon Web Services CloudWatch metric group to add this fleet to. You can use a metric group to
    aggregate metrics for multiple fleets. You can specify an existing metric group name or use a new name to create a
    new metric group. Each fleet can have only one metric group, but you can change this value at any time."""

    new_game_session_protection_policy: Optional[NewGameSessionProtectionPolicyCreateContainerFleetInputOrStr] = Field(
        default=UNSET, alias="NewGameSessionProtectionPolicy"
    )
    """Determines whether Amazon GameLift Servers can shut down game sessions on the fleet that are actively running and
    hosting players. Amazon GameLift Servers might prompt an instance shutdown when scaling down fleet capacity or when
    retiring unhealthy instances. You can also set game session protection for individual game sessions using
    UpdateGameSession. NoProtection -- Game sessions can be shut down during active gameplay. FullProtection -- Game
    sessions in ACTIVE status can't be shut down. By default, this property is set to NoProtection."""

    game_session_creation_limit_policy: Optional[GameSessionCreationLimitPolicy] = Field(
        default=UNSET, alias="GameSessionCreationLimitPolicy"
    )
    log_configuration: Optional[LogConfiguration] = Field(default=UNSET, alias="LogConfiguration")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of labels to assign to the new fleet resource. Tags are developer-defined key-value pairs. Tagging Amazon
    Web Services resources is useful for resource management, access management and cost allocation. For more
    information, see Tagging Amazon Web Services Resources in the Amazon Web Services General Reference."""

    player_gateway_mode: Optional[PlayerGatewayModeCreateContainerFleetInputOrStr] = Field(
        default=UNSET, alias="PlayerGatewayMode"
    )
    """Configures player gateway for your fleet. Player gateway provides benefits such as DDoS protection by rate
    limiting and validating traffic before it reaches game servers, hiding game server IP addresses from players, and
    providing updated endpoints when relay endpoints become unhealthy. How it works: When enabled, game clients connect
    to relay endpoints instead of to your game servers. Player gateway validates player gateway tokens and routes
    traffic to the appropriate game server. Your game backend calls GetPlayerConnectionDetails to retrieve relay
    endpoints and player gateway tokens for your"""


class CreateContainerFleetInputDict(TypedDict):
    fleet_role_arn: str
    description: NotRequired[str]
    game_server_container_group_definition_name: NotRequired[str]
    per_instance_container_group_definition_name: NotRequired[str]
    instance_connection_port_range: NotRequired[ConnectionPortRangeDict]
    instance_inbound_permissions: NotRequired[list[IpPermissionDict]]
    game_server_container_groups_per_instance: NotRequired[int]
    instance_type: NotRequired[str]
    billing_type: NotRequired[BillingTypeCreateContainerFleetInputOrStr]
    locations: NotRequired[list[LocationConfigurationDict]]
    metric_groups: NotRequired[list[str]]
    new_game_session_protection_policy: NotRequired[NewGameSessionProtectionPolicyCreateContainerFleetInputOrStr]
    game_session_creation_limit_policy: NotRequired[GameSessionCreationLimitPolicyDict]
    log_configuration: NotRequired[LogConfigurationDict]
    tags: NotRequired[list[TagModelDict]]
    player_gateway_mode: NotRequired[PlayerGatewayModeCreateContainerFleetInputOrStr]
