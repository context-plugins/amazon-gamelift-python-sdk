from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonOperatorPutScalingPolicyInput(str, Enum):
    """Comparison operator to use when measuring the metric against the threshold value."""

    GREATER_THAN_OR_EQUAL_TO_THRESHOLD = "GreaterThanOrEqualToThreshold"
    GREATER_THAN_THRESHOLD = "GreaterThanThreshold"
    LESS_THAN_THRESHOLD = "LessThanThreshold"
    LESS_THAN_OR_EQUAL_TO_THRESHOLD = "LessThanOrEqualToThreshold"

    __str__ = str.__str__


ComparisonOperatorPutScalingPolicyInputOrStr: TypeAlias = Annotated[
    ComparisonOperatorPutScalingPolicyInput | str, open_enum_validator(ComparisonOperatorPutScalingPolicyInput)
]
