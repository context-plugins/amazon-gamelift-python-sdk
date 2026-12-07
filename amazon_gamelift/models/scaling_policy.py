from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_operator import ComparisonOperatorOrStr
from .enums.metric_name import MetricNameOrStr
from .enums.policy_type import PolicyTypeOrStr
from .enums.scaling_adjustment_type import ScalingAdjustmentTypeOrStr
from .enums.status_scaling_policy import StatusScalingPolicyOrStr
from .enums.update_status_scaling_policy import UpdateStatusScalingPolicyOrStr
from .target_configuration import TargetConfiguration, TargetConfigurationDict


class ScalingPolicy(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet that is associated with this scaling policy."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers fleet resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with a fleet's scaling policy. Policy names do not need to be unique."""

    status: Optional[StatusScalingPolicyOrStr] = Field(default=UNSET, alias="Status")
    """Current status of the scaling policy. The scaling policy can be in force only when in an ACTIVE status. Scaling
    policies can be suspended for individual fleets. If the policy is suspended for a fleet, the policy status does not
    change. ACTIVE -- The scaling policy can be used for auto-scaling a fleet. UPDATE_REQUESTED -- A request to update
    the scaling policy has been received. UPDATING -- A change is being made to the scaling policy. DELETE_REQUESTED --
    A request to delete the scaling policy has been received. DELETING -- The scaling policy is being deleted. DELETED
    -- The scaling policy has"""

    scaling_adjustment: Optional[int] = Field(default=UNSET, alias="ScalingAdjustment")
    """Amount of adjustment to make, based on the scaling adjustment type."""

    scaling_adjustment_type: Optional[ScalingAdjustmentTypeOrStr] = Field(default=UNSET, alias="ScalingAdjustmentType")
    """The type of adjustment to make to a fleet's instance count. ChangeInCapacity -- add (or subtract) the scaling
    adjustment value from the current instance count. Positive values scale up while negative values scale down.
    ExactCapacity -- set the instance count to the scaling adjustment value. PercentChangeInCapacity -- increase or
    reduce the current instance count by the scaling adjustment, read as a percentage. Positive values scale up while
    negative values scale down."""

    comparison_operator: Optional[ComparisonOperatorOrStr] = Field(default=UNSET, alias="ComparisonOperator")
    """Comparison operator to use when measuring a metric against the threshold value."""

    threshold: Optional[float] = Field(default=UNSET, alias="Threshold")
    """Metric value used to trigger a scaling event."""

    evaluation_periods: Optional[int] = Field(default=UNSET, alias="EvaluationPeriods")
    """Length of time (in minutes) the metric must be at or beyond the threshold before a scaling event is triggered."""

    metric_name: Optional[MetricNameOrStr] = Field(default=UNSET, alias="MetricName")
    """Name of the Amazon GameLift Servers-defined metric that is used to trigger a scaling adjustment. For detailed
    descriptions of fleet metrics, see Monitor Amazon GameLift Servers with Amazon CloudWatch. ActivatingGameSessions --
    Game sessions in the process of being created. ActiveGameSessions -- Game sessions that are currently running.
    ActiveInstances -- Fleet instances that are currently running at least one game session. AvailableGameSessions --
    Additional game sessions that a fleet could host simultaneously, given current capacity. AvailablePlayerSessions --
    Empty player slots in currently"""

    policy_type: Optional[PolicyTypeOrStr] = Field(default=UNSET, alias="PolicyType")
    """The type of scaling policy to create. For a target-based policy, set the parameter MetricName to
    'PercentAvailableGameSessions' and specify a TargetConfiguration. For a rule-based policy set the following
    parameters: MetricName, ComparisonOperator, Threshold, EvaluationPeriods, ScalingAdjustmentType, and
    ScalingAdjustment."""

    target_configuration: Optional[TargetConfiguration] = Field(default=UNSET, alias="TargetConfiguration")
    update_status: Optional[UpdateStatusScalingPolicyOrStr] = Field(default=UNSET, alias="UpdateStatus")
    """The current status of the fleet's scaling policies in a requested fleet location. The status PENDING_UPDATE
    indicates that an update was requested for the fleet but has not yet been completed for the location."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The fleet location."""


class ScalingPolicyDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusScalingPolicyOrStr]
    scaling_adjustment: NotRequired[int]
    scaling_adjustment_type: NotRequired[ScalingAdjustmentTypeOrStr]
    comparison_operator: NotRequired[ComparisonOperatorOrStr]
    threshold: NotRequired[float]
    evaluation_periods: NotRequired[int]
    metric_name: NotRequired[MetricNameOrStr]
    policy_type: NotRequired[PolicyTypeOrStr]
    target_configuration: NotRequired[TargetConfigurationDict]
    update_status: NotRequired[UpdateStatusScalingPolicyOrStr]
    location: NotRequired[str]
