from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .anywhere_configuration import AnywhereConfiguration, AnywhereConfigurationDict
from .certificate_configuration import CertificateConfiguration, CertificateConfigurationDict
from .enums.compute_type_fleet_attributes import ComputeTypeFleetAttributesOrStr
from .enums.fleet_type_fleet_attributes import FleetTypeFleetAttributesOrStr
from .enums.instance_role_credentials_provider_fleet_attributes import (
    InstanceRoleCredentialsProviderFleetAttributesOrStr,
)
from .enums.instance_type import InstanceTypeOrStr
from .enums.new_game_session_protection_policy_fleet_attributes import (
    NewGameSessionProtectionPolicyFleetAttributesOrStr,
)
from .enums.operating_system_fleet_attributes import OperatingSystemFleetAttributesOrStr
from .enums.player_gateway_mode_fleet_attributes import PlayerGatewayModeFleetAttributesOrStr
from .enums.status_fleet_attributes import StatusFleetAttributesOrStr
from .enums.stopped_action import StoppedActionOrStr
from .player_gateway_configuration import PlayerGatewayConfiguration, PlayerGatewayConfigurationDict
from .resource_creation_limit_policy import ResourceCreationLimitPolicy, ResourceCreationLimitPolicyDict


class FleetAttributes(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers fleet resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912. In a GameLift fleet ARN, the resource ID
    matches the FleetId value."""

    fleet_type: Optional[FleetTypeFleetAttributesOrStr] = Field(default=UNSET, alias="FleetType")
    """Indicates whether the fleet uses On-Demand or Spot instances. For more information, see On-Demand versus Spot
    Instances. This fleet property can't be changed after the fleet is created."""

    instance_type: Optional[InstanceTypeOrStr] = Field(default=UNSET, alias="InstanceType")
    """The Amazon EC2 instance type that the fleet uses. Instance type determines the computing resources of each
    instance in the fleet, including CPU, memory, storage, and networking capacity. See Amazon Elastic Compute Cloud
    Instance Types for detailed descriptions. This attribute is used with fleets where ComputeType is EC2."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A human-readable description of the fleet."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with a fleet. Fleet names do not need to be unique."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    termination_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TerminationTime")
    """A time stamp indicating when this data object was terminated. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    status: Optional[StatusFleetAttributesOrStr] = Field(default=UNSET, alias="Status")
    """Current status of the fleet. Possible fleet statuses include the following: NEW -- A new fleet resource has been
    defined and Amazon GameLift Servers has started creating the fleet. Desired instances is set to 1.
    DOWNLOADING/VALIDATING/BUILDING -- Amazon GameLift Servers is downloading the game server build, running install
    scripts, and then validating the build files. When complete, Amazon GameLift Servers launches a fleet instance.
    ACTIVATING -- Amazon GameLift Servers is launching a game server process and testing its connectivity with the
    Amazon GameLift Servers service. ACTIVE -- The fleet"""

    build_id: Optional[str] = Field(default=UNSET, alias="BuildId")
    """A unique identifier for the build resource that is deployed on instances in this fleet. This attribute is used
    with fleets where ComputeType is "EC2"."""

    build_arn: Optional[str] = Field(default=UNSET, alias="BuildArn")
    """The Amazon Resource Name (ARN) associated with the Amazon GameLift Servers build resource that is deployed on
    instances in this fleet. In a GameLift build ARN, the resource ID matches the BuildId value. This attribute is used
    with fleets where ComputeType is "EC2"."""

    script_id: Optional[str] = Field(default=UNSET, alias="ScriptId")
    """A unique identifier for the Realtime script resource that is deployed on instances in this fleet. This attribute
    is used with fleets where ComputeType is "EC2"."""

    script_arn: Optional[str] = Field(default=UNSET, alias="ScriptArn")
    """The Amazon Resource Name (ARN) associated with the GameLift script resource that is deployed on instances in this
    fleet. In a GameLift script ARN, the resource ID matches the ScriptId value."""

    server_launch_path: Optional[str] = Field(default=UNSET, alias="ServerLaunchPath")
    """This parameter is no longer used. Server launch paths are now defined using the fleet's RuntimeConfiguration.
    Requests that use this parameter continue to be valid."""

    server_launch_parameters: Optional[str] = Field(default=UNSET, alias="ServerLaunchParameters")
    """This parameter is no longer used. Server launch parameters are now defined using the fleet's runtime
    configuration. Requests that use this parameter continue to be valid."""

    log_paths: Optional[list[str]] = Field(default=UNSET, alias="LogPaths")
    """This parameter is no longer used. Game session log paths are now defined using the Amazon GameLift Servers server
    API ProcessReady() logParameters. See more information in the Server API Reference."""

    new_game_session_protection_policy: Optional[NewGameSessionProtectionPolicyFleetAttributesOrStr] = Field(
        default=UNSET, alias="NewGameSessionProtectionPolicy"
    )
    """The type of game session protection to set on all new instances that are started in the fleet. This attribute is
    used with fleets where ComputeType is EC2. NoProtection -- The game session can be terminated during a scale-down
    event. FullProtection -- If the game session is in an ACTIVE status, it cannot be terminated during a scale-down
    event."""

    operating_system: Optional[OperatingSystemFleetAttributesOrStr] = Field(default=UNSET, alias="OperatingSystem")
    """The operating system of the fleet's computing resources. A fleet's operating system is determined by the OS of
    the build or script that is deployed on this fleet. This attribute is used with fleets where ComputeType is EC2.
    Amazon Linux 2 (AL2) will reach end of support on 6/30/2026. See more details in the Amazon Linux 2 FAQs. For game
    servers that are hosted on AL2 and use server SDK version 4.x for Amazon GameLift Servers, first update the game
    server build to server SDK 5.x, and then deploy to AL2023 instances. See Migrate to server SDK version 5."""

    resource_creation_limit_policy: Optional[ResourceCreationLimitPolicy] = Field(
        default=UNSET, alias="ResourceCreationLimitPolicy"
    )
    metric_groups: Optional[list[str]] = Field(default=UNSET, alias="MetricGroups")
    """Name of a metric group that metrics for this fleet are added to. In Amazon CloudWatch, you can view aggregated
    metrics for fleets that are in a metric group. A fleet can be included in only one metric group at a time. This
    attribute is used with fleets where ComputeType is EC2."""

    stopped_actions: Optional[list[StoppedActionOrStr]] = Field(default=UNSET, alias="StoppedActions")
    """A list of fleet activity that has been suspended using StopFleetActions. This includes fleet auto-scaling. This
    attribute is used with fleets where ComputeType is EC2."""

    instance_role_arn: Optional[str] = Field(default=UNSET, alias="InstanceRoleArn")
    """A unique identifier for an IAM role that manages access to your Amazon Web Services services. With an instance
    role ARN set, any application that runs on an instance in this fleet can assume the role, including install scripts,
    server processes, and daemons (background processes). Create a role or look up a role's ARN by using the IAM
    dashboard in the Amazon Web Services Management Console. Learn more about using on-box credentials for your game
    servers at Access external resources from a game server. This attribute is used with fleets where ComputeType is
    EC2."""

    certificate_configuration: Optional[CertificateConfiguration] = Field(
        default=UNSET, alias="CertificateConfiguration"
    )
    compute_type: Optional[ComputeTypeFleetAttributesOrStr] = Field(default=UNSET, alias="ComputeType")
    """The type of compute resource used to host your game servers. You can use your own compute resources with Amazon
    GameLift Servers Anywhere or use Amazon EC2 instances with managed Amazon GameLift Servers."""

    anywhere_configuration: Optional[AnywhereConfiguration] = Field(default=UNSET, alias="AnywhereConfiguration")
    instance_role_credentials_provider: Optional[InstanceRoleCredentialsProviderFleetAttributesOrStr] = Field(
        default=UNSET, alias="InstanceRoleCredentialsProvider"
    )
    """Indicates that fleet instances maintain a shared credentials file for the IAM role defined in InstanceRoleArn.
    Shared credentials allow applications that are deployed with the game server executable to communicate with other
    Amazon Web Services resources. This property is used only when the game server is integrated with the server SDK
    version 5.x. For more information about using shared credentials, see Communicate with other Amazon Web Services
    resources from your fleets. This attribute is used with fleets where ComputeType is EC2."""

    player_gateway_mode: Optional[PlayerGatewayModeFleetAttributesOrStr] = Field(
        default=UNSET, alias="PlayerGatewayMode"
    )
    """Indicates whether player gateway is enabled for this fleet. Player gateway provides benefits such as DDoS
    protection with negligible impact to latency. If ENABLED or REQUIRED, game clients can use player gateway to connect
    with the game server. If DISABLED, game clients cannot use player gateway. Instead, they have to directly connect to
    the game server."""

    player_gateway_configuration: Optional[PlayerGatewayConfiguration] = Field(
        default=UNSET, alias="PlayerGatewayConfiguration"
    )


class FleetAttributesDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    fleet_type: NotRequired[FleetTypeFleetAttributesOrStr]
    instance_type: NotRequired[InstanceTypeOrStr]
    description: NotRequired[str]
    name: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    termination_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusFleetAttributesOrStr]
    build_id: NotRequired[str]
    build_arn: NotRequired[str]
    script_id: NotRequired[str]
    script_arn: NotRequired[str]
    server_launch_path: NotRequired[str]
    server_launch_parameters: NotRequired[str]
    log_paths: NotRequired[list[str]]
    new_game_session_protection_policy: NotRequired[NewGameSessionProtectionPolicyFleetAttributesOrStr]
    operating_system: NotRequired[OperatingSystemFleetAttributesOrStr]
    resource_creation_limit_policy: NotRequired[ResourceCreationLimitPolicyDict]
    metric_groups: NotRequired[list[str]]
    stopped_actions: NotRequired[list[StoppedActionOrStr]]
    instance_role_arn: NotRequired[str]
    certificate_configuration: NotRequired[CertificateConfigurationDict]
    compute_type: NotRequired[ComputeTypeFleetAttributesOrStr]
    anywhere_configuration: NotRequired[AnywhereConfigurationDict]
    instance_role_credentials_provider: NotRequired[InstanceRoleCredentialsProviderFleetAttributesOrStr]
    player_gateway_mode: NotRequired[PlayerGatewayModeFleetAttributesOrStr]
    player_gateway_configuration: NotRequired[PlayerGatewayConfigurationDict]
