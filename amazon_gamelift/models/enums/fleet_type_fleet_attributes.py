from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FleetTypeFleetAttributes(str, Enum):
    """Indicates whether the fleet uses On-Demand or Spot instances. For more information, see On-Demand versus Spot
    Instances. This fleet property can't be changed after the fleet is created."""

    ON_DEMAND = "ON_DEMAND"
    SPOT = "SPOT"

    __str__ = str.__str__


FleetTypeFleetAttributesOrStr: TypeAlias = Annotated[
    FleetTypeFleetAttributes | str, open_enum_validator(FleetTypeFleetAttributes)
]
