from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .gameliftstreams_location_configuration import (
    GameliftstreamsLocationConfiguration,
    GameliftstreamsLocationConfigurationDict,
)


class StreamgroupsLocationsRequest(SdkBaseModel):
    location_configurations: list[GameliftstreamsLocationConfiguration] = Field(alias="LocationConfigurations")
    """A set of one or more locations and the streaming capacity for each location."""


class StreamgroupsLocationsRequestDict(TypedDict):
    location_configurations: list[GameliftstreamsLocationConfigurationDict]
