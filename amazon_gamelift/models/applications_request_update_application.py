from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApplicationsRequestUpdateApplication(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A human-readable label for the application."""

    application_log_paths: Optional[list[str]] = Field(default=UNSET, alias="ApplicationLogPaths")
    """Locations of log files that your content generates during a stream session. Enter path values that are relative
    to the ApplicationSourceUri location, or relative to the user's home directory when using a supported path variable.
    You can specify up to 10 log paths. Each individual log file cannot exceed 50 MB in size. Each path can be a
    directory or an exact file path. When you specify a directory, Amazon GameLift Streams collects only files with the
    following extensions: .txt, .log, and .utrace. To collect files with other extensions, specify the exact file path.
    The copy operation is not perf"""

    application_log_output_uri: Optional[str] = Field(default=UNSET, alias="ApplicationLogOutputUri")
    """An Amazon S3 URI to a bucket where you would like Amazon GameLift Streams to save application logs. Required if
    you specify one or more ApplicationLogPaths. The log bucket must have permissions that give Amazon GameLift Streams
    access to write the log files. For more information, see Application log bucket permission policy in the Amazon
    GameLift Streams Developer Guide."""


class ApplicationsRequestUpdateApplicationDict(TypedDict):
    description: NotRequired[str]
    application_log_paths: NotRequired[list[str]]
    application_log_output_uri: NotRequired[str]
