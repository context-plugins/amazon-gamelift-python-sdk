from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConnectionPortRange(SdkBaseModel):
    from_port: int = Field(alias="FromPort")
    """Starting value for the port range."""

    to_port: int = Field(alias="ToPort")
    """Ending value for the port. Port numbers are end-inclusive. This value must be equal to or greater than
    FromPort."""


class ConnectionPortRangeDict(TypedDict):
    from_port: int
    to_port: int
