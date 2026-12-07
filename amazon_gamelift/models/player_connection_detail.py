from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .player_connection_endpoint import PlayerConnectionEndpoint, PlayerConnectionEndpointDict


class PlayerConnectionDetail(SdkBaseModel):
    player_id: Optional[str] = Field(default=UNSET, alias="PlayerId")
    """A unique identifier for a player associated with this connection."""

    endpoints: Optional[list[PlayerConnectionEndpoint]] = Field(default=UNSET, alias="Endpoints")
    """List of connection endpoints for the game client. Your game client uses these IP address(es) and port(s) to
    connect to the game session. When player gateway is enabled, these are relay endpoints with benefits such as DDoS
    protection. When disabled, this is the game server endpoint."""

    player_gateway_token: Optional[str] = Field(default=UNSET, alias="PlayerGatewayToken")
    """Access token that your game client must prepend to all traffic sent through player gateway. Player gateway
    verifies identity and authorizes connection based on this token. This value is empty when player gateway is
    disabled."""

    expiration: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Expiration")
    """When player gateway is enabled, this is the timestamp indicating when player gateway token expires. Your game
    backend should call GetPlayerConnectionDetails to retrieve fresh connection information for your game clients before
    this time. Format is a number expressed in Unix time as milliseconds (for example "1469498468.057"). This value is
    empty when player gateway is disabled."""


class PlayerConnectionDetailDict(TypedDict):
    player_id: NotRequired[str]
    endpoints: NotRequired[list[PlayerConnectionEndpointDict]]
    player_gateway_token: NotRequired[str]
    expiration: NotRequired[RFC3339DateTime]
