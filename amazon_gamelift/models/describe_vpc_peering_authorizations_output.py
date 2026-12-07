from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_peering_authorization import VpcPeeringAuthorization, VpcPeeringAuthorizationDict


class DescribeVpcPeeringAuthorizationsOutput(SdkBaseModel):
    vpc_peering_authorizations: Optional[list[VpcPeeringAuthorization]] = Field(
        default=UNSET, alias="VpcPeeringAuthorizations"
    )
    """A collection of objects that describe all valid VPC peering operations for the current Amazon Web Services
    account."""


class DescribeVpcPeeringAuthorizationsOutputDict(TypedDict):
    vpc_peering_authorizations: NotRequired[list[VpcPeeringAuthorizationDict]]
