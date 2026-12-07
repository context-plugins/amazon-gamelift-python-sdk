from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerProcess(SdkBaseModel):
    launch_path: str = Field(alias="LaunchPath")
    r"""The location of a game build executable or Realtime script. Game builds and Realtime scripts are installed on
    instances at the root: Windows (custom game builds only): C:\game. Example: "C:\game\MyGame\server.exe" Linux:
    /local/game. Examples: "/local/game/MyGame/server.exe" or "/local/game/MyRealtimeScript.js" Amazon GameLift Servers
    doesn't support the use of setup scripts that launch the game executable. For custom game builds, this parameter
    must indicate the executable that calls the server SDK operations initSDK() and ProcessReady()."""

    parameters: Optional[str] = Field(default=UNSET, alias="Parameters")
    """An optional list of parameters to pass to the server executable or Realtime script on launch."""

    concurrent_executions: int = Field(alias="ConcurrentExecutions")
    """The number of server processes using this configuration that run concurrently on each instance or compute."""


class ServerProcessDict(TypedDict):
    launch_path: str
    parameters: NotRequired[str]
    concurrent_executions: int
