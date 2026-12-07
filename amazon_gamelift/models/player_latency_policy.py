from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PlayerLatencyPolicy(SdkBaseModel):
    maximum_individual_player_latency_milliseconds: Optional[int] = Field(
        default=UNSET, alias="MaximumIndividualPlayerLatencyMilliseconds"
    )
    """The maximum latency value that is allowed for any player, in milliseconds. All policies must have a value set for
    this property."""

    policy_duration_seconds: Optional[int] = Field(default=UNSET, alias="PolicyDurationSeconds")
    """The length of time, in seconds, that the policy is enforced while placing a new game session. A null value for
    this property means that the policy is enforced until the queue times out."""


class PlayerLatencyPolicyDict(TypedDict):
    maximum_individual_player_latency_milliseconds: NotRequired[int]
    policy_duration_seconds: NotRequired[int]
