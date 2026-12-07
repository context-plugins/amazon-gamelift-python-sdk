from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .container_port_range import ContainerPortRange, ContainerPortRangeDict


class ContainerPortConfiguration(SdkBaseModel):
    container_port_ranges: list[ContainerPortRange] = Field(alias="ContainerPortRanges")
    """A set of one or more container port number ranges. The ranges can't overlap if the ranges' network protocols are
    the same. Overlapping ranges with different protocols is allowed but not recommended."""


class ContainerPortConfigurationDict(TypedDict):
    container_port_ranges: list[ContainerPortRangeDict]
