from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_port_range import ConnectionPortRange, ConnectionPortRangeDict
from .deployment_configuration import DeploymentConfiguration, DeploymentConfigurationDict
from .enums.new_game_session_protection_policy_update_container_fleet_input import (
    NewGameSessionProtectionPolicyUpdateContainerFleetInputOrStr,
)
from .enums.remove_attribute import RemoveAttributeOrStr
from .game_session_creation_limit_policy import GameSessionCreationLimitPolicy, GameSessionCreationLimitPolicyDict
from .ip_permission import IpPermission, IpPermissionDict
from .log_configuration import LogConfiguration, LogConfigurationDict


class UpdateContainerFleetInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the container fleet to update. You can use either the fleet ID or ARN value."""

    game_server_container_group_definition_name: Optional[str] = Field(
        default=UNSET, alias="GameServerContainerGroupDefinitionName"
    )
    """The name or ARN value of a new game server container group definition to deploy on the fleet. If you're updating
    the fleet to a specific version of a container group definition, use the ARN value and include the version number.
    If you're updating the fleet to the latest version of a container group definition, you can use the name value. You
    can't remove a fleet's game server container group definition, you can only update or replace it with another
    definition. Update a container group definition by calling UpdateContainerGroupDefinition. This operation creates a
    ContainerGroupDefinition resou"""

    per_instance_container_group_definition_name: Optional[str] = Field(
        default=UNSET, alias="PerInstanceContainerGroupDefinitionName"
    )
    """The name or ARN value of a new per-instance container group definition to deploy on the fleet. If you're updating
    the fleet to a specific version of a container group definition, use the ARN value and include the version number.
    If you're updating the fleet to the latest version of a container group definition, you can use the name value.
    Update a container group definition by calling UpdateContainerGroupDefinition. This operation creates a
    ContainerGroupDefinition resource with an incremented version. To remove a fleet's per-instance container group
    definition, leave this parameter empty and"""

    game_server_container_groups_per_instance: Optional[int] = Field(
        default=UNSET, alias="GameServerContainerGroupsPerInstance"
    )
    """The number of times to replicate the game server container group on each fleet instance. By default, Amazon
    GameLift Servers calculates the maximum number of game server container groups that can fit on each instance. You
    can remove this property value to use the calculated value, or set it manually. If you set this number manually,
    Amazon GameLift Servers uses your value as long as it's less than the calculated maximum."""

    instance_connection_port_range: Optional[ConnectionPortRange] = Field(
        default=UNSET, alias="InstanceConnectionPortRange"
    )
    instance_inbound_permission_authorizations: Optional[list[IpPermission]] = Field(
        default=UNSET, alias="InstanceInboundPermissionAuthorizations"
    )
    """A set of ports to add to the container fleet's inbound permissions. The port range must not overlap with the
    Amazon GameLift Servers reserved port range 4092-4191. This range is reserved for internal Amazon GameLift Servers
    services."""

    instance_inbound_permission_revocations: Optional[list[IpPermission]] = Field(
        default=UNSET, alias="InstanceInboundPermissionRevocations"
    )
    """A set of ports to remove from the container fleet's inbound permissions."""

    deployment_configuration: Optional[DeploymentConfiguration] = Field(default=UNSET, alias="DeploymentConfiguration")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A meaningful description of the container fleet."""

    metric_groups: Optional[list[str]] = Field(default=UNSET, alias="MetricGroups")
    """The name of an Amazon Web Services CloudWatch metric group to add this fleet to."""

    new_game_session_protection_policy: Optional[NewGameSessionProtectionPolicyUpdateContainerFleetInputOrStr] = Field(
        default=UNSET, alias="NewGameSessionProtectionPolicy"
    )
    """The game session protection policy to apply to all new game sessions that are started in this fleet. Game
    sessions that already exist are not affected."""

    game_session_creation_limit_policy: Optional[GameSessionCreationLimitPolicy] = Field(
        default=UNSET, alias="GameSessionCreationLimitPolicy"
    )
    log_configuration: Optional[LogConfiguration] = Field(default=UNSET, alias="LogConfiguration")
    remove_attributes: Optional[list[RemoveAttributeOrStr]] = Field(default=UNSET, alias="RemoveAttributes")
    """If set, this update removes a fleet's per-instance container group definition. You can't remove a fleet's game
    server container group definition."""


class UpdateContainerFleetInputDict(TypedDict):
    fleet_id: str
    game_server_container_group_definition_name: NotRequired[str]
    per_instance_container_group_definition_name: NotRequired[str]
    game_server_container_groups_per_instance: NotRequired[int]
    instance_connection_port_range: NotRequired[ConnectionPortRangeDict]
    instance_inbound_permission_authorizations: NotRequired[list[IpPermissionDict]]
    instance_inbound_permission_revocations: NotRequired[list[IpPermissionDict]]
    deployment_configuration: NotRequired[DeploymentConfigurationDict]
    description: NotRequired[str]
    metric_groups: NotRequired[list[str]]
    new_game_session_protection_policy: NotRequired[NewGameSessionProtectionPolicyUpdateContainerFleetInputOrStr]
    game_session_creation_limit_policy: NotRequired[GameSessionCreationLimitPolicyDict]
    log_configuration: NotRequired[LogConfigurationDict]
    remove_attributes: NotRequired[list[RemoveAttributeOrStr]]
