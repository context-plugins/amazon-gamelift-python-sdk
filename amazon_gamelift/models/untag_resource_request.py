from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) that uniquely identifies the Amazon GameLift Servers resource that you want to
    remove tags from. Amazon GameLift Servers includes resource ARNs in the data object for the resource. You can
    retrieve the ARN by calling a List or Describe operation for the resource type."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of one or more tag keys to remove from the specified Amazon GameLift Servers resource."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
