from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include import IncludeOrStr


class LinuxCapabilities(SdkBaseModel):
    include: Optional[list[IncludeOrStr]] = Field(default=UNSET, alias="Include")
    """The list of Linux capabilities to add to the container's default configuration. Specify each capability as a
    string from the set of supported capability names (for example, NET_BIND_SERVICE or SYS_PTRACE)."""


class LinuxCapabilitiesDict(TypedDict):
    include: NotRequired[list[IncludeOrStr]]
