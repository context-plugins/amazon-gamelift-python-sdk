from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoutingStrategyType(str, Enum):
    """The routing type to filter results on. Use this parameter to retrieve only aliases with a certain routing type.
    To retrieve all aliases, leave this parameter empty. Possible routing types include the following: SIMPLE -- The
    alias resolves to one specific fleet. Use this type when routing to active fleets. TERMINAL -- The alias does not
    resolve to a fleet but instead can be used to display a message to the user. A terminal alias throws a
    TerminalRoutingStrategyException with the RoutingStrategy message embedded."""

    SIMPLE = "SIMPLE"
    TERMINAL = "TERMINAL"

    __str__ = str.__str__


RoutingStrategyTypeOrStr: TypeAlias = Annotated[RoutingStrategyType | str, open_enum_validator(RoutingStrategyType)]
