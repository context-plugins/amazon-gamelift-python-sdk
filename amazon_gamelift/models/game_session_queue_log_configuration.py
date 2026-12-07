from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .log_delivery_destination import LogDeliveryDestination, LogDeliveryDestinationDict


class GameSessionQueueLogConfiguration(SdkBaseModel):
    delivery_destinations: list[LogDeliveryDestination] = Field(alias="DeliveryDestinations")
    """The destinations that receive game session placement insight logs for the queue. You can specify up to 3
    destinations. Each destination must have a unique ARN."""


class GameSessionQueueLogConfigurationDict(TypedDict):
    delivery_destinations: list[LogDeliveryDestinationDict]
