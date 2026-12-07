from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScalingAdjustmentTypePutScalingPolicyInput(str, Enum):
    """The type of adjustment to make to a fleet's instance count: ChangeInCapacity -- add (or subtract) the scaling
    adjustment value from the current instance count. Positive values scale up while negative values scale down.
    ExactCapacity -- set the instance count to the scaling adjustment value. PercentChangeInCapacity -- increase or
    reduce the current instance count by the scaling adjustment, read as a percentage. Positive values scale up while
    negative values scale down; for example, a value of "-10" scales the fleet down by 10%."""

    CHANGE_IN_CAPACITY = "ChangeInCapacity"
    EXACT_CAPACITY = "ExactCapacity"
    PERCENT_CHANGE_IN_CAPACITY = "PercentChangeInCapacity"

    __str__ = str.__str__


ScalingAdjustmentTypePutScalingPolicyInputOrStr: TypeAlias = Annotated[
    ScalingAdjustmentTypePutScalingPolicyInput | str, open_enum_validator(ScalingAdjustmentTypePutScalingPolicyInput)
]
