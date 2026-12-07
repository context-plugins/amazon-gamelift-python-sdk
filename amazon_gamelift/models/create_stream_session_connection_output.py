from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateStreamSessionConnectionOutput(SdkBaseModel):
    signal_response: Optional[str] = Field(default=UNSET, alias="SignalResponse")
    """The WebRTC answer string that the stream server generates in response to the SignalRequest."""


class CreateStreamSessionConnectionOutputDict(TypedDict):
    signal_response: NotRequired[str]
