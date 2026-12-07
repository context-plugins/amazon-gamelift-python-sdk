from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_status import InstanceStatusOrStr


class ClaimFilterOption(SdkBaseModel):
    instance_statuses: Optional[list[InstanceStatusOrStr]] = Field(default=UNSET, alias="InstanceStatuses")
    """List of instance statuses that game servers may be claimed on. If provided, the list must contain the ACTIVE
    status."""


class ClaimFilterOptionDict(TypedDict):
    instance_statuses: NotRequired[list[InstanceStatusOrStr]]
