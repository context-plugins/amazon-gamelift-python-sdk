from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_credentials import AwsCredentials, AwsCredentialsDict
from .s3_location import S3Location, S3LocationDict


class RequestUploadCredentialsOutput(SdkBaseModel):
    upload_credentials: Optional[AwsCredentials] = Field(default=UNSET, alias="UploadCredentials")
    storage_location: Optional[S3Location] = Field(default=UNSET, alias="StorageLocation")


class RequestUploadCredentialsOutputDict(TypedDict):
    upload_credentials: NotRequired[AwsCredentialsDict]
    storage_location: NotRequired[S3LocationDict]
