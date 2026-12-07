from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcPeeringConnectionStatus(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """Code indicating the status of a VPC peering connection."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Additional messaging associated with the connection status."""


class VpcPeeringConnectionStatusDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
