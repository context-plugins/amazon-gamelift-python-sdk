from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GameSessionQueueDestination(SdkBaseModel):
    destination_arn: Optional[str] = Field(default=UNSET, alias="DestinationArn")
    """The Amazon Resource Name (ARN) that is assigned to fleet or fleet alias. ARNs, which include a fleet ID or alias
    ID and a Region name, provide a unique identifier across all Regions."""


class GameSessionQueueDestinationDict(TypedDict):
    destination_arn: NotRequired[str]
