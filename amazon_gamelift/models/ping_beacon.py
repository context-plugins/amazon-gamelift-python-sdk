from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .udp_endpoint import UdpEndpoint, UdpEndpointDict


class PingBeacon(SdkBaseModel):
    udp_endpoint: Optional[UdpEndpoint] = Field(default=UNSET, alias="UDPEndpoint")


class PingBeaconDict(TypedDict):
    udp_endpoint: NotRequired[UdpEndpointDict]
