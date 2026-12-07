from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.balancing_strategy import BalancingStrategyOrStr
from .enums.game_server_protection_policy_game_server_group import GameServerProtectionPolicyGameServerGroupOrStr
from .enums.status_game_server_group import StatusGameServerGroupOrStr
from .enums.suspended_action import SuspendedActionOrStr
from .instance_definition import InstanceDefinition, InstanceDefinitionDict


class GameServerGroup(SdkBaseModel):
    game_server_group_name: Optional[str] = Field(default=UNSET, alias="GameServerGroupName")
    """A developer-defined identifier for the game server group. The name is unique for each Region in each Amazon Web
    Services account."""

    game_server_group_arn: Optional[str] = Field(default=UNSET, alias="GameServerGroupArn")
    """A generated unique ID for the game server group."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) for an IAM role that allows Amazon GameLift Servers to access your Amazon EC2 Auto
    Scaling groups."""

    instance_definitions: Optional[list[InstanceDefinition]] = Field(default=UNSET, alias="InstanceDefinitions")
    """The set of Amazon EC2 instance types that Amazon GameLift Servers FleetIQ can use when balancing and
    automatically scaling instances in the corresponding Auto Scaling group."""

    balancing_strategy: Optional[BalancingStrategyOrStr] = Field(default=UNSET, alias="BalancingStrategy")
    """Indicates how Amazon GameLift Servers FleetIQ balances the use of Spot Instances and On-Demand Instances in the
    game server group. Method options include the following: SPOT_ONLY - Only Spot Instances are used in the game server
    group. If Spot Instances are unavailable or not viable for game hosting, the game server group provides no hosting
    capacity until Spot Instances can again be used. Until then, no new instances are started, and the existing
    nonviable Spot Instances are terminated (after current gameplay ends) and are not replaced. SPOT_PREFERRED -
    (default value) Spot Instances are used"""

    game_server_protection_policy: Optional[GameServerProtectionPolicyGameServerGroupOrStr] = Field(
        default=UNSET, alias="GameServerProtectionPolicy"
    )
    """A flag that indicates whether instances in the game server group are protected from early termination.
    Unprotected instances that have active game servers running might be terminated during a scale-down event, causing
    players to be dropped from the game. Protected instances cannot be terminated while there are active game servers
    running except in the event of a forced game server group deletion. An exception to this is with Spot Instances,
    which can be terminated by Amazon Web Services regardless of protection status."""

    auto_scaling_group_arn: Optional[str] = Field(default=UNSET, alias="AutoScalingGroupArn")
    """A generated unique ID for the Amazon EC2 Auto Scaling group that is associated with this game server group."""

    status: Optional[StatusGameServerGroupOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the game server group. Possible statuses include: NEW - Amazon GameLift Servers FleetIQ has
    validated the CreateGameServerGroup() request. ACTIVATING - Amazon GameLift Servers FleetIQ is setting up a game
    server group, which includes creating an Auto Scaling group in your Amazon Web Services account. ACTIVE - The game
    server group has been successfully created. DELETE_SCHEDULED - A request to delete the game server group has been
    received. DELETING - Amazon GameLift Servers FleetIQ has received a valid DeleteGameServerGroup() request and is
    processing it. Amazon GameLift"""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """Additional information about the current game server group status. This information might provide additional
    insight on groups that are in ERROR status."""

    suspended_actions: Optional[list[SuspendedActionOrStr]] = Field(default=UNSET, alias="SuspendedActions")
    """A list of activities that are currently suspended for this game server group. If this property is empty, all
    activities are occurring."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """A timestamp that indicates when this game server group was last updated."""


class GameServerGroupDict(TypedDict):
    game_server_group_name: NotRequired[str]
    game_server_group_arn: NotRequired[str]
    role_arn: NotRequired[str]
    instance_definitions: NotRequired[list[InstanceDefinitionDict]]
    balancing_strategy: NotRequired[BalancingStrategyOrStr]
    game_server_protection_policy: NotRequired[GameServerProtectionPolicyGameServerGroupOrStr]
    auto_scaling_group_arn: NotRequired[str]
    status: NotRequired[StatusGameServerGroupOrStr]
    status_reason: NotRequired[str]
    suspended_actions: NotRequired[list[SuspendedActionOrStr]]
    creation_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
