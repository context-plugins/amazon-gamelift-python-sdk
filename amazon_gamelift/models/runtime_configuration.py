from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .server_process import ServerProcess, ServerProcessDict


class RuntimeConfiguration(SdkBaseModel):
    server_processes: Optional[list[ServerProcess]] = Field(default=UNSET, alias="ServerProcesses")
    """A collection of server process configurations that identify what server processes to run on fleet computes."""

    max_concurrent_game_session_activations: Optional[int] = Field(
        default=UNSET, alias="MaxConcurrentGameSessionActivations"
    )
    """The number of game sessions in status ACTIVATING to allow on an instance or compute. This setting limits the
    instance resources that can be used for new game activations at any one time."""

    game_session_activation_timeout_seconds: Optional[int] = Field(
        default=UNSET, alias="GameSessionActivationTimeoutSeconds"
    )
    """The maximum amount of time (in seconds) allowed to launch a new game session and have it report ready to host
    players. During this time, the game session is in status ACTIVATING. If the game session does not become active
    before the timeout, it is ended and the game session status is changed to TERMINATED."""


class RuntimeConfigurationDict(TypedDict):
    server_processes: NotRequired[list[ServerProcessDict]]
    max_concurrent_game_session_activations: NotRequired[int]
    game_session_activation_timeout_seconds: NotRequired[int]
