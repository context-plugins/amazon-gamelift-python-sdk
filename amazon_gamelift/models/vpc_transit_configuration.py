from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VpcTransitConfiguration(SdkBaseModel):
    vpc_id: str = Field(alias="VpcId")
    """The ID of the Amazon VPC that you want to connect to the stream group. The VPC must be in the same Amazon Web
    Services account as the stream group. This value cannot be changed after the stream group is created."""

    ipv4_cidr_blocks: list[str] = Field(alias="Ipv4CidrBlocks")
    """A list of IPv4 CIDR blocks in your VPC that you want the stream group to be able to access. You can specify up to
    5 CIDR blocks. The CIDR blocks must be valid subsets of the VPC's CIDR blocks and cannot overlap with the service
    VPC CIDR block."""


class VpcTransitConfigurationDict(TypedDict):
    vpc_id: str
    ipv4_cidr_blocks: list[str]
