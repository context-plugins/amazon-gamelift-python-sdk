from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.condition import ConditionOrStr


class ContainerDependency(SdkBaseModel):
    container_name: str = Field(alias="ContainerName")
    """A descriptive label for the container definition that this container depends on."""

    condition: ConditionOrStr = Field(alias="Condition")
    """The condition that the dependency container must reach before the dependent container can start. Valid conditions
    include: START - The dependency container must have started. COMPLETE - The dependency container has run to
    completion (exits). Use this condition with nonessential containers, such as those that run a script and then exit.
    The dependency container can't be an essential container. SUCCESS - The dependency container has run to completion
    and exited with a zero status. The dependency container can't be an essential container. HEALTHY - The dependency
    container has passed its Docker h"""


class ContainerDependencyDict(TypedDict):
    container_name: str
    condition: ConditionOrStr
