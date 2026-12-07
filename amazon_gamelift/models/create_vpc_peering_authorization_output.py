from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_peering_authorization import VpcPeeringAuthorization, VpcPeeringAuthorizationDict


class CreateVpcPeeringAuthorizationOutput(SdkBaseModel):
    vpc_peering_authorization: Optional[VpcPeeringAuthorization] = Field(default=UNSET, alias="VpcPeeringAuthorization")


class CreateVpcPeeringAuthorizationOutputDict(TypedDict):
    vpc_peering_authorization: NotRequired[VpcPeeringAuthorizationDict]
