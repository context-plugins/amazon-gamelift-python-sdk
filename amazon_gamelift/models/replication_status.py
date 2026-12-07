from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_replication_status import StatusReplicationStatusOrStr


class ReplicationStatus(SdkBaseModel):
    location: Optional[str] = Field(default=UNSET, alias="Location")
    """A location's name. For example, us-east-1. For a complete list of locations that Amazon GameLift Streams
    supports, refer to Regions, quotas, and limitations in the Amazon GameLift Streams Developer Guide."""

    status: Optional[StatusReplicationStatusOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the replication process."""


class ReplicationStatusDict(TypedDict):
    location: NotRequired[str]
    status: NotRequired[StatusReplicationStatusOrStr]
