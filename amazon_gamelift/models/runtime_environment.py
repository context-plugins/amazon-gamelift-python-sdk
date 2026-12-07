from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_amazon_game_lift_applications_api import TypeAmazonGameLiftApplicationsApiOrStr


class RuntimeEnvironment(SdkBaseModel):
    type_: TypeAmazonGameLiftApplicationsApiOrStr = Field(alias="Type")
    """The operating system and other drivers. For Proton, this also includes the Proton compatibility layer."""

    version: str = Field(alias="Version")
    """Versioned container environment for the application operating system."""


class RuntimeEnvironmentDict(TypedDict):
    type_: TypeAmazonGameLiftApplicationsApiOrStr
    version: str
