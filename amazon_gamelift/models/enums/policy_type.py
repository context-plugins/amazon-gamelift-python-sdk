from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyType(str, Enum):
    """The type of scaling policy to create. For a target-based policy, set the parameter MetricName to
    'PercentAvailableGameSessions' and specify a TargetConfiguration. For a rule-based policy set the following
    parameters: MetricName, ComparisonOperator, Threshold, EvaluationPeriods, ScalingAdjustmentType, and
    ScalingAdjustment."""

    RULE_BASED = "RuleBased"
    TARGET_BASED = "TargetBased"

    __str__ = str.__str__


PolicyTypeOrStr: TypeAlias = Annotated[PolicyType | str, open_enum_validator(PolicyType)]
