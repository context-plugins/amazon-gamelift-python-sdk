from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DefaultApplication(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """An ID that uniquely identifies the application resource. Example ID: a-9ZY8X7Wv6."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """An Amazon Resource Name (ARN) that uniquely identifies the application resource. Example ARN:
    arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6."""


class DefaultApplicationDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
