from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FilterConfiguration(SdkBaseModel):
    allowed_locations: Optional[list[str]] = Field(default=UNSET, alias="AllowedLocations")
    """A list of locations to allow game session placement in, in the form of Amazon Web Services Region codes such as
    us-west-2."""


class FilterConfigurationDict(TypedDict):
    allowed_locations: NotRequired[list[str]]
