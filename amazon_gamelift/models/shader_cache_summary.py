from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_shader_cache_summary import StatusShaderCacheSummaryOrStr


class ShaderCacheSummary(SdkBaseModel):
    identifier: str = Field(alias="Identifier")
    """A unique identifier for the shader cache, formatted as a 32-character hexadecimal string. Format is
    1271e693c50b940e228582f1ccdd4e27."""

    application_arn: str = Field(alias="ApplicationArn")
    """An Amazon Resource Name (ARN) that uniquely identifies the application resource. Example ARN:
    arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6."""

    status: Optional[StatusShaderCacheSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the shader cache. Possible statuses include the following: INITIALIZED: Amazon GameLift
    Streams received the request and is preparing the shader cache. PROCESSING: Amazon GameLift Streams is replicating
    the shader cache to the streaming locations in the associated stream groups. READY: The shader cache is replicated
    and available for use in stream sessions. DELETING: Amazon GameLift Streams is deleting the shader cache. ERROR: An
    error occurred during shader cache processing. Create a new shader cache to try again."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="LastUpdatedAt")
    """A timestamp that indicates when this resource was last updated. Timestamps are expressed using in ISO8601 format,
    such as: 2022-12-27T22:29:40+00:00 (UTC)."""

    storage_bytes: Optional[int] = Field(default=UNSET, alias="StorageBytes")
    """The total storage used by all compiled shader files in this shader cache, in bytes."""

    associated_stream_groups: Optional[list[str]] = Field(default=UNSET, alias="AssociatedStreamGroups")
    """The stream groups compatible with this shader cache. Compatibility is based on GPU type and GPU driver version.
    For more information on shader cache compatibility, see Shader caches in the Amazon GameLift Streams Developer
    Guide. This value is a set of Amazon Resource Names (ARNs) that uniquely identify stream group resources. Example
    ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4."""


class ShaderCacheSummaryDict(TypedDict):
    identifier: str
    application_arn: str
    status: NotRequired[StatusShaderCacheSummaryOrStr]
    last_updated_at: NotRequired[str]
    storage_bytes: NotRequired[int]
    associated_stream_groups: NotRequired[list[str]]
