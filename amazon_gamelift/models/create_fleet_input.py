from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anywhere_configuration import AnywhereConfiguration, AnywhereConfigurationDict
from .certificate_configuration import CertificateConfiguration, CertificateConfigurationDict
from .enums.compute_type import ComputeTypeOrStr
from .enums.ec2_instance_type import Ec2InstanceTypeOrStr
from .enums.fleet_type import FleetTypeOrStr
from .enums.instance_role_credentials_provider import InstanceRoleCredentialsProviderOrStr
from .enums.new_game_session_protection_policy import NewGameSessionProtectionPolicyOrStr
from .enums.player_gateway_mode import PlayerGatewayModeOrStr
from .ip_permission import IpPermission, IpPermissionDict
from .location_configuration import LocationConfiguration, LocationConfigurationDict
from .player_gateway_configuration import PlayerGatewayConfiguration, PlayerGatewayConfigurationDict
from .resource_creation_limit_policy import ResourceCreationLimitPolicy, ResourceCreationLimitPolicyDict
from .runtime_configuration import RuntimeConfiguration, RuntimeConfigurationDict
from .tag_model import TagModel, TagModelDict


class CreateFleetInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """A descriptive label that is associated with a fleet. Fleet names do not need to be unique."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the fleet."""

    build_id: Optional[str] = Field(default=UNSET, alias="BuildId")
    """The unique identifier for a custom game server build to be deployed to a fleet with compute type EC2. You can use
    either the build ID or ARN. The build must be uploaded to Amazon GameLift Servers and in READY status. This fleet
    property can't be changed after the fleet is created."""

    script_id: Optional[str] = Field(default=UNSET, alias="ScriptId")
    """The unique identifier for a Realtime configuration script to be deployed to a fleet with compute type EC2. You
    can use either the script ID or ARN. Scripts must be uploaded to Amazon GameLift Servers prior to creating the
    fleet. This fleet property can't be changed after the fleet is created."""

    server_launch_path: Optional[str] = Field(default=UNSET, alias="ServerLaunchPath")
    """This parameter is no longer used. Specify a server launch path using the RuntimeConfiguration parameter. Requests
    that use this parameter instead continue to be valid."""

    server_launch_parameters: Optional[str] = Field(default=UNSET, alias="ServerLaunchParameters")
    """This parameter is no longer used. Specify server launch parameters using the RuntimeConfiguration parameter.
    Requests that use this parameter instead continue to be valid."""

    log_paths: Optional[list[str]] = Field(default=UNSET, alias="LogPaths")
    """This parameter is no longer used. To specify where Amazon GameLift Servers should store log files once a server
    process shuts down, use the Amazon GameLift Servers server API ProcessReady() and specify one or more directory
    paths in logParameters. For more information, see Initialize the server process in the Amazon GameLift Servers
    Developer Guide."""

    ec2_instance_type: Optional[Ec2InstanceTypeOrStr] = Field(default=UNSET, alias="EC2InstanceType")
    """The Amazon GameLift Servers-supported Amazon EC2 instance type to use with managed EC2 fleets. Instance type
    determines the computing resources that will be used to host your game servers, including CPU, memory, storage, and
    networking capacity. See Amazon Elastic Compute Cloud Instance Types for detailed descriptions of Amazon EC2
    instance types."""

    ec2_inbound_permissions: Optional[list[IpPermission]] = Field(default=UNSET, alias="EC2InboundPermissions")
    """The IP address ranges and port settings that allow inbound traffic to access game server processes and other
    processes on this fleet. Set this parameter for managed EC2 fleets. You can leave this parameter empty when creating
    the fleet, but you must call https://docs.aws.amazon.com/gamelift/latest/apireference/API_UpdateFleetPortSettings to
    set it before players can connect to game sessions. As a best practice, we recommend opening ports for remote access
    only when you need them and closing them when you're finished. For Amazon GameLift Servers Realtime fleets, Amazon
    GameLift Servers automati"""

    new_game_session_protection_policy: Optional[NewGameSessionProtectionPolicyOrStr] = Field(
        default=UNSET, alias="NewGameSessionProtectionPolicy"
    )
    """The status of termination protection for active game sessions on the fleet. By default, this property is set to
    NoProtection. You can also set game session protection for an individual game session by calling UpdateGameSession.
    NoProtection - Game sessions can be terminated during active gameplay as a result of a scale-down event.
    FullProtection - Game sessions in ACTIVE status cannot be terminated during a scale-down event."""

    runtime_configuration: Optional[RuntimeConfiguration] = Field(default=UNSET, alias="RuntimeConfiguration")
    resource_creation_limit_policy: Optional[ResourceCreationLimitPolicy] = Field(
        default=UNSET, alias="ResourceCreationLimitPolicy"
    )
    metric_groups: Optional[list[str]] = Field(default=UNSET, alias="MetricGroups")
    """The name of an Amazon Web Services CloudWatch metric group to add this fleet to. A metric group is used to
    aggregate the metrics for multiple fleets. You can specify an existing metric group name or set a new name to create
    a new metric group. A fleet can be included in only one metric group at a time."""

    peer_vpc_aws_account_id: Optional[str] = Field(default=UNSET, alias="PeerVpcAwsAccountId")
    """Used when peering your Amazon GameLift Servers fleet with a VPC, the unique identifier for the Amazon Web
    Services account that owns the VPC. You can find your account ID in the Amazon Web Services Management Console under
    account settings."""

    peer_vpc_id: Optional[str] = Field(default=UNSET, alias="PeerVpcId")
    """A unique identifier for a VPC with resources to be accessed by your Amazon GameLift Servers fleet. The VPC must
    be in the same Region as your fleet. To look up a VPC ID, use the VPC Dashboard in the Amazon Web Services
    Management Console. Learn more about VPC peering in VPC Peering with Amazon GameLift Servers Fleets."""

    fleet_type: Optional[FleetTypeOrStr] = Field(default=UNSET, alias="FleetType")
    """Indicates whether to use On-Demand or Spot instances for this fleet. By default, this property is set to
    ON_DEMAND. Learn more about when to use On-Demand versus Spot Instances. This fleet property can't be changed after
    the fleet is created."""

    instance_role_arn: Optional[str] = Field(default=UNSET, alias="InstanceRoleArn")
    """A unique identifier for an IAM role that manages access to your Amazon Web Services services. With an instance
    role ARN set, any application that runs on an instance in this fleet can assume the role, including install scripts,
    server processes, and daemons (background processes). Create a role or look up a role's ARN by using the IAM
    dashboard in the Amazon Web Services Management Console. Learn more about using on-box credentials for your game
    servers at Access external resources from a game server. This fleet property can't be changed after the fleet is
    created."""

    certificate_configuration: Optional[CertificateConfiguration] = Field(
        default=UNSET, alias="CertificateConfiguration"
    )
    locations: Optional[list[LocationConfiguration]] = Field(default=UNSET, alias="Locations")
    """A set of remote locations to deploy additional instances to and manage as a multi-location fleet. Use this
    parameter when creating a fleet in Amazon Web Services Regions that support multiple locations. You can add any
    Amazon Web Services Region or Local Zone that's supported by Amazon GameLift Servers. Provide a list of one or more
    Amazon Web Services Region codes, such as us-west-2, or Local Zone names. When using this parameter, Amazon GameLift
    Servers requires you to include your home location in the request. For a list of supported Regions and Local Zones,
    see Amazon GameLift Servers serv"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of labels to assign to the new fleet resource. Tags are developer-defined key-value pairs. Tagging Amazon
    Web Services resources is useful for resource management, access management and cost allocation. For more
    information, see Tagging Amazon Web Services Resources in the Amazon Web Services General Reference."""

    compute_type: Optional[ComputeTypeOrStr] = Field(default=UNSET, alias="ComputeType")
    """The type of compute resource used to host your game servers. EC2 – The game server build is deployed to Amazon
    EC2 instances for cloud hosting. This is the default setting. ANYWHERE – Game servers and supporting software are
    deployed to compute resources that you provide and manage. With this compute type, you can also set the
    AnywhereConfiguration parameter."""

    anywhere_configuration: Optional[AnywhereConfiguration] = Field(default=UNSET, alias="AnywhereConfiguration")
    instance_role_credentials_provider: Optional[InstanceRoleCredentialsProviderOrStr] = Field(
        default=UNSET, alias="InstanceRoleCredentialsProvider"
    )
    """Prompts Amazon GameLift Servers to generate a shared credentials file for the IAM role that's defined in
    InstanceRoleArn. The shared credentials file is stored on each fleet instance and refreshed as needed. Use shared
    credentials for applications that are deployed along with the game server executable, if the game server is
    integrated with server SDK version 5.x. For more information about using shared credentials, see Communicate with
    other Amazon Web Services resources from your fleets."""

    player_gateway_mode: Optional[PlayerGatewayModeOrStr] = Field(default=UNSET, alias="PlayerGatewayMode")
    """Configures player gateway for your fleet. Player gateway provides benefits such as DDoS protection by rate
    limiting and validating traffic before it reaches game servers, hiding game server IP addresses from players, and
    providing updated endpoints when relay endpoints become unhealthy. Note, player gateway is only available for fleets
    using server SDK 5.x or later game server builds. How it works: When enabled, game clients connect to relay
    endpoints instead of to your game servers. Player gateway validates player gateway tokens and routes traffic to the
    appropriate game server. Your game bac"""

    player_gateway_configuration: Optional[PlayerGatewayConfiguration] = Field(
        default=UNSET, alias="PlayerGatewayConfiguration"
    )


