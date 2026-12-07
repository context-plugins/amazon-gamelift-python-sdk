from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogDestination(str, Enum):
    """The type of Amazon Web Services resource that receives the game session placement insight logs. This value is
    required. Valid values are: CLOUDWATCH -- an Amazon CloudWatch Logs log group. S3 -- an Amazon S3 bucket. FIREHOSE
    -- an Amazon Data Firehose delivery stream."""

    CLOUDWATCH = "CLOUDWATCH"
    S3 = "S3"
    FIREHOSE = "FIREHOSE"

    __str__ = str.__str__


LogDestinationOrStr: TypeAlias = Annotated[LogDestination | str, open_enum_validator(LogDestination)]
