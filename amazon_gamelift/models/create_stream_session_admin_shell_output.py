from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateStreamSessionAdminShellOutput(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="SessionId")
    """An Amazon Web Services Systems Manager session identifier that uniquely identifies the requested terminal
    session. Use this value with the Amazon Web Services Systems Manager Session Manager plugin."""

    stream_url: Optional[str] = Field(default=UNSET, alias="StreamUrl")
    """An Amazon Web Services Systems Manager WebSocket connection endpoint for the requested terminal session."""

    token_value: Optional[str] = Field(default=UNSET, alias="TokenValue")
    """An Amazon Web Services Systems Manager authentication token that authenticates your access to the session ID and
    WebSocket URL. This token must be treated with the same level of security as other user credentials. The token value
    is only valid for establishing a new connection within 60 seconds of generation."""


class CreateStreamSessionAdminShellOutputDict(TypedDict):
    session_id: NotRequired[str]
    stream_url: NotRequired[str]
    token_value: NotRequired[str]
