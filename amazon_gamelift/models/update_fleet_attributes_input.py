from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anywhere_configuration import AnywhereConfiguration, AnywhereConfigurationDict
from .enums.new_game_session_protection_policy_update_fleet_attributes_input import (
    NewGameSessionProtectionPolicyUpdateFleetAttributesInputOrStr,
)
from .resource_creation_limit_policy import ResourceCreationLimitPolicy, ResourceCreationLimitPolicyDict


class UpdateFleetAttributesInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to update attribute metadata for. You can use either the fleet ID or ARN
    value."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with a fleet. Fleet names do not need to be unique."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A human-readable description of a fleet."""

    new_game_session_protection_policy: Optional[NewGameSessionProtectionPolicyUpdateFleetAttributesInputOrStr] = Field(
        default=UNSET, alias="NewGameSessionProtectionPolicy"
    )
    """The game session protection policy to apply to all new game sessions created in this fleet. Game sessions that
    already exist are not affected. You can set protection for individual game sessions using UpdateGameSession .
    NoProtection -- The game session can be terminated during a scale-down event. FullProtection -- If the game session
    is in an ACTIVE status, it cannot be terminated during a scale-down event."""

    resource_creation_limit_policy: Optional[ResourceCreationLimitPolicy] = Field(
        default=UNSET, alias="ResourceCreationLimitPolicy"
    )
    metric_groups: Optional[list[str]] = Field(default=UNSET, alias="MetricGroups")
    """The name of a metric group to add this fleet to. Use a metric group in Amazon CloudWatch to aggregate the metrics
    from multiple fleets. Provide an existing metric group name, or create a new metric group by providing a new name. A
    fleet can only be in one metric group at a time."""

    anywhere_configuration: Optional[AnywhereConfiguration] = Field(default=UNSET, alias="AnywhereConfiguration")


class UpdateFleetAttributesInputDict(TypedDict):
    fleet_id: str
    name: NotRequired[str]
    description: NotRequired[str]
    new_game_session_protection_policy: NotRequired[NewGameSessionProtectionPolicyUpdateFleetAttributesInputOrStr]
    resource_creation_limit_policy: NotRequired[ResourceCreationLimitPolicyDict]
    metric_groups: NotRequired[list[str]]
    anywhere_configuration: NotRequired[AnywhereConfigurationDict]
