from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) that uniquely identifies the Amazon GameLift Servers resource that you want to
    assign tags to. Amazon GameLift Servers includes resource ARNs in the data object for the resource. You can retrieve
    the ARN by calling a List or Describe operation for the resource type."""

    tags: list[TagModel] = Field(alias="Tags")
    """A list of one or more tags to assign to the specified Amazon GameLift Servers resource. Tags are
    developer-defined and structured as key-value pairs. The maximum tag limit may be lower than stated. See Tagging
    Amazon Web Services Resources for tagging limits."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
