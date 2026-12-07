from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListFleetsInput(SdkBaseModel):
    build_id: Optional[str] = Field(default=UNSET, alias="BuildId")
    """A unique identifier for the build to request fleets for. Use this parameter to return only fleets using a
    specified build. Use either the build ID or ARN value."""

    script_id: Optional[str] = Field(default=UNSET, alias="ScriptId")
    """A unique identifier for the Realtime script to request fleets for. Use this parameter to return only fleets using
    a specified script. Use either the script ID or ARN value."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class ListFleetsInputDict(TypedDict):
    build_id: NotRequired[str]
    script_id: NotRequired[str]
    limit: NotRequired[int]
    next_token: NotRequired[str]
