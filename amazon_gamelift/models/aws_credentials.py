from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsCredentials(SdkBaseModel):
    access_key_id: Optional[str] = Field(default=UNSET, alias="AccessKeyId")
    """The access key ID that identifies the temporary security credentials."""

    secret_access_key: Optional[str] = Field(default=UNSET, alias="SecretAccessKey")
    """The secret access key that can be used to sign requests."""

    session_token: Optional[str] = Field(default=UNSET, alias="SessionToken")
    """The token that users must pass to the service API to use the temporary credentials."""


class AwsCredentialsDict(TypedDict):
    access_key_id: NotRequired[str]
    secret_access_key: NotRequired[str]
    session_token: NotRequired[str]
