from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LocationConfiguration(SdkBaseModel):
    location: str = Field(alias="Location")
    """An Amazon Web Services Region code, such as us-west-2. For a list of supported Regions and Local Zones, see
    Amazon GameLift Servers service locations for managed hosting."""


class LocationConfigurationDict(TypedDict):
    location: str
