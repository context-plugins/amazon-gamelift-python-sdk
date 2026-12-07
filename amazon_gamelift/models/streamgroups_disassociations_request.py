from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StreamgroupsDisassociationsRequest(SdkBaseModel):
    application_identifiers: list[str] = Field(alias="ApplicationIdentifiers")
    """A set of applications that you want to disassociate from the stream group. This value is a set of either Amazon
    Resource Names (ARN) or IDs that uniquely identify application resources. Example ARN:
    arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6."""


class StreamgroupsDisassociationsRequestDict(TypedDict):
    application_identifiers: list[str]
