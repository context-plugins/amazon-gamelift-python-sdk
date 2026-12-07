from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The type of routing strategy for the alias. Possible routing types include the following: SIMPLE - The alias
    resolves to one specific fleet. Use this type when routing to active fleets. TERMINAL - The alias does not resolve
    to a fleet but instead can be used to display a message to the user. A terminal alias throws a
    TerminalRoutingStrategyException with the message embedded."""

    SIMPLE = "SIMPLE"
    TERMINAL = "TERMINAL"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
