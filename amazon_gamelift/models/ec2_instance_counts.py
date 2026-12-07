from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2InstanceCounts(SdkBaseModel):
    desired: Optional[int] = Field(default=UNSET, alias="DESIRED")
    """Requested number of active instances. Amazon GameLift Servers takes action as needed to maintain the desired
    number of instances. Capacity is scaled up or down by changing the desired instances. A change in the desired
    instances value can take up to 1 minute to be reflected when viewing a fleet's capacity settings."""

    minimum: Optional[int] = Field(default=UNSET, alias="MINIMUM")
    """The minimum instance count value allowed."""

    maximum: Optional[int] = Field(default=UNSET, alias="MAXIMUM")
    """The maximum instance count value allowed."""

    pending: Optional[int] = Field(default=UNSET, alias="PENDING")
    """Number of instances that are starting but not yet active."""

    active: Optional[int] = Field(default=UNSET, alias="ACTIVE")
    """Actual number of instances that are ready to host game sessions."""

    idle: Optional[int] = Field(default=UNSET, alias="IDLE")
    """Number of active instances that are not currently hosting a game session."""

    terminating: Optional[int] = Field(default=UNSET, alias="TERMINATING")
    """Number of instances that are no longer active but haven't yet been terminated."""


class Ec2InstanceCountsDict(TypedDict):
    desired: NotRequired[int]
    minimum: NotRequired[int]
    maximum: NotRequired[int]
    pending: NotRequired[int]
    active: NotRequired[int]
    idle: NotRequired[int]
    terminating: NotRequired[int]
