from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gameliftstreams_location_configuration import (
    GameliftstreamsLocationConfiguration,
    GameliftstreamsLocationConfigurationDict,
)


class StreamgroupsRequestUpdateStreamGroup(SdkBaseModel):
    location_configurations: Optional[list[GameliftstreamsLocationConfiguration]] = Field(
        default=UNSET, alias="LocationConfigurations"
    )
    """A set of one or more locations and the streaming capacity for each location."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A descriptive label for the stream group."""

    default_application_identifier: Optional[str] = Field(default=UNSET, alias="DefaultApplicationIdentifier")
    """The unique identifier of the Amazon GameLift Streams application that you want to set as the default application
    in a stream group. The application that you specify must be in READY status. The default application is pre-cached
    on always-on compute resources, reducing stream startup times. Other applications are automatically cached as
    needed. Note that this parameter only sets the default application in a stream group. To associate a new application
    to an existing stream group, you must use AssociateApplications. When you switch default applications in a stream
    group, it can take up to a few"""


class StreamgroupsRequestUpdateStreamGroupDict(TypedDict):
    location_configurations: NotRequired[list[GameliftstreamsLocationConfigurationDict]]
    description: NotRequired[str]
    default_application_identifier: NotRequired[str]
