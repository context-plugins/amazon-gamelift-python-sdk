from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.balancing_strategy import BalancingStrategyOrStr
from .enums.game_server_protection_policy import GameServerProtectionPolicyOrStr
from .game_server_group_auto_scaling_policy import (
    GameServerGroupAutoScalingPolicy,
    GameServerGroupAutoScalingPolicyDict,
)
from .instance_definition import InstanceDefinition, InstanceDefinitionDict
from .launch_template_specification import LaunchTemplateSpecification, LaunchTemplateSpecificationDict
from .tag_model import TagModel, TagModelDict


class CreateGameServerGroupInput(SdkBaseModel):
    game_server_group_name: str = Field(alias="GameServerGroupName")
    """An identifier for the new game server group. This value is used to generate unique ARN identifiers for the Amazon
    EC2 Auto Scaling group and the Amazon GameLift Servers FleetIQ game server group. The name must be unique per Region
    per Amazon Web Services account."""

    role_arn: str = Field(alias="RoleArn")
    """The Amazon Resource Name (ARN) for an IAM role that allows Amazon GameLift Servers to access your Amazon EC2 Auto
    Scaling groups."""

    min_size: int = Field(alias="MinSize")
    """The minimum number of instances allowed in the Amazon EC2 Auto Scaling group. During automatic scaling events,
    Amazon GameLift Servers FleetIQ and Amazon EC2 do not scale down the group below this minimum. In production, this
    value should be set to at least 1. After the Auto Scaling group is created, update this value directly in the Auto
    Scaling group using the Amazon Web Services console or APIs."""

    max_size: int = Field(alias="MaxSize")
    """The maximum number of instances allowed in the Amazon EC2 Auto Scaling group. During automatic scaling events,
    Amazon GameLift Servers FleetIQ and EC2 do not scale up the group above this maximum. After the Auto Scaling group
    is created, update this value directly in the Auto Scaling group using the Amazon Web Services console or APIs."""

    launch_template: LaunchTemplateSpecification = Field(alias="LaunchTemplate")
    instance_definitions: list[InstanceDefinition] = Field(alias="InstanceDefinitions")
    """The Amazon EC2 instance types and sizes to use in the Auto Scaling group. The instance definitions must specify
    at least two different instance types that are supported by Amazon GameLift Servers FleetIQ. For more information on
    instance types, see EC2 Instance Types in the Amazon Elastic Compute Cloud User Guide. You can optionally specify
    capacity weighting for each instance type. If no weight value is specified for an instance type, it is set to the
    default value "1". For more information about capacity weighting, see Instance Weighting for Amazon EC2 Auto Scaling
    in the Amazon EC2 Auto Sca"""

    auto_scaling_policy: Optional[GameServerGroupAutoScalingPolicy] = Field(default=UNSET, alias="AutoScalingPolicy")
    balancing_strategy: Optional[BalancingStrategyOrStr] = Field(default=UNSET, alias="BalancingStrategy")
    """Indicates how Amazon GameLift Servers FleetIQ balances the use of Spot Instances and On-Demand Instances in the
    game server group. Method options include the following: SPOT_ONLY - Only Spot Instances are used in the game server
    group. If Spot Instances are unavailable or not viable for game hosting, the game server group provides no hosting
    capacity until Spot Instances can again be used. Until then, no new instances are started, and the existing
    nonviable Spot Instances are terminated (after current gameplay ends) and are not replaced. SPOT_PREFERRED -
    (default value) Spot Instances are used"""

    game_server_protection_policy: Optional[GameServerProtectionPolicyOrStr] = Field(
        default=UNSET, alias="GameServerProtectionPolicy"
    )
    """A flag that indicates whether instances in the game server group are protected from early termination.
    Unprotected instances that have active game servers running might be terminated during a scale-down event, causing
    players to be dropped from the game. Protected instances cannot be terminated while there are active game servers
    running except in the event of a forced game server group deletion. An exception to this is with Spot Instances,
    which can be terminated by Amazon Web Services regardless of protection status. This property is set to
    NO_PROTECTION by default."""

    vpc_subnets: Optional[list[str]] = Field(default=UNSET, alias="VpcSubnets")
    """A list of virtual private cloud (VPC) subnets to use with instances in the game server group. By default, all
    Amazon GameLift Servers FleetIQ-supported Availability Zones are used. You can use this parameter to specify VPCs
    that you've set up. This property cannot be updated after the game server group is created, and the corresponding
    Auto Scaling group will always use the property value that is set with this request, even if the Auto Scaling group
    is updated directly."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of labels to assign to the new game server group resource. Tags are developer-defined key-value pairs.
    Tagging Amazon Web Services resources is useful for resource management, access management, and cost allocation. For
    more information, see Tagging Amazon Web Services Resources in the Amazon Web Services General Reference."""


class CreateGameServerGroupInputDict(TypedDict):
    game_server_group_name: str
    role_arn: str
    min_size: int
    max_size: int
    launch_template: LaunchTemplateSpecificationDict
    instance_definitions: list[InstanceDefinitionDict]
    auto_scaling_policy: NotRequired[GameServerGroupAutoScalingPolicyDict]
    balancing_strategy: NotRequired[BalancingStrategyOrStr]
    game_server_protection_policy: NotRequired[GameServerProtectionPolicyOrStr]
    vpc_subnets: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
