from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResolveAliasOutput(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """The fleet identifier that the alias is pointing to."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) associated with the GameLift fleet resource that this alias points to."""


class ResolveAliasOutputDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
