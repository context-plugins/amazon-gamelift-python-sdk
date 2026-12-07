from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingType(str, Enum):
    """Indicates whether the fleet uses On-Demand or Spot instances for this fleet. Learn more about when to use
    On-Demand versus Spot Instances. You can't update this fleet property. By default, this property is set to
    ON_DEMAND."""

    ON_DEMAND = "ON_DEMAND"
    SPOT = "SPOT"

    __str__ = str.__str__


BillingTypeOrStr: TypeAlias = Annotated[BillingType | str, open_enum_validator(BillingType)]
