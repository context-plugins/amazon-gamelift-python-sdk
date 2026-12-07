from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteGameSessionQueueInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """A descriptive label that is associated with game session queue. Queue names must be unique within each Region.
    You can use either the queue ID or ARN value."""


class DeleteGameSessionQueueInputDict(TypedDict):
    name: str
