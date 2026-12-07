from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StreamgroupsAssociationsRequest(SdkBaseModel):
    application_identifiers: list[str] = Field(alias="ApplicationIdentifiers")
    """A set of applications to associate with the stream group. This value is a set of either Amazon Resource Names
    (ARN) or IDs that uniquely identify application resources. Example ARN:
    arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6."""


class StreamgroupsAssociationsRequestDict(TypedDict):
    application_identifiers: list[str]
