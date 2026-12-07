from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcTransitConfigurationResponse(SdkBaseModel):
    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the Amazon VPC that is connected to the stream group."""

    ipv4_cidr_blocks: Optional[list[str]] = Field(default=UNSET, alias="Ipv4CidrBlocks")
    """The IPv4 CIDR blocks in your VPC that the stream group can access."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the Transit Gateway that Amazon GameLift Streams created for this VPC connection. Use this ID when
    creating your VPC attachment."""

    transit_gateway_resource_share_arn: Optional[str] = Field(default=UNSET, alias="TransitGatewayResourceShareArn")
    """The ARN of the AWS Resource Access Manager resource share for the Transit Gateway. You must accept this resource
    share before you can create a VPC attachment."""


class VpcTransitConfigurationResponseDict(TypedDict):
    vpc_id: NotRequired[str]
    ipv4_cidr_blocks: NotRequired[list[str]]
    transit_gateway_id: NotRequired[str]
    transit_gateway_resource_share_arn: NotRequired[str]
