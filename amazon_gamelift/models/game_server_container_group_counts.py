from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GameServerContainerGroupCounts(SdkBaseModel):
    pending: Optional[int] = Field(default=UNSET, alias="PENDING")
    """The number of container groups that are starting up but haven't yet registered."""

    active: Optional[int] = Field(default=UNSET, alias="ACTIVE")
    """The number of container groups that have active game sessions."""

    idle: Optional[int] = Field(default=UNSET, alias="IDLE")
    """The number of container groups that have no active game sessions."""

    terminating: Optional[int] = Field(default=UNSET, alias="TERMINATING")
    """The number of container groups that are in the process of shutting down."""


class GameServerContainerGroupCountsDict(TypedDict):
    pending: NotRequired[int]
    active: NotRequired[int]
    idle: NotRequired[int]
    terminating: NotRequired[int]
