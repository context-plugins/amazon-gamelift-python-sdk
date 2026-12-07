from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .runtime_environment import RuntimeEnvironment, RuntimeEnvironmentDict


class ApplicationsRequest(SdkBaseModel):
    description: str = Field(alias="Description")
    """A human-readable label for the application. You can update this value later."""

    runtime_environment: RuntimeEnvironment = Field(alias="RuntimeEnvironment")
    executable_path: str = Field(alias="ExecutablePath")
    """The relative path and file name of the executable file that Amazon GameLift Streams will stream. Specify a path
    relative to the location set in ApplicationSourceUri. The file must be contained within the application's root
    folder. For Windows applications, the file must be a valid Windows executable or batch file with a filename ending
    in .exe, .cmd, or .bat. For Linux applications, the file must be a valid Linux binary executable or a script that
    contains an initial interpreter line starting with a shebang ('#!')."""

    application_source_uri: str = Field(alias="ApplicationSourceUri")
    """The location of the content that you want to stream. Enter an Amazon S3 URI to a bucket that contains your game
    or other application. The location can have a multi-level prefix structure, but it must include all the files needed
    to run the content. Amazon GameLift Streams copies everything under the specified location. This value is immutable.
    To designate a different content location, create a new application. The Amazon S3 bucket and the Amazon GameLift
    Streams application must be in the same Amazon Web Services Region."""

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

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A list of labels to assign to the new application resource. Tags are developer-defined key-value pairs. Tagging
    Amazon Web Services resources is useful for resource management, access management and cost allocation. See Tagging
    Amazon Web Services Resources in the Amazon Web Services General Reference. You can use TagResource to add tags,
    UntagResource to remove tags, and ListTagsForResource to view tags on existing resources."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique identifier that represents a client request. The request is idempotent, which ensures that an API
    request completes only once. When users send a request, Amazon GameLift Streams automatically populates this
    field."""


class ApplicationsRequestDict(TypedDict):
    description: str
    runtime_environment: RuntimeEnvironmentDict
    executable_path: str
    application_source_uri: str
    application_log_paths: NotRequired[list[str]]
    application_log_output_uri: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
