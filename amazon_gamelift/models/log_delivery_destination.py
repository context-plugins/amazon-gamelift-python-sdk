from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_destination import LogDestinationOrStr


class LogDeliveryDestination(SdkBaseModel):
    log_destination: LogDestinationOrStr = Field(alias="LogDestination")
    """The type of Amazon Web Services resource that receives the game session placement insight logs. This value is
    required. Valid values are: CLOUDWATCH -- an Amazon CloudWatch Logs log group. S3 -- an Amazon S3 bucket. FIREHOSE
    -- an Amazon Data Firehose delivery stream."""

    destination_arn: Optional[str] = Field(default=UNSET, alias="DestinationArn")
    """The Amazon Resource Name (ARN) of the resource that receives the game session placement insight logs. This
    resource must match the type that you specify in LogDestination. This value is required for FIREHOSE destinations.
    For CLOUDWATCH and S3, you can omit this value; Amazon GameLift Servers then creates a destination resource of the
    specified type on your behalf."""


class LogDeliveryDestinationDict(TypedDict):
    log_destination: LogDestinationOrStr
    destination_arn: NotRequired[str]
