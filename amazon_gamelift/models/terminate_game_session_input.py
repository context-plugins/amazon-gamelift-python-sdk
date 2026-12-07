from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.termination_mode import TerminationModeOrStr


class TerminateGameSessionInput(SdkBaseModel):
    game_session_id: str = Field(alias="GameSessionId")
    """An identifier for the game session that is unique across all regions to be terminated. The value is always a full
    ARN in the following format: For Home Region game session - arn:aws:gamelift:::gamesession//. For Remote Location
    game session - arn:aws:gamelift:::gamesession///."""

    termination_mode: TerminationModeOrStr = Field(alias="TerminationMode")
    """The method to use to terminate the game session. Available methods include: TRIGGER_ON_PROCESS_TERMINATE –
    Prompts the Amazon GameLift Servers service to send an OnProcessTerminate() callback to the server process and
    initiate the normal game session shutdown sequence. The OnProcessTerminate method, which is implemented in the game
    server code, must include a call to the server SDK action ProcessEnding(), which is how the server process signals
    to Amazon GameLift Servers that a game session is ending. If the server process doesn't call ProcessEnding(), the
    game session termination won't conclu"""


class TerminateGameSessionInputDict(TypedDict):
    game_session_id: str
    termination_mode: TerminationModeOrStr
