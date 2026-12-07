from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class Script(SdkBaseModel):
    script_id: Optional[str] = Field(default=UNSET, alias="ScriptId")
    """A unique identifier for the Realtime script"""

    script_arn: Optional[str] = Field(default=UNSET, alias="ScriptArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers script resource and uniquely
    identifies it. ARNs are unique across all Regions. In a GameLift script ARN, the resource ID matches the ScriptId
    value."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with a script. Script names do not need to be unique."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """Version information that is associated with a build or script. Version strings do not need to be unique."""

    size_on_disk: Optional[int] = Field(default=UNSET, alias="SizeOnDisk")
    """The file size of the uploaded Realtime script, expressed in bytes. When files are uploaded from an S3 location,
    this value remains at "0"."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    storage_location: Optional[S3Location] = Field(default=UNSET, alias="StorageLocation")
    node_js_version: Optional[str] = Field(default=UNSET, alias="NodeJsVersion")
    """The Node.js version used for execution of your Realtime script. The valid values are 10.x | 24.x. By default,
    NodeJsVersion is 10.x. This value cannot be updated later. Node.js 10 will reach end of support on September 30,
    2026. See more details in the Node.js 10 FAQs. For migration guidance, see Migrating from Node.js 10 to 24."""


class ScriptDict(TypedDict):
    script_id: NotRequired[str]
    script_arn: NotRequired[str]
    name: NotRequired[str]
    version: NotRequired[str]
    size_on_disk: NotRequired[int]
    creation_time: NotRequired[RFC3339DateTime]
    storage_location: NotRequired[S3LocationDict]
    node_js_version: NotRequired[str]
