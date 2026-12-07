from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class UpdateScriptInput(SdkBaseModel):
    script_id: str = Field(alias="ScriptId")
    """A unique identifier for the Realtime script to update. You can use either the script ID or ARN value."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with a script. Script names do not need to be unique."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """Version information that is associated with a build or script. Version strings do not need to be unique."""

    storage_location: Optional[S3Location] = Field(default=UNSET, alias="StorageLocation")
    zip_file: Optional[str] = Field(default=UNSET, alias="ZipFile")
    """A data object containing your Realtime scripts and dependencies as a zip file. The zip file can have one or
    multiple files. Maximum size of a zip file is 5 MB. When using the Amazon Web Services CLI tool to create a script,
    this parameter is set to the zip file name. It must be prepended with the string "fileb://" to indicate that the
    file data is a binary object. For example: --zip-file fileb://myRealtimeScript.zip."""


class UpdateScriptInputDict(TypedDict):
    script_id: str
    name: NotRequired[str]
    version: NotRequired[str]
    storage_location: NotRequired[S3LocationDict]
    zip_file: NotRequired[str]
