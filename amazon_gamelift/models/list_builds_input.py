from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_list_builds_input import StatusListBuildsInputOrStr


class ListBuildsInput(SdkBaseModel):
    status: Optional[StatusListBuildsInputOrStr] = Field(default=UNSET, alias="Status")
    """Build status to filter results by. To retrieve all builds, leave this parameter empty. Possible build statuses
    include the following: INITIALIZED -- A new build has been defined, but no files have been uploaded. You cannot
    create fleets for builds that are in this status. When a build is successfully created, the build status is set to
    this value. READY -- The game build has been successfully uploaded. You can now create new fleets for this build.
    FAILED -- The game build upload failed. You cannot create new fleets for this build."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class ListBuildsInputDict(TypedDict):
    status: NotRequired[StatusListBuildsInputOrStr]
    limit: NotRequired[int]
    next_token: NotRequired[str]
