from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TerminationMode(str, Enum):
    """The method to use to terminate the game session. Available methods include: TRIGGER_ON_PROCESS_TERMINATE –
    Prompts the Amazon GameLift Servers service to send an OnProcessTerminate() callback to the server process and
    initiate the normal game session shutdown sequence. The OnProcessTerminate method, which is implemented in the game
    server code, must include a call to the server SDK action ProcessEnding(), which is how the server process signals
    to Amazon GameLift Servers that a game session is ending. If the server process doesn't call ProcessEnding(), the
    game session termination won't conclu"""

    TRIGGER_ON_PROCESS_TERMINATE = "TRIGGER_ON_PROCESS_TERMINATE"
    FORCE_TERMINATE = "FORCE_TERMINATE"

    __str__ = str.__str__


TerminationModeOrStr: TypeAlias = Annotated[TerminationMode | str, open_enum_validator(TerminationMode)]
