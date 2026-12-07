from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContainerHealthCheck(SdkBaseModel):
    command: list[str] = Field(alias="Command")
    """A string array that specifies the command that the container runs to determine if it's healthy."""

    interval: Optional[int] = Field(default=UNSET, alias="Interval")
    """The time period (in seconds) between each health check."""

    retries: Optional[int] = Field(default=UNSET, alias="Retries")
    """The number of times to retry a failed health check before flagging the container unhealthy. The first run of the
    command does not count as a retry."""

    start_period: Optional[int] = Field(default=UNSET, alias="StartPeriod")
    """The optional grace period (in seconds) to give a container time to bootstrap before the first failed health check
    counts toward the number of retries."""

    timeout: Optional[int] = Field(default=UNSET, alias="Timeout")
    """The time period (in seconds) to wait for a health check to succeed before counting a failed health check."""


class ContainerHealthCheckDict(TypedDict):
    command: list[str]
    interval: NotRequired[int]
    retries: NotRequired[int]
    start_period: NotRequired[int]
    timeout: NotRequired[int]
