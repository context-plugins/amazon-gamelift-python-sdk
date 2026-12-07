from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.player_gateway_status import PlayerGatewayStatusOrStr
from .enums.status_location_state import StatusLocationStateOrStr


class LocationState(SdkBaseModel):
    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The fleet location, expressed as an Amazon Web Services Region code such as us-west-2."""

    status: Optional[StatusLocationStateOrStr] = Field(default=UNSET, alias="Status")
    """The life-cycle status of a fleet location."""

    player_gateway_status: Optional[PlayerGatewayStatusOrStr] = Field(default=UNSET, alias="PlayerGatewayStatus")
    """The current status of player gateway in this location for this fleet. Note, even if a fleet has PlayerGatewayMode
    configured as ENABLED, player gateway might not be available in a specific location. For more information about
    locations where player gateway is supported, see Amazon GameLift Servers service locations. Possible values include:
    ENABLED -- Player gateway is available for this fleet location. DISABLED -- Player gateway is not available for this
    fleet location."""


class LocationStateDict(TypedDict):
    location: NotRequired[str]
    status: NotRequired[StatusLocationStateOrStr]
    player_gateway_status: NotRequired[PlayerGatewayStatusOrStr]
