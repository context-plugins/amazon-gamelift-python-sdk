from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ThrottlingException(SdkBaseModel):
    message: str = Field(alias="Message")
    """Description of the error."""


class ThrottlingExceptionDict(TypedDict):
    message: str
