from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .gameliftstreams_location_state import GameliftstreamsLocationState, GameliftstreamsLocationStateDict


class AddStreamGroupLocationsOutput(SdkBaseModel):
    identifier: str = Field(alias="Identifier")
    """This value is an Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
    ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4."""

    locations: list[GameliftstreamsLocationState] = Field(alias="Locations")
    """This value is set of locations, including their name, current status, and capacities. A location can be in one of
    the following states: ACTIVATING: Amazon GameLift Streams is preparing the location. You cannot stream from, scale
    the capacity of, or remove this location yet. ACTIVE: The location is provisioned with initial capacity. You can now
    stream from, scale the capacity of, or remove this location. ERROR: Amazon GameLift Streams failed to set up this
    location. The StatusReason field describes the error. You can remove this location and try to add it again.
    REMOVING: Amazon GameLift Stream"""


class AddStreamGroupLocationsOutputDict(TypedDict):
    identifier: str
    locations: list[GameliftstreamsLocationStateDict]
