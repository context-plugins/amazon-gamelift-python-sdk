from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_location import S3Location, S3LocationDict
from .tag_model import TagModel, TagModelDict


class CreateScriptInput(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with a script. Script names do not need to be unique. You can use
    UpdateScript to change this value later."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """Version information that is associated with a build or script. Version strings do not need to be unique. You can
    use UpdateScript to change this value later."""

    storage_location: Optional[S3Location] = Field(default=UNSET, alias="StorageLocation")
    zip_file: Optional[str] = Field(default=UNSET, alias="ZipFile")
    """A data object containing your Realtime scripts and dependencies as a zip file. The zip file can have one or
    multiple files. Maximum size of a zip file is 5 MB. When using the Amazon Web Services CLI tool to create a script,
    this parameter is set to the zip file name. It must be prepended with the string "fileb://" to indicate that the
    file data is a binary object. For example: --zip-file fileb://myRealtimeScript.zip."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of labels to assign to the new script resource. Tags are developer-defined key-value pairs. Tagging Amazon
    Web Services resources is useful for resource management, access management and cost allocation. For more
    information, see Tagging Amazon Web Services Resources in the Amazon Web Services General Reference. Once the
    resource is created, you can use TagResource, UntagResource, and ListTagsForResource to add, remove, and view tags.
    The maximum tag limit may be lower than stated. See the Amazon Web Services General Reference for actual tagging
    limits."""

    node_js_version: Optional[str] = Field(default=UNSET, alias="NodeJsVersion")
    """The Node.js version used for execution of your Realtime script. The valid values are 10.x | 24.x. By default,
    NodeJsVersion is 10.x. This value cannot be updated later. Node.js 10 will reach end of support on September 30,
    2026. See more details in the Node.js 10 FAQs. For migration guidance, see Migrating from Node.js 10 to 24."""


class CreateScriptInputDict(TypedDict):
    name: NotRequired[str]
    version: NotRequired[str]
    storage_location: NotRequired[S3LocationDict]
    zip_file: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    node_js_version: NotRequired[str]
