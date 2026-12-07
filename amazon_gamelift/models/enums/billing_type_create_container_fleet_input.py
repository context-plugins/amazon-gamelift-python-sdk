from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingTypeCreateContainerFleetInput(str, Enum):
    """Indicates whether to use On-Demand or Spot instances for this fleet. Learn more about when to use On-Demand
    versus Spot Instances. This fleet property can't be changed after the fleet is created. By default, this property is
    set to ON_DEMAND. You can't update this fleet property later."""

    ON_DEMAND = "ON_DEMAND"
    SPOT = "SPOT"

    __str__ = str.__str__


BillingTypeCreateContainerFleetInputOrStr: TypeAlias = Annotated[
    BillingTypeCreateContainerFleetInput | str, open_enum_validator(BillingTypeCreateContainerFleetInput)
]
