from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceCredentials(SdkBaseModel):
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """A user name for logging in."""

    secret: Optional[str] = Field(default=UNSET, alias="Secret")
    """Secret string. For Windows instances, the secret is a password for use with Windows Remote Desktop. For Linux
    instances, it's a private key for use with SSH."""


class InstanceCredentialsDict(TypedDict):
    user_name: NotRequired[str]
    secret: NotRequired[str]
