from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_operator_put_scaling_policy_input import ComparisonOperatorPutScalingPolicyInputOrStr
from .enums.metric_name import MetricNameOrStr
from .enums.policy_type import PolicyTypeOrStr
from .enums.scaling_adjustment_type_put_scaling_policy_input import ScalingAdjustmentTypePutScalingPolicyInputOrStr
from .target_configuration import TargetConfiguration, TargetConfigurationDict


class PutScalingPolicyInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """A descriptive label that is associated with a fleet's scaling policy. Policy names do not need to be unique. A
    fleet can have only one scaling policy with the same name."""

    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to apply this policy to. You can use either the fleet ID or ARN value. The
    fleet cannot be in any of the following statuses: ERROR or DELETING."""

    scaling_adjustment: Optional[int] = Field(default=UNSET, alias="ScalingAdjustment")
    """Amount of adjustment to make, based on the scaling adjustment type."""

    scaling_adjustment_type: Optional[ScalingAdjustmentTypePutScalingPolicyInputOrStr] = Field(
        default=UNSET, alias="ScalingAdjustmentType"
    )
    """The type of adjustment to make to a fleet's instance count: ChangeInCapacity -- add (or subtract) the scaling
    adjustment value from the current instance count. Positive values scale up while negative values scale down.
    ExactCapacity -- set the instance count to the scaling adjustment value. PercentChangeInCapacity -- increase or
    reduce the current instance count by the scaling adjustment, read as a percentage. Positive values scale up while
    negative values scale down; for example, a value of "-10" scales the fleet down by 10%."""

    threshold: Optional[float] = Field(default=UNSET, alias="Threshold")
    """Metric value used to trigger a scaling event."""

    comparison_operator: Optional[ComparisonOperatorPutScalingPolicyInputOrStr] = Field(
        default=UNSET, alias="ComparisonOperator"
    )
    """Comparison operator to use when measuring the metric against the threshold value."""

    evaluation_periods: Optional[int] = Field(default=UNSET, alias="EvaluationPeriods")
    """Length of time (in minutes) the metric must be at or beyond the threshold before a scaling event is triggered."""

    metric_name: MetricNameOrStr = Field(alias="MetricName")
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


class PutScalingPolicyInputDict(TypedDict):
    name: str
    fleet_id: str
    scaling_adjustment: NotRequired[int]
    scaling_adjustment_type: NotRequired[ScalingAdjustmentTypePutScalingPolicyInputOrStr]
    threshold: NotRequired[float]
    comparison_operator: NotRequired[ComparisonOperatorPutScalingPolicyInputOrStr]
    evaluation_periods: NotRequired[int]
    metric_name: MetricNameOrStr
    policy_type: NotRequired[PolicyTypeOrStr]
    target_configuration: NotRequired[TargetConfigurationDict]
