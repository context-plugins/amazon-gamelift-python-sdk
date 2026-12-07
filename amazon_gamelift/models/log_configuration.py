from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_destination_amazon_game_lift_container_fleet_api import (
    LogDestinationAmazonGameLiftContainerFleetApiOrStr,
)


class LogConfiguration(SdkBaseModel):
    log_destination: Optional[LogDestinationAmazonGameLiftContainerFleetApiOrStr] = Field(
        default=UNSET, alias="LogDestination"
    )
    """The type of log collection to use for a fleet. CLOUDWATCH -- (default value) Send logs to an Amazon CloudWatch
    log group that you define. Each container emits a log stream, which is organized in the log group. S3 -- Store logs
    in an Amazon S3 bucket that you define. This bucket must reside in the fleet's home Amazon Web Services Region. NONE
    -- Don't collect container logs."""

    s3_bucket_name: Optional[str] = Field(default=UNSET, alias="S3BucketName")
    """If log destination is S3, logs are sent to the specified Amazon S3 bucket name."""

    log_group_arn: Optional[str] = Field(default=UNSET, alias="LogGroupArn")
    """If log destination is CLOUDWATCH, logs are sent to the specified log group in Amazon CloudWatch."""


class LogConfigurationDict(TypedDict):
    log_destination: NotRequired[LogDestinationAmazonGameLiftContainerFleetApiOrStr]
    s3_bucket_name: NotRequired[str]
    log_group_arn: NotRequired[str]
