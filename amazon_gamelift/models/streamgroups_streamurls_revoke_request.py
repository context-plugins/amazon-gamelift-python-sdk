from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.revocation_mode import RevocationModeOrStr


class StreamgroupsStreamurlsRevokeRequest(SdkBaseModel):
    revocation_mode: Optional[RevocationModeOrStr] = Field(default=UNSET, alias="RevocationMode")
    """Controls what happens to running stream sessions when you revoke the stream URL. If you do not specify a value,
    the default is REVOKE_URL. Possible values include the following: REVOKE_URL: Stops the stream URL from starting new
    stream sessions. Running sessions continue until they end. REVOKE_AND_TERMINATE_SESSIONS: Stops new stream sessions
    and ends any running stream sessions."""


class StreamgroupsStreamurlsRevokeRequestDict(TypedDict):
    revocation_mode: NotRequired[RevocationModeOrStr]
