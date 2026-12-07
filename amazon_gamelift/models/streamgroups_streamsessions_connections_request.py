from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StreamgroupsStreamsessionsConnectionsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique identifier that represents a client request. The request is idempotent, which ensures that an API
    request completes only once. When users send a request, Amazon GameLift Streams automatically populates this
    field."""

    signal_request: str = Field(alias="SignalRequest")
    """A WebRTC ICE offer string to use when initializing a WebRTC connection. The offer is a very long JSON string.
    Provide the string as a text value in quotes. The offer must be newly generated, not the same offer provided to
    StartStreamSession."""


class StreamgroupsStreamsessionsConnectionsRequestDict(TypedDict):
    client_token: NotRequired[str]
    signal_request: str
