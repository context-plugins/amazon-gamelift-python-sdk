from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) that uniquely identifies the Amazon GameLift Servers resource that you want to
    retrieve tags for. Amazon GameLift Servers includes resource ARNs in the data object for the resource. You can
    retrieve the ARN by calling a List or Describe operation for the resource type."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_arn: str
