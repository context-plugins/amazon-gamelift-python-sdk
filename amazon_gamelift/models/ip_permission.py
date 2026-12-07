from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.protocol import ProtocolOrStr


class IpPermission(SdkBaseModel):
    from_port: int = Field(alias="FromPort")
    """A starting value for a range of allowed port numbers. For fleets using Linux builds, only ports 22 and 1026-60000
    are valid. For fleets using Windows builds, only ports 1026-60000 are valid."""

    to_port: int = Field(alias="ToPort")
    """An ending value for a range of allowed port numbers. Port numbers are end-inclusive. This value must be equal to
    or greater than FromPort. For fleets using Linux builds, only ports 22 and 1026-60000 are valid. For fleets using
    Windows builds, only ports 1026-60000 are valid."""

    ip_range: str = Field(alias="IpRange")
    """A range of allowed IP addresses. This value must be expressed in CIDR notation. Example: "000.000.000.000/[subnet
    mask]" or optionally the shortened version "0.0.0.0/[subnet mask]"."""

    protocol: ProtocolOrStr = Field(alias="Protocol")
    """The network communication protocol used by the fleet."""


class IpPermissionDict(TypedDict):
    from_port: int
    to_port: int
    ip_range: str
    protocol: ProtocolOrStr
