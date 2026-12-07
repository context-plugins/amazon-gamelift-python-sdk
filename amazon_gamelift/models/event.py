from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.event_code import EventCodeOrStr


class Event(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="EventId")
    """A unique identifier for a fleet event."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """A unique identifier for an event resource, such as a fleet ID."""

    event_code: Optional[EventCodeOrStr] = Field(default=UNSET, alias="EventCode")
    """The type of event being logged. Fleet state transition events: FLEET_CREATED -- A fleet resource was successfully
    created with a status of NEW. Event messaging includes the fleet ID. FLEET_STATE_DOWNLOADING -- Fleet status changed
    from NEW to DOWNLOADING. Amazon GameLift Servers is downloading the compressed build and running install scripts.
    FLEET_STATE_VALIDATING -- Fleet status changed from DOWNLOADING to VALIDATING. Amazon GameLift Servers has
    successfully installed build and is now validating the build files. FLEET_STATE_BUILDING -- Fleet status changed
    from VALIDATING to BUILDING. Amazon"""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Additional information related to the event."""

    event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EventTime")
    """Time stamp indicating when this event occurred. Format is a number expressed in Unix time as milliseconds (for
    example "1469498468.057")."""

    pre_signed_log_url: Optional[str] = Field(default=UNSET, alias="PreSignedLogUrl")
    """Location of stored logs with additional detail that is related to the event. This is useful for debugging issues.
    The URL is valid for 15 minutes. You can also access fleet creation logs through the Amazon GameLift Servers
    console."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of times that this event occurred."""


class EventDict(TypedDict):
    event_id: NotRequired[str]
    resource_id: NotRequired[str]
    event_code: NotRequired[EventCodeOrStr]
    message: NotRequired[str]
    event_time: NotRequired[RFC3339DateTime]
    pre_signed_log_url: NotRequired[str]
    count: NotRequired[int]
