from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AnywhereConfiguration(SdkBaseModel):
    cost: str = Field(alias="Cost")
    """The cost to run your fleet per hour. Amazon GameLift Servers uses the provided cost of your fleet to balance
    usage in queues. For more information about queues, see Setting up queues in the Amazon GameLift Servers Developer
    Guide."""


class AnywhereConfigurationDict(TypedDict):
    cost: str
