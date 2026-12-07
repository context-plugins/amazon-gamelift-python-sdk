from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StreamgroupsStreamsessionsExportfilesRequest(SdkBaseModel):
    output_uri: str = Field(alias="OutputUri")
    """The S3 bucket URI where Amazon GameLift Streams uploads the set of compressed exported files for this stream
    session. Amazon GameLift Streams generates a ZIP file name based on the stream session metadata. Alternatively, you
    can provide a custom file name with a .zip file extension. Example 1: If you provide an S3 URI called
    s3://amzn-s3-demo-destination-bucket/MyGame_Session1.zip, then Amazon GameLift Streams will save the files at that
    location. Example 2: If you provide an S3 URI called
    s3://amzn-s3-demo-destination-bucket/MyGameSessions_ExportedFiles/, then Amazon GameLift Streams will sav"""


class StreamgroupsStreamsessionsExportfilesRequestDict(TypedDict):
    output_uri: str
