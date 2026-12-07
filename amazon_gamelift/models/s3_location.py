from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Location(SdkBaseModel):
    bucket: Optional[str] = Field(default=UNSET, alias="Bucket")
    """An Amazon S3 bucket identifier. The name of the S3 bucket. Amazon GameLift Servers doesn't support uploading from
    Amazon S3 buckets with names that contain a dot (.)."""

    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The name of the zip file that contains the build files or script files."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) for an IAM role that allows Amazon GameLift Servers to access the S3 bucket."""

    object_version: Optional[str] = Field(default=UNSET, alias="ObjectVersion")
    """The version of the file, if object versioning is turned on for the bucket. Amazon GameLift Servers uses this
    information when retrieving files from an S3 bucket that you own. Use this parameter to specify a specific version
    of the file. If not set, the latest version of the file is retrieved."""


class S3LocationDict(TypedDict):
    bucket: NotRequired[str]
    key: NotRequired[str]
    role_arn: NotRequired[str]
    object_version: NotRequired[str]
