from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImpairmentStrategy(str, Enum):
    """Determines what actions to take if a deployment fails validation. If the fleet is multi-location, this strategy
    applies across all fleet locations. ROLLBACK -- Returns all of the fleet's containers to the last successful
    deployment. MAINTAIN -- Keeps the containers that failed validation in place so that you can inspect them, and
    returns all other containers to the last successful deployment. Use this option when you're deploying a container
    image that you want to be able to debug on failure. Default value: MAINTAIN"""

    MAINTAIN = "MAINTAIN"
    ROLLBACK = "ROLLBACK"

    __str__ = str.__str__


ImpairmentStrategyOrStr: TypeAlias = Annotated[ImpairmentStrategy | str, open_enum_validator(ImpairmentStrategy)]
