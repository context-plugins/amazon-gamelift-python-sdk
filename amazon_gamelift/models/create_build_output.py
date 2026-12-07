from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_credentials import AwsCredentials, AwsCredentialsDict
from .build import Build, BuildDict
from .s3_location import S3Location, S3LocationDict


class CreateBuildOutput(SdkBaseModel):
    build: Optional[Build] = Field(default=UNSET, alias="Build")
    upload_credentials: Optional[AwsCredentials] = Field(default=UNSET, alias="UploadCredentials")
    storage_location: Optional[S3Location] = Field(default=UNSET, alias="StorageLocation")


class CreateBuildOutputDict(TypedDict):
    build: NotRequired[BuildDict]
    upload_credentials: NotRequired[AwsCredentialsDict]
    storage_location: NotRequired[S3LocationDict]
