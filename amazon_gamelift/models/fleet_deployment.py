from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .deployment_configuration import DeploymentConfiguration, DeploymentConfigurationDict
from .enums.deployment_status import DeploymentStatusOrStr


class FleetDeployment(SdkBaseModel):
    deployment_id: Optional[str] = Field(default=UNSET, alias="DeploymentId")
    """A unique identifier for the deployment."""

    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the container fleet."""

    game_server_binary_arn: Optional[str] = Field(default=UNSET, alias="GameServerBinaryArn")
    """The unique identifier for the version of the game server container group definition that is being deployed."""

    rollback_game_server_binary_arn: Optional[str] = Field(default=UNSET, alias="RollbackGameServerBinaryArn")
    """The unique identifier for the version of the game server container group definition to roll back to if deployment
    fails. Amazon GameLift Servers sets this property to the container group definition version that the fleet used when
    it was last active."""

    per_instance_binary_arn: Optional[str] = Field(default=UNSET, alias="PerInstanceBinaryArn")
    """The unique identifier for the version of the per-instance container group definition that is being deployed."""

    rollback_per_instance_binary_arn: Optional[str] = Field(default=UNSET, alias="RollbackPerInstanceBinaryArn")
    """The unique identifier for the version of the per-instance container group definition to roll back to if
    deployment fails. Amazon GameLift Servers sets this property to the container group definition version that the
    fleet used when it was last active."""

    deployment_status: Optional[DeploymentStatusOrStr] = Field(default=UNSET, alias="DeploymentStatus")
    """The status of the fleet deployment. For per-location status, see LocationalDeployment. PENDING -- Amazon GameLift
    Servers has accepted the deployment and hasn't started it yet. IN_PROGRESS -- The deployment is in progress. This
    status covers validation as well as the replacement of the fleet's containers. IMPAIRED -- The deployment failed
    validation, and the fleet kept the containers that failed validation so that you can inspect them. A deployment
    reaches this status when its impairment strategy is MAINTAIN. COMPLETE -- The deployment has completed successfully
    in every fleet location. ROLLBA"""

    deployment_configuration: Optional[DeploymentConfiguration] = Field(default=UNSET, alias="DeploymentConfiguration")
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""


class FleetDeploymentDict(TypedDict):
    deployment_id: NotRequired[str]
    fleet_id: NotRequired[str]
    game_server_binary_arn: NotRequired[str]
    rollback_game_server_binary_arn: NotRequired[str]
    per_instance_binary_arn: NotRequired[str]
    rollback_per_instance_binary_arn: NotRequired[str]
    deployment_status: NotRequired[DeploymentStatusOrStr]
    deployment_configuration: NotRequired[DeploymentConfigurationDict]
    creation_time: NotRequired[RFC3339DateTime]
