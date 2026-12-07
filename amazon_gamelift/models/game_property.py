from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GameProperty(SdkBaseModel):
    key: str = Field(alias="Key")
    """The game property identifier. Avoid using periods (".") in property keys if you plan to search for game sessions
    by properties. Property keys containing periods cannot be searched and will be filtered out from search results due
    to search index limitations. If you use SearchGameSessions API, there is a limit of 500 game property keys across
    all game sessions and all fleets per region. If the limit is exceeded, there will potentially be game session
    entries missing from SearchGameSessions API results."""

    value: str = Field(alias="Value")
    """The game property value."""


class GamePropertyDict(TypedDict):
    key: str
    value: str
