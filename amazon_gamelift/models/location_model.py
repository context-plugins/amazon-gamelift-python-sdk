from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ping_beacon import PingBeacon, PingBeaconDict


class LocationModel(SdkBaseModel):
    location_name: Optional[str] = Field(default=UNSET, alias="LocationName")
    """The location's name."""

    location_arn: Optional[str] = Field(default=UNSET, alias="LocationArn")
    """The Amazon Resource Name (ARN) that is assigned to a custom location resource and uniquely identifies it. ARNs
    are unique across all Regions. Format is
    arn:aws:gamelift:::location/location-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912."""

    ping_beacon: Optional[PingBeacon] = Field(default=UNSET, alias="PingBeacon")


class LocationModelDict(TypedDict):
    location_name: NotRequired[str]
    location_arn: NotRequired[str]
    ping_beacon: NotRequired[PingBeaconDict]
