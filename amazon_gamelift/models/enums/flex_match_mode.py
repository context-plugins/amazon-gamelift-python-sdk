from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlexMatchMode(str, Enum):
    """Indicates whether this matchmaking configuration is being used with Amazon GameLift Servers hosting or as a
    standalone matchmaking solution. STANDALONE - FlexMatch forms matches and returns match information, including
    players and team assignments, in a MatchmakingSucceeded event. WITH_QUEUE - FlexMatch forms matches and uses the
    specified Amazon GameLift Servers queue to start a game session for the match."""

    STANDALONE = "STANDALONE"
    WITH_QUEUE = "WITH_QUEUE"

    __str__ = str.__str__


FlexMatchModeOrStr: TypeAlias = Annotated[FlexMatchMode | str, open_enum_validator(FlexMatchMode)]
