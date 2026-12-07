from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetGameSessionLogUrlOutput(SdkBaseModel):
    pre_signed_url: Optional[str] = Field(default=UNSET, alias="PreSignedUrl")
    """Location of the requested game session logs, available for download. This URL is valid for 15 minutes, after
    which S3 will reject any download request using this URL. You can request a new URL any time within the 14-day
    period that the logs are retained."""


class GetGameSessionLogUrlOutputDict(TypedDict):
    pre_signed_url: NotRequired[str]
