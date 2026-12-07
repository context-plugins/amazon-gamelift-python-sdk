from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.player_gateway_status_amazon_game_lift_container_fleet_api import (
    PlayerGatewayStatusAmazonGameLiftContainerFleetApiOrStr,
)
from .enums.status_container_fleet_location_attributes import StatusContainerFleetLocationAttributesOrStr


class ContainerFleetLocationAttributes(SdkBaseModel):
    location: Optional[str] = Field(default=UNSET, alias="Location")
    """A location identifier."""

    status: Optional[StatusContainerFleetLocationAttributesOrStr] = Field(default=UNSET, alias="Status")
    """The status of fleet activity in the location. PENDING -- A new container fleet has been requested. CREATING -- A
    new container fleet resource is being created. CREATED -- A new container fleet resource has been created. No fleet
    instances have been deployed. ACTIVATING -- New container fleet instances are being deployed. ACTIVE -- The
    container fleet has been deployed and is ready to host game sessions. UPDATING -- The container fleet is being
    updated. A deployment is in progress. EXPIRED -- The container fleet has been expired. The fleet is scaled down to
    zero instances and cannot host new ga"""

    player_gateway_status: Optional[PlayerGatewayStatusAmazonGameLiftContainerFleetApiOrStr] = Field(
        default=UNSET, alias="PlayerGatewayStatus"
    )
    """The current status of player gateway in this location for this container fleet. Note, even if a container fleet
    has PlayerGatewayMode configured as ENABLED, player gateway might not be available in a specific location. For more
    information about locations where player gateway is supported, see Amazon GameLift Servers service locations.
    Possible values include: ENABLED -- Player gateway is available for this container fleet location. DISABLED --
    Player gateway is not available for this container fleet location."""


class ContainerFleetLocationAttributesDict(TypedDict):
    location: NotRequired[str]
    status: NotRequired[StatusContainerFleetLocationAttributesOrStr]
    player_gateway_status: NotRequired[PlayerGatewayStatusAmazonGameLiftContainerFleetApiOrStr]
