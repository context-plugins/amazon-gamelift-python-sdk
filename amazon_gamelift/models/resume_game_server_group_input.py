from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.resume_action import ResumeActionOrStr


class ResumeGameServerGroupInput(SdkBaseModel):
    game_server_group_name: str = Field(alias="GameServerGroupName")
    """A unique identifier for the game server group. Use either the name or ARN value."""

    resume_actions: list[ResumeActionOrStr] = Field(alias="ResumeActions")
    """The activity to resume for this game server group."""


class ResumeGameServerGroupInputDict(TypedDict):
    game_server_group_name: str
    resume_actions: list[ResumeActionOrStr]
