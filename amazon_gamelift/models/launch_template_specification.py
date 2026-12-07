from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplateSpecification(SdkBaseModel):
    launch_template_id: Optional[str] = Field(default=UNSET, alias="LaunchTemplateId")
    """A unique identifier for an existing Amazon EC2 launch template."""

    launch_template_name: Optional[str] = Field(default=UNSET, alias="LaunchTemplateName")
    """A readable identifier for an existing Amazon EC2 launch template."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version of the Amazon EC2 launch template to use. If no version is specified, the default version will be
    used. With Amazon EC2, you can specify a default version for a launch template. If none is set, the default is the
    first version created."""


class LaunchTemplateSpecificationDict(TypedDict):
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    version: NotRequired[str]
