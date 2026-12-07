from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PlayerConnectionEndpoint(SdkBaseModel):
    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """IP address for connecting to the game session. When player gateway is enabled, this is a player gateway IP
    address. When player gateway is disabled, this is the game server IP address."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Port number for connecting to the game session. When player gateway is enabled, this is a player gateway port.
    When player gateway is disabled, this is the game server port."""


class PlayerConnectionEndpointDict(TypedDict):
    ip_address: NotRequired[str]
    port: NotRequired[int]
