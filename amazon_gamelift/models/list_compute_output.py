from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute import Compute, ComputeDict


class ListComputeOutput(SdkBaseModel):
    compute_list: Optional[list[Compute]] = Field(default=UNSET, alias="ComputeList")
    """A list of compute resources in the specified fleet."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class ListComputeOutputDict(TypedDict):
    compute_list: NotRequired[list[ComputeDict]]
    next_token: NotRequired[str]
