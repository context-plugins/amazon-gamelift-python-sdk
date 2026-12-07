from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BalancingStrategy(str, Enum):
    """Indicates how Amazon GameLift Servers FleetIQ balances the use of Spot Instances and On-Demand Instances in the
    game server group. Method options include the following: SPOT_ONLY - Only Spot Instances are used in the game server
    group. If Spot Instances are unavailable or not viable for game hosting, the game server group provides no hosting
    capacity until Spot Instances can again be used. Until then, no new instances are started, and the existing
    nonviable Spot Instances are terminated (after current gameplay ends) and are not replaced. SPOT_PREFERRED -
    (default value) Spot Instances are used"""

    SPOT_ONLY = "SPOT_ONLY"
    SPOT_PREFERRED = "SPOT_PREFERRED"
    ON_DEMAND_ONLY = "ON_DEMAND_ONLY"

    __str__ = str.__str__


BalancingStrategyOrStr: TypeAlias = Annotated[BalancingStrategy | str, open_enum_validator(BalancingStrategy)]
