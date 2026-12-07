from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StreamSessionAccessNotReadyException(SdkBaseModel):
    message: str = Field(alias="Message")
    """Description of the error."""


class StreamSessionAccessNotReadyExceptionDict(TypedDict):
    message: str
