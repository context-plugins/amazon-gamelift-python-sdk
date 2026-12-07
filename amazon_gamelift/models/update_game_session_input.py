from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.player_session_creation_policy_update_game_session_input import (
    PlayerSessionCreationPolicyUpdateGameSessionInputOrStr,
)
from .enums.protection_policy_update_game_session_input import ProtectionPolicyUpdateGameSessionInputOrStr
from .game_property import GameProperty, GamePropertyDict


class UpdateGameSessionInput(SdkBaseModel):
    game_session_id: str = Field(alias="GameSessionId")
    """An identifier for the game session that is unique across all regions to update. The value is always a full ARN in
    the following format: For Home Region game session - arn:aws:gamelift:::gamesession//. For Remote Location game
    session - arn:aws:gamelift:::gamesession///."""

    maximum_player_session_count: Optional[int] = Field(default=UNSET, alias="MaximumPlayerSessionCount")
    """The maximum number of players that can be connected simultaneously to the game session."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with a game session. Session names do not need to be unique."""

    player_session_creation_policy: Optional[PlayerSessionCreationPolicyUpdateGameSessionInputOrStr] = Field(
        default=UNSET, alias="PlayerSessionCreationPolicy"
    )
    """A policy that determines whether the game session is accepting new players."""

    protection_policy: Optional[ProtectionPolicyUpdateGameSessionInputOrStr] = Field(
        default=UNSET, alias="ProtectionPolicy"
    )
    """Game session protection policy to apply to this game session only. NoProtection -- The game session can be
    terminated during a scale-down event. FullProtection -- If the game session is in an ACTIVE status, it cannot be
    terminated during a scale-down event."""

    game_properties: Optional[list[GameProperty]] = Field(default=UNSET, alias="GameProperties")
    """A set of key-value pairs that can store custom data in a game session. For example: {"Key": "difficulty",
    "Value": "novice"}. You can use this parameter to modify game properties in an active game session. This action adds
    new properties and modifies existing properties. There is no way to delete properties. For an example, see Update
    the value of a game property. Avoid using periods (".") in property keys if you plan to search for game sessions by
    properties. Property keys containing periods cannot be searched and will be filtered out from search results due to
    search index limitations. If yo"""


class UpdateGameSessionInputDict(TypedDict):
    game_session_id: str
    maximum_player_session_count: NotRequired[int]
    name: NotRequired[str]
    player_session_creation_policy: NotRequired[PlayerSessionCreationPolicyUpdateGameSessionInputOrStr]
    protection_policy: NotRequired[ProtectionPolicyUpdateGameSessionInputOrStr]
    game_properties: NotRequired[list[GamePropertyDict]]
