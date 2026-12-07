from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateApplicationsOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """A stream group that is associated to the applications. This value is an Amazon Resource Name (ARN) that uniquely
    identifies the stream group resource. Example ARN:
    arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4."""

    application_arns: Optional[list[str]] = Field(default=UNSET, alias="ApplicationArns")
    """A set of applications that are associated to the stream group. This value is a set of Amazon Resource Names
    (ARNs) that uniquely identify application resources. Example ARN:
    arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6."""


class AssociateApplicationsOutputDict(TypedDict):
    arn: NotRequired[str]
    application_arns: NotRequired[list[str]]
