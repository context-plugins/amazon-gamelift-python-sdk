from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UdpEndpoint(SdkBaseModel):
    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The domain name of the UDP endpoint."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number of the UDP endpoint. For Amazon GameLift Servers ping beacons, this is typically port 7770."""


class UdpEndpointDict(TypedDict):
    domain: NotRequired[str]
    port: NotRequired[int]