class CreateFleetInputDict(TypedDict):
    name: str
    description: NotRequired[str]
    build_id: NotRequired[str]
    script_id: NotRequired[str]
    server_launch_path: NotRequired[str]
    server_launch_parameters: NotRequired[str]
    log_paths: NotRequired[list[str]]
    ec2_instance_type: NotRequired[Ec2InstanceTypeOrStr]
    ec2_inbound_permissions: NotRequired[list[IpPermissionDict]]
    new_game_session_protection_policy: NotRequired[NewGameSessionProtectionPolicyOrStr]
    runtime_configuration: NotRequired[RuntimeConfigurationDict]
    resource_creation_limit_policy: NotRequired[ResourceCreationLimitPolicyDict]
    metric_groups: NotRequired[list[str]]
    peer_vpc_aws_account_id: NotRequired[str]
    peer_vpc_id: NotRequired[str]
    fleet_type: NotRequired[FleetTypeOrStr]
    instance_role_arn: NotRequired[str]
    certificate_configuration: NotRequired[CertificateConfigurationDict]
    locations: NotRequired[list[LocationConfigurationDict]]
    tags: NotRequired[list[TagModelDict]]
    compute_type: NotRequired[ComputeTypeOrStr]
    anywhere_configuration: NotRequired[AnywhereConfigurationDict]
    instance_role_credentials_provider: NotRequired[InstanceRoleCredentialsProviderOrStr]
    player_gateway_mode: NotRequired[PlayerGatewayModeOrStr]
    player_gateway_configuration: NotRequired[PlayerGatewayConfigurationDict]
