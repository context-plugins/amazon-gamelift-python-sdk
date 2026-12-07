from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_export_files_metadata import StatusExportFilesMetadataOrStr


class ExportFilesMetadataAmazonGameLiftStreamurlsApi(SdkBaseModel):
    status: Optional[StatusExportFilesMetadataOrStr] = Field(default=UNSET, alias="Status")
    """The result of the ExportStreamSessionFiles operation."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """A short description of the reason the export is in FAILED status."""

    output_uri: Optional[str] = Field(default=UNSET, alias="OutputUri")
    """The S3 bucket URI where Amazon GameLift Streams uploaded the set of compressed exported files for a stream
    session. Amazon GameLift Streams generates a ZIP file name based on the stream session metadata. Alternatively, you
    can provide a custom file name with a .zip file extension. Example 1: If you provide an S3 URI called
    s3://amzn-s3-demo-destination-bucket/MyGame_Session1.zip, then Amazon GameLift Streams will save the files at that
    location. Example 2: If you provide an S3 URI called
    s3://amzn-s3-demo-destination-bucket/MyGameSessions_ExportedFiles/, then Amazon GameLift Streams will save"""


class ExportFilesMetadataAmazonGameLiftStreamurlsApiDict(TypedDict):
    status: NotRequired[StatusExportFilesMetadataOrStr]
    status_reason: NotRequired[str]
    output_uri: NotRequired[str]
