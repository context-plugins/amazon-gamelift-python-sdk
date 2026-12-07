from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class RoutingStrategy(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The type of routing strategy for the alias. Possible routing types include the following: SIMPLE - The alias
    resolves to one specific fleet. Use this type when routing to active fleets. TERMINAL - The alias does not resolve
    to a fleet but instead can be used to display a message to the user. A terminal alias throws a
    TerminalRoutingStrategyException with the message embedded."""

    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet that the alias points to. This value is the fleet ID, not the fleet ARN."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message text to be used with a terminal routing strategy."""


class RoutingStrategyDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    fleet_id: NotRequired[str]
    message: NotRequired[str]
