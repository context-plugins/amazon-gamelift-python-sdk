from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.balancing_strategy import BalancingStrategyOrStr
from .enums.game_server_protection_policy import GameServerProtectionPolicyOrStr
from .instance_definition import InstanceDefinition, InstanceDefinitionDict


class UpdateGameServerGroupInput(SdkBaseModel):
    game_server_group_name: str = Field(alias="GameServerGroupName")
    """A unique identifier for the game server group. Use either the name or ARN value."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) for an IAM role that allows Amazon GameLift Servers to access your Amazon EC2 Auto
    Scaling groups."""

    instance_definitions: Optional[list[InstanceDefinition]] = Field(default=UNSET, alias="InstanceDefinitions")
    """An updated list of Amazon EC2 instance types to use in the Auto Scaling group. The instance definitions must
    specify at least two different instance types that are supported by Amazon GameLift Servers FleetIQ. This updated
    list replaces the entire current list of instance definitions for the game server group. For more information on
    instance types, see EC2 Instance Types in the Amazon EC2 User Guide. You can optionally specify capacity weighting
    for each instance type. If no weight value is specified for an instance type, it is set to the default value "1".
    For more information about capacity"""

    game_server_protection_policy: Optional[GameServerProtectionPolicyOrStr] = Field(
        default=UNSET, alias="GameServerProtectionPolicy"
    )
    """A flag that indicates whether instances in the game server group are protected from early termination.
    Unprotected instances that have active game servers running might be terminated during a scale-down event, causing
    players to be dropped from the game. Protected instances cannot be terminated while there are active game servers
    running except in the event of a forced game server group deletion. An exception to this is with Spot Instances,
    which can be terminated by Amazon Web Services regardless of protection status. This property is set to
    NO_PROTECTION by default."""

    balancing_strategy: Optional[BalancingStrategyOrStr] = Field(default=UNSET, alias="BalancingStrategy")
    """Indicates how Amazon GameLift Servers FleetIQ balances the use of Spot Instances and On-Demand Instances in the
    game server group. Method options include the following: SPOT_ONLY - Only Spot Instances are used in the game server
    group. If Spot Instances are unavailable or not viable for game hosting, the game server group provides no hosting
    capacity until Spot Instances can again be used. Until then, no new instances are started, and the existing
    nonviable Spot Instances are terminated (after current gameplay ends) and are not replaced. SPOT_PREFERRED -
    (default value) Spot Instances are used"""


class UpdateGameServerGroupInputDict(TypedDict):
    game_server_group_name: str
    role_arn: NotRequired[str]
    instance_definitions: NotRequired[list[InstanceDefinitionDict]]
    game_server_protection_policy: NotRequired[GameServerProtectionPolicyOrStr]
    balancing_strategy: NotRequired[BalancingStrategyOrStr]
