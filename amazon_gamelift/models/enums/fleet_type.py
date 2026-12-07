from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FleetType(str, Enum):
    """Indicates whether to use On-Demand or Spot instances for this fleet. By default, this property is set to
    ON_DEMAND. Learn more about when to use On-Demand versus Spot Instances. This fleet property can't be changed after
    the fleet is created."""

    ON_DEMAND = "ON_DEMAND"
    SPOT = "SPOT"

    __str__ = str.__str__


FleetTypeOrStr: TypeAlias = Annotated[FleetType | str, open_enum_validator(FleetType)]
