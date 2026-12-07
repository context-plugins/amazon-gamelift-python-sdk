from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BackfillModeUpdateMatchmakingConfigurationInput(str, Enum):
    """The method that is used to backfill game sessions created with this matchmaking configuration. Specify MANUAL
    when your game manages backfill requests manually or does not use the match backfill feature. Specify AUTOMATIC to
    have GameLift create a match backfill request whenever a game session has one or more open slots. Learn more about
    manual and automatic backfill in Backfill Existing Games with FlexMatch. Automatic backfill is not available when
    FlexMatchMode is set to STANDALONE."""

    AUTOMATIC = "AUTOMATIC"
    MANUAL = "MANUAL"

    __str__ = str.__str__


BackfillModeUpdateMatchmakingConfigurationInputOrStr: TypeAlias = Annotated[
    BackfillModeUpdateMatchmakingConfigurationInput | str,
    open_enum_validator(BackfillModeUpdateMatchmakingConfigurationInput),
]
