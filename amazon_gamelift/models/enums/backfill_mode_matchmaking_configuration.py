from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BackfillModeMatchmakingConfiguration(str, Enum):
    """The method used to backfill game sessions created with this matchmaking configuration. MANUAL indicates that the
    game makes backfill requests or does not use the match backfill feature. AUTOMATIC indicates that GameLift creates
    backfill requests whenever a game session has one or more open slots. Learn more about manual and automatic backfill
    in Backfill existing games with FlexMatch. Automatic backfill is not available when FlexMatchMode is set to
    STANDALONE."""

    AUTOMATIC = "AUTOMATIC"
    MANUAL = "MANUAL"

    __str__ = str.__str__


BackfillModeMatchmakingConfigurationOrStr: TypeAlias = Annotated[
    BackfillModeMatchmakingConfiguration | str, open_enum_validator(BackfillModeMatchmakingConfiguration)
]
