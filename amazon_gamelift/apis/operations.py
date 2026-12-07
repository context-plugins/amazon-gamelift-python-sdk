from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.add_stream_group_locations_error import (
    AddStreamGroupLocationsErrorBody,
    add_stream_group_locations_error_mapper,
)
from ..errors.associate_applications_error import AssociateApplicationsErrorBody, associate_applications_error_mapper
from ..errors.claim_game_server2_error import ClaimGameServer2ErrorBody, claim_game_server2_error_mapper
from ..errors.create_stream_session_admin_shell_error import (
    CreateStreamSessionAdminShellErrorBody,
    create_stream_session_admin_shell_error_mapper,
)
from ..errors.create_stream_session_connection_error import (
    CreateStreamSessionConnectionErrorBody,
    create_stream_session_connection_error_mapper,
)
from ..errors.describe_container_group_port_mappings_error import (
    DescribeContainerGroupPortMappingsErrorBody,
    describe_container_group_port_mappings_error_mapper,
)
from ..errors.describe_fleet_deployment_error import (
    DescribeFleetDeploymentErrorBody,
    describe_fleet_deployment_error_mapper,
)
from ..errors.disassociate_applications_error import (
    DisassociateApplicationsErrorBody,
    disassociate_applications_error_mapper,
)
from ..errors.export_stream_session_files_error import (
    ExportStreamSessionFilesErrorBody,
    export_stream_session_files_error_mapper,
)
from ..errors.get_player_connection_details_error import (
    GetPlayerConnectionDetailsErrorBody,
    get_player_connection_details_error_mapper,
)
from ..errors.list_application_shader_caches_error import (
    ListApplicationShaderCachesErrorBody,
    list_application_shader_caches_error_mapper,
)
from ..errors.list_container_group_definition_versions_error import (
    ListContainerGroupDefinitionVersionsErrorBody,
    list_container_group_definition_versions_error_mapper,
)
from ..errors.list_fleet_deployments_error import ListFleetDeploymentsErrorBody, list_fleet_deployments_error_mapper
from ..errors.remove_stream_group_locations_error import (
    RemoveStreamGroupLocationsErrorBody,
    remove_stream_group_locations_error_mapper,
)
from ..errors.request_upload_credentials2_error import (
    RequestUploadCredentials2ErrorBody,
    request_upload_credentials2_error_mapper,
)
from ..errors.resolve_alias2_error import ResolveAlias2ErrorBody, resolve_alias2_error_mapper
from ..errors.resume_game_server_group2_error import (
    ResumeGameServerGroup2ErrorBody,
    resume_game_server_group2_error_mapper,
)
from ..errors.revoke_stream_url_error import RevokeStreamUrlErrorBody, revoke_stream_url_error_mapper
from ..errors.suspend_game_server_group2_error import (
    SuspendGameServerGroup2ErrorBody,
    suspend_game_server_group2_error_mapper,
)
from ..errors.terminate_game_session_error import TerminateGameSessionErrorBody, terminate_game_session_error_mapper
from ..models.add_stream_group_locations_output import AddStreamGroupLocationsOutput
from ..models.associate_applications_output import AssociateApplicationsOutput
from ..models.create_stream_session_admin_shell_output import CreateStreamSessionAdminShellOutput
from ..models.create_stream_session_connection_output import CreateStreamSessionConnectionOutput
from ..models.disassociate_applications_output import DisassociateApplicationsOutput
from ..models.enums.x_amz_target_claim_game_server import XAmzTargetClaimGameServerOrStr
from ..models.enums.x_amz_target_describe_container_group_port_mappings import (
    XAmzTargetDescribeContainerGroupPortMappingsOrStr,
)
from ..models.enums.x_amz_target_describe_fleet_deployment import XAmzTargetDescribeFleetDeploymentOrStr
from ..models.enums.x_amz_target_get_player_connection_details import XAmzTargetGetPlayerConnectionDetailsOrStr
from ..models.enums.x_amz_target_list_container_group_definition_versions import (
    XAmzTargetListContainerGroupDefinitionVersionsOrStr,
)
from ..models.enums.x_amz_target_list_fleet_deployments import XAmzTargetListFleetDeploymentsOrStr
from ..models.enums.x_amz_target_request_upload_credentials import XAmzTargetRequestUploadCredentialsOrStr
from ..models.enums.x_amz_target_resolve_alias import XAmzTargetResolveAliasOrStr
from ..models.enums.x_amz_target_resume_game_server_group import XAmzTargetResumeGameServerGroupOrStr
from ..models.enums.x_amz_target_suspend_game_server_group import XAmzTargetSuspendGameServerGroupOrStr
from ..models.enums.x_amz_target_terminate_game_session import XAmzTargetTerminateGameSessionOrStr
from ..models.list_application_shader_caches_output import ListApplicationShaderCachesOutput
from ..models.streamgroups_associations_request import (
    StreamgroupsAssociationsRequest,
    StreamgroupsAssociationsRequestDict,
)
from ..models.streamgroups_disassociations_request import (
    StreamgroupsDisassociationsRequest,
    StreamgroupsDisassociationsRequestDict,
)
from ..models.streamgroups_locations_request import StreamgroupsLocationsRequest, StreamgroupsLocationsRequestDict
from ..models.streamgroups_streamsessions_connections_request import (
    StreamgroupsStreamsessionsConnectionsRequest,
    StreamgroupsStreamsessionsConnectionsRequestDict,
)
from ..models.streamgroups_streamsessions_exportfiles_request import (
    StreamgroupsStreamsessionsExportfilesRequest,
    StreamgroupsStreamsessionsExportfilesRequestDict,
)
from ..models.streamgroups_streamurls_revoke_request import (
    StreamgroupsStreamurlsRevokeRequest,
    StreamgroupsStreamurlsRevokeRequestDict,
)
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def add_stream_group_locations(
        self,
        identifier: str,
        *,
        body: StreamgroupsLocationsRequest | StreamgroupsLocationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AddStreamGroupLocationsOutput:
        """Add locations that can host stream sessions. To add a location, the stream group must be in ACTIVE status.
        You configure locations and their corresponding capacity for each stream group. Creating a stream group in a
        location that's nearest to your end users can help minimize latency and improve quality. This operation
        provisions stream capacity at the specified locations. By default, all locations have 1 or 2 capacity, depending
        on the stream class option: 2 for 'High' and 1 for 'Ultra' and 'Win2022'. This operation also copies the content
        files of all associated applications to an internal S3 bucket at each location. This allows Amazon GameLift
        Streams to host performant stream sessions.

        Args:
            identifier: A stream group to add the specified locations to. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.add_stream_group_locations(identifier, body=body, request_options=request_options)
        )

    def associate_applications(
        self,
        identifier: str,
        *,
        body: StreamgroupsAssociationsRequest | StreamgroupsAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateApplicationsOutput:
        """When you associate, or link, an application with a stream group, then Amazon GameLift Streams can launch the
        application using the stream group's allocated compute resources. The stream group must be in ACTIVE status. You
        can reverse this action by using DisassociateApplications. If a stream group does not already have a linked
        application, Amazon GameLift Streams will automatically assign the first application provided in
        ApplicationIdentifiers as the default.

        Args:
            identifier: A stream group to associate to the applications. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_applications(identifier, body=body, request_options=request_options)
        )

    def claim_game_server2(
        self, x_amz_target: XAmzTargetClaimGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This API works with the following fleet types: EC2 (FleetIQ) Locates an available game server and temporarily
        reserves it to host gameplay and players. This operation is called from a game client or client service (such as
        a matchmaker) to request hosting resources for a new game session. In response, Amazon GameLift Servers FleetIQ
        locates an available game server, places it in CLAIMED status for 60 seconds, and returns connection information
        that players can use to connect to the game server. To claim a game server, identify a game server group. You
        can also specify a game server ID, although this approach bypasses Amazon GameLift Servers FleetIQ placement
        optimization. Optionally, include game data to pass to the game server at the start of a game session, such as a
        game map or player information. Add filter options to further restrict how a game server is chosen, such as only
        allowing game servers on ACTIVE instances to be claimed. When a game server is successfully claimed, connection
        information is returned. A claimed game server's utilization status remains AVAILABLE while the claim status is
        set to CLAIMED for up to 60 seconds. This time period gives the game server time to

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; InvalidRequestException; NotFoundException; OutOfCapacityException;
                UnauthorizedException InternalServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.claim_game_server2(x_amz_target, request_options=request_options))

    def create_stream_session_admin_shell(
        self, identifier: str, stream_session_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CreateStreamSessionAdminShellOutput:
        """Creates an administrative terminal session with full access to the live runtime environment of the Amazon
        GameLift Streams stream session. Use the returned credentials (SessionId, StreamUrl and TokenValue) with the
        Amazon Web Services Systems Manager Session Manager plugin for the CLI to access the terminal session. The
        stream session must be in one of the following statuses: ACTIVE, CONNECTED, PENDING_CLIENT_RECONNECTION, or
        RECONNECTING. The StreamUrl is valid for 60 seconds. After it expires, call this operation again to get a new
        URL. The returned credentials grant full access to the live runtime environment of the Amazon GameLift Streams
        stream session. The operator who connects to the terminal session has the same level of access that your Amazon
        GameLift Streams applications have, including potentially user input, screen images, and application data files.
        Grant permissions to call this operation only to trusted IAM identities that require live runtime environment
        access.

        Args:
            identifier: The stream group that runs this stream session. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            stream_session_identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                StreamSessionAccessNotReadyException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                StreamSessionAccessNotReadyException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_stream_session_admin_shell(
                identifier, stream_session_identifier, request_options=request_options
            ),
        )

    def create_stream_session_connection(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        body: (
            StreamgroupsStreamsessionsConnectionsRequest | StreamgroupsStreamsessionsConnectionsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateStreamSessionConnectionOutput:
        """Enables clients to reconnect to a stream session while preserving all session state and data in the
        disconnected session. This reconnection process can be initiated when a stream session is in either
        PENDING_CLIENT_RECONNECTION or ACTIVE status. The process works as follows: Initial disconnect: When a client
        disconnects or loses connection, the stream session transitions from CONNECTED to PENDING_CLIENT_RECONNECTION
        Reconnection time window: Clients have ConnectionTimeoutSeconds (defined in StartStreamSession) to reconnect
        before session termination Your backend server must call CreateStreamSessionConnection to initiate reconnection
        Session transitions to RECONNECTING status Reconnection completion: On successful CreateStreamSessionConnection,
        session status changes to ACTIVE Provide the new connection information to the requesting client Client must
        establish connection within ConnectionTimeoutSeconds Session terminates automatically if client fails to connect
        in time For more information about the stream session lifecycle, see Stream sessions in the Amazon GameLift
        Streams Developer Guide. To begin re-connecting to an existing stream session, specify the stream group ID and
        strea

        Args:
            identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                The stream group that you want to run this stream session with. The stream group must be in ACTIVE
                status.
            stream_session_identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567. The stream session must be in PENDING_CLIENT_RECONNECTION or ACTIVE status.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | GameliftstreamsConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_stream_session_connection(
                identifier, stream_session_identifier, body=body, request_options=request_options
            ),
        )

    def describe_container_group_port_mappings(
        self,
        x_amz_target: XAmzTargetDescribeContainerGroupPortMappingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves the port mappings for a container group
        running on a container fleet. Port mappings show how container ports are mapped to connection ports on the fleet
        instance. Use this operation to find the connection port for a specific container on a fleet instance. Request
        options Get port mappings for a game server container group. Provide the fleet ID, set ContainerGroupType to
        GAME_SERVER, and specify the ComputeName for the game server container group. Get port mappings for a
        per-instance container group. Provide the fleet ID, set ContainerGroupType to PER_INSTANCE, and specify the
        InstanceId for the instance. Optionally filter results to a single container by providing a ContainerName.
        Results This operation returns the fleet ID, fleet ARN, location, container group definition ARN, container
        group type, compute name (for game server container groups), instance ID, and a list of
        ContainerGroupPortMapping objects. Each object contains the container name, runtime ID, and a list of port
        mappings that show how container ports map to connection ports on the instance. Learn more Connect to containers
        Create a container group de

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; LimitExceededException; NotFoundException;
                UnauthorizedException; UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_container_group_port_mappings(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_fleet_deployment(
        self,
        x_amz_target: XAmzTargetDescribeFleetDeploymentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves information about a managed container
        fleet deployment. Request options Get information about the latest deployment for a specific fleet. Provide the
        fleet ID or ARN. Get information about a specific deployment. Provide the fleet ID or ARN and the deployment ID.
        Results If successful, a FleetDeployment object is returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException;
                UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_fleet_deployment(x_amz_target, request_options=request_options))

    def disassociate_applications(
        self,
        identifier: str,
        *,
        body: StreamgroupsDisassociationsRequest | StreamgroupsDisassociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisassociateApplicationsOutput:
        """When you disassociate, or unlink, an application from a stream group, you can no longer stream this
        application by using that stream group's allocated compute resources. Any streams in process will continue until
        they terminate, which helps avoid interrupting an end-user's stream. Amazon GameLift Streams will not initiate
        new streams in the stream group using the disassociated application. The disassociate action does not affect the
        stream capacity of a stream group. To disassociate an application, the stream group must be in ACTIVE status. If
        you disassociate the default application, Amazon GameLift Streams will automatically choose a new default
        application from the remaining associated applications. To change which application is the default application,
        call UpdateStreamGroup and specify a new DefaultApplicationIdentifier.

        Args:
            identifier: A stream group to disassociate these applications from. This value is an Amazon Resource Name
                (ARN) or ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_applications(identifier, body=body, request_options=request_options)
        )

    def export_stream_session_files(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        body: (
            StreamgroupsStreamsessionsExportfilesRequest | StreamgroupsStreamsessionsExportfilesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Export the files that your application modifies or generates in a stream session, which can help you debug or
        verify your application. When your application runs, it generates output files such as logs, diagnostic
        information, crash dumps, save files, user data, screenshots, and so on. The files can be defined by the engine
        or frameworks that your application uses, or information that you've programmed your application to output. You
        can only call this action on a stream session that is in progress, specifically in one of the following statuses
        ACTIVE, CONNECTED, PENDING_CLIENT_RECONNECTION, and RECONNECTING. You must provide an Amazon Simple Storage
        Service (Amazon S3) bucket to store the files in. When the session ends, Amazon GameLift Streams produces a
        compressed folder that contains all of the files and directories that were modified or created by the
        application during the stream session. AWS uses your security credentials to authenticate and authorize access
        to your Amazon S3 bucket. Amazon GameLift Streams collects the following generated and modified files. Find them
        in the corresponding folders in the .zip archive. application/: The folder where your application or game i

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            stream_session_identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.export_stream_session_files(
                identifier, stream_session_identifier, body=body, request_options=request_options
            ),
        )

    def get_player_connection_details(
        self,
        x_amz_target: XAmzTargetGetPlayerConnectionDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: EC2 (server SDK 5.x or later), Container Retrieves connection
        details for game clients to connect to game sessions. Player gateway benefits: DDoS protection with negligible
        impact to latency. To enable player gateway on your fleet, set PlayerGatewayMode to ENABLED or REQUIRED when
        calling CreateFleet or CreateContainerFleet. How to use: After creating a game session and adding players, call
        this operation with the game session ID and player IDs. When player gateway is enabled, the response includes
        connection endpoints and player gateway tokens that your game clients can use to connect to the game session
        through player gateway. To learn more about player gateway integration, see DDoS protection with Amazon GameLift
        Servers player gateway. When player gateway is disabled or in locations where player gateway is not supported,
        this operation returns game server connection information without player gateway tokens, so that your game
        clients directly connect to the game server endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidGameSessionStatusException; InvalidRequestException;
                LimitExceededException; NotFoundException; UnauthorizedException; UnsupportedRegionException ``error``
                is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_player_connection_details(x_amz_target, request_options=request_options)
        )

    def list_application_shader_caches(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListApplicationShaderCachesOutput:
        """Lists the shader caches associated with an Amazon GameLift Streams application. Each shader cache entry
        includes its status, associated stream groups, and size in bytes. Returns shader caches associated with the
        specified Amazon GameLift Streams application in all statuses.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_application_shader_caches(identifier, request_options=request_options)
        )

    def list_container_group_definition_versions(
        self,
        x_amz_target: XAmzTargetListContainerGroupDefinitionVersionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves all versions of a container group
        definition. Use the pagination parameters to retrieve results in a set of sequential pages. Request options: Get
        all versions of a specified container group definition. Specify the container group definition name or ARN
        value. (If the ARN value has a version number, it's ignored.) Results: If successful, this operation returns the
        complete properties of a set of container group definition versions that match the request. This operation
        returns the list of container group definitions in descending version order (latest first). Learn more Manage a
        container group definition

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException;
                UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_container_group_definition_versions(
                x_amz_target, request_options=request_options
            ),
        )

    def list_fleet_deployments(
        self, x_amz_target: XAmzTargetListFleetDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This API works with the following fleet types: Container Retrieves a collection of container fleet
        deployments in an Amazon Web Services Region. Use the pagination parameters to retrieve results as a set of
        sequential pages. Request options Get a list of all deployments. Call this operation without specifying a fleet
        ID. Get a list of all deployments for a fleet. Specify the container fleet ID or ARN value. Results If
        successful, this operation returns a list of deployments that match the request parameters. A NextToken value is
        also returned if there are more result pages to retrieve. Deployments are returned starting with the latest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException;
                UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_fleet_deployments(x_amz_target, request_options=request_options))

    def remove_stream_group_locations(
        self, identifier: str, locations: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Removes a set of remote locations from this stream group. To remove a location, the stream group must be in
        ACTIVE status. When you remove a location, Amazon GameLift Streams releases allocated compute resources in that
        location. Stream sessions can no longer start from removed locations in a stream group. Amazon GameLift Streams
        also deletes the content files of all associated applications that were in Amazon GameLift Streams's internal
        Amazon S3 bucket at this location. You cannot remove the Amazon Web Services Region location where you initially
        created this stream group, known as the primary location. However, you can set the stream capacity to zero to
        avoid incurring costs for allocated compute resources in that location.

        Args:
            identifier: A stream group to remove the specified locations from. This value is an Amazon Resource Name
                (ARN) or ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            locations: A set of locations to remove this stream group. For example, us-east-1. For a complete list of
                locations that Amazon GameLift Streams supports, refer to Regions, quotas, and limitations in the Amazon
                GameLift Streams Developer Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.remove_stream_group_locations(
                identifier, locations, request_options=request_options
            ),
        )

    def request_upload_credentials2(
        self,
        x_amz_target: XAmzTargetRequestUploadCredentialsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: EC2 Retrieves a fresh set of credentials for use when
        uploading a new set of game build files to Amazon GameLift Servers's Amazon S3. This is done as part of the
        build creation process; see CreateBuild. To request new credentials, specify the build ID as returned with an
        initial CreateBuild request. If successful, a new set of credentials are returned, along with the S3 storage
        location associated with the build ID. Learn more Create a Build with Files in S3 All APIs by task

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.request_upload_credentials2(x_amz_target, request_options=request_options)
        )

    def resolve_alias2(
        self, x_amz_target: XAmzTargetResolveAliasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This API works with the following fleet types: EC2, Anywhere, Container Attempts to retrieve a fleet ID that
        is associated with an alias. Specify a unique alias identifier. If the alias has a SIMPLE routing strategy,
        Amazon GameLift Servers returns a fleet ID. If the alias has a TERMINAL routing strategy, the result is a
        TerminalRoutingStrategyException. Related actions All APIs by task

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException;
                TerminalRoutingStrategyException; UnauthorizedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.resolve_alias2(x_amz_target, request_options=request_options))

    def resume_game_server_group2(
        self, x_amz_target: XAmzTargetResumeGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This API works with the following fleet types: EC2 (FleetIQ) Reinstates activity on a game server group after
        it has been suspended. A game server group might be suspended by the SuspendGameServerGroup operation, or it
        might be suspended involuntarily due to a configuration problem. In the second case, you can manually resume
        activity on the group once the configuration problem has been resolved. Refer to the game server group status
        and status reason for more information on why group activity is suspended. To resume activity, specify a game
        server group ARN and the type of activity to be resumed. If successful, a GameServerGroup object is returned
        showing that the resumed activity is no longer listed in SuspendedActions. Learn more Amazon GameLift Servers
        FleetIQ Guide

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.resume_game_server_group2(x_amz_target, request_options=request_options))

    def revoke_stream_url(
        self,
        identifier: str,
        stream_url_identifier: str,
        *,
        body: StreamgroupsStreamurlsRevokeRequest | StreamgroupsStreamurlsRevokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Revokes a stream URL so that it can no longer start new stream sessions. By default, stream sessions that are
        already running continue until they end on their own. To also end running sessions, set RevocationMode to
        REVOKE_AND_TERMINATE_SESSIONS. Revoking a stream URL is permanent. The status of the stream URL changes to
        REVOKED.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                This is the stream group that owns the stream URL.
            stream_url_identifier: The unique identifier of the stream URL to revoke. Specify a stream URL ID or Amazon
                Resource Name (ARN). Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamurl/sg-1AB2C3De4/su-1AB2C3De4. Example ID:
                su-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.revoke_stream_url(
                identifier, stream_url_identifier, body=body, request_options=request_options
            ),
        )

    def suspend_game_server_group2(
        self,
        x_amz_target: XAmzTargetSuspendGameServerGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: EC2 (FleetIQ) Temporarily stops activity on a game server
        group without terminating instances or the game server group. You can restart activity by calling
        ResumeGameServerGroup. You can suspend the following activity: Instance type replacement - This activity
        evaluates the current game hosting viability of all Spot instance types that are defined for the game server
        group. It updates the Auto Scaling group to remove nonviable Spot Instance types, which have a higher chance of
        game server interruptions. It then balances capacity across the remaining viable Spot Instance types. When this
        activity is suspended, the Auto Scaling group continues with its current balance, regardless of viability.
        Instance protection, utilization metrics, and capacity scaling activities continue to be active. To suspend
        activity, specify a game server group ARN and the type of activity to be suspended. If successful, a
        GameServerGroup object is returned showing that the activity is listed in SuspendedActions. Learn more Amazon
        GameLift Servers FleetIQ Guide

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.suspend_game_server_group2(x_amz_target, request_options=request_options))

    def terminate_game_session(
        self, x_amz_target: XAmzTargetTerminateGameSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This API works with the following fleet types: EC2, Anywhere, Container Ends a game session that's currently
        in progress. Use this action to terminate any game session that isn't in ERROR status. Terminating a game
        session is the most efficient way to free up a server process when it's hosting a game session that's in a bad
        state or not ending properly. You can use this action to terminate a game session that's being hosted on any
        type of Amazon GameLift Servers fleet compute, including computes for managed EC2, managed container, and
        Anywhere fleets. The game server must be integrated with Amazon GameLift Servers server SDK 5.x or greater.
        Request options Request termination for a single game session. Provide the game session ID and the termination
        mode. There are two potential methods for terminating a game session: Initiate a graceful termination using the
        normal game session shutdown sequence. With this mode, the Amazon GameLift Servers service prompts the server
        process that's hosting the game session by calling the server SDK callback method OnProcessTerminate(). The
        callback implementation is part of the custom game server code. It might involve a variety of actions to grace

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidGameSessionStatusException; InvalidRequestException;
                NotFoundException; NotReadyException; UnauthorizedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.terminate_game_session(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def add_stream_group_locations(
        self,
        identifier: str,
        *,
        body: StreamgroupsLocationsRequest | StreamgroupsLocationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AddStreamGroupLocationsOutput:
        """Add locations that can host stream sessions. To add a location, the stream group must be in ACTIVE status.
        You configure locations and their corresponding capacity for each stream group. Creating a stream group in a
        location that's nearest to your end users can help minimize latency and improve quality. This operation
        provisions stream capacity at the specified locations. By default, all locations have 1 or 2 capacity, depending
        on the stream class option: 2 for 'High' and 1 for 'Ultra' and 'Win2022'. This operation also copies the content
        files of all associated applications to an internal S3 bucket at each location. This allows Amazon GameLift
        Streams to host performant stream sessions.

        Args:
            identifier: A stream group to add the specified locations to. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.add_stream_group_locations(
                identifier, body=body, request_options=request_options
            ),
        )

    async def associate_applications(
        self,
        identifier: str,
        *,
        body: StreamgroupsAssociationsRequest | StreamgroupsAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateApplicationsOutput:
        """When you associate, or link, an application with a stream group, then Amazon GameLift Streams can launch the
        application using the stream group's allocated compute resources. The stream group must be in ACTIVE status. You
        can reverse this action by using DisassociateApplications. If a stream group does not already have a linked
        application, Amazon GameLift Streams will automatically assign the first application provided in
        ApplicationIdentifiers as the default.

        Args:
            identifier: A stream group to associate to the applications. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_applications(identifier, body=body, request_options=request_options)
        )

    async def claim_game_server2(
        self, x_amz_target: XAmzTargetClaimGameServerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This API works with the following fleet types: EC2 (FleetIQ) Locates an available game server and temporarily
        reserves it to host gameplay and players. This operation is called from a game client or client service (such as
        a matchmaker) to request hosting resources for a new game session. In response, Amazon GameLift Servers FleetIQ
        locates an available game server, places it in CLAIMED status for 60 seconds, and returns connection information
        that players can use to connect to the game server. To claim a game server, identify a game server group. You
        can also specify a game server ID, although this approach bypasses Amazon GameLift Servers FleetIQ placement
        optimization. Optionally, include game data to pass to the game server at the start of a game session, such as a
        game map or player information. Add filter options to further restrict how a game server is chosen, such as only
        allowing game servers on ACTIVE instances to be claimed. When a game server is successfully claimed, connection
        information is returned. A claimed game server's utilization status remains AVAILABLE while the claim status is
        set to CLAIMED for up to 60 seconds. This time period gives the game server time to

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; InvalidRequestException; NotFoundException; OutOfCapacityException;
                UnauthorizedException InternalServiceException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.claim_game_server2(x_amz_target, request_options=request_options))

    async def create_stream_session_admin_shell(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateStreamSessionAdminShellOutput:
        """Creates an administrative terminal session with full access to the live runtime environment of the Amazon
        GameLift Streams stream session. Use the returned credentials (SessionId, StreamUrl and TokenValue) with the
        Amazon Web Services Systems Manager Session Manager plugin for the CLI to access the terminal session. The
        stream session must be in one of the following statuses: ACTIVE, CONNECTED, PENDING_CLIENT_RECONNECTION, or
        RECONNECTING. The StreamUrl is valid for 60 seconds. After it expires, call this operation again to get a new
        URL. The returned credentials grant full access to the live runtime environment of the Amazon GameLift Streams
        stream session. The operator who connects to the terminal session has the same level of access that your Amazon
        GameLift Streams applications have, including potentially user input, screen images, and application data files.
        Grant permissions to call this operation only to trusted IAM identities that require live runtime environment
        access.

        Args:
            identifier: The stream group that runs this stream session. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            stream_session_identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                StreamSessionAccessNotReadyException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                StreamSessionAccessNotReadyException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_stream_session_admin_shell(
                identifier, stream_session_identifier, request_options=request_options
            ),
        )

    async def create_stream_session_connection(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        body: (
            StreamgroupsStreamsessionsConnectionsRequest | StreamgroupsStreamsessionsConnectionsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateStreamSessionConnectionOutput:
        """Enables clients to reconnect to a stream session while preserving all session state and data in the
        disconnected session. This reconnection process can be initiated when a stream session is in either
        PENDING_CLIENT_RECONNECTION or ACTIVE status. The process works as follows: Initial disconnect: When a client
        disconnects or loses connection, the stream session transitions from CONNECTED to PENDING_CLIENT_RECONNECTION
        Reconnection time window: Clients have ConnectionTimeoutSeconds (defined in StartStreamSession) to reconnect
        before session termination Your backend server must call CreateStreamSessionConnection to initiate reconnection
        Session transitions to RECONNECTING status Reconnection completion: On successful CreateStreamSessionConnection,
        session status changes to ACTIVE Provide the new connection information to the requesting client Client must
        establish connection within ConnectionTimeoutSeconds Session terminates automatically if client fails to connect
        in time For more information about the stream session lifecycle, see Stream sessions in the Amazon GameLift
        Streams Developer Guide. To begin re-connecting to an existing stream session, specify the stream group ID and
        strea

        Args:
            identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                The stream group that you want to run this stream session with. The stream group must be in ACTIVE
                status.
            stream_session_identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567. The stream session must be in PENDING_CLIENT_RECONNECTION or ACTIVE status.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | GameliftstreamsConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_stream_session_connection(
                identifier, stream_session_identifier, body=body, request_options=request_options
            ),
        )

    async def describe_container_group_port_mappings(
        self,
        x_amz_target: XAmzTargetDescribeContainerGroupPortMappingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves the port mappings for a container group
        running on a container fleet. Port mappings show how container ports are mapped to connection ports on the fleet
        instance. Use this operation to find the connection port for a specific container on a fleet instance. Request
        options Get port mappings for a game server container group. Provide the fleet ID, set ContainerGroupType to
        GAME_SERVER, and specify the ComputeName for the game server container group. Get port mappings for a
        per-instance container group. Provide the fleet ID, set ContainerGroupType to PER_INSTANCE, and specify the
        InstanceId for the instance. Optionally filter results to a single container by providing a ContainerName.
        Results This operation returns the fleet ID, fleet ARN, location, container group definition ARN, container
        group type, compute name (for game server container groups), instance ID, and a list of
        ContainerGroupPortMapping objects. Each object contains the container name, runtime ID, and a list of port
        mappings that show how container ports map to connection ports on the instance. Learn more Connect to containers
        Create a container group de

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; LimitExceededException; NotFoundException;
                UnauthorizedException; UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_container_group_port_mappings(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_fleet_deployment(
        self,
        x_amz_target: XAmzTargetDescribeFleetDeploymentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves information about a managed container
        fleet deployment. Request options Get information about the latest deployment for a specific fleet. Provide the
        fleet ID or ARN. Get information about a specific deployment. Provide the fleet ID or ARN and the deployment ID.
        Results If successful, a FleetDeployment object is returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException;
                UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_fleet_deployment(x_amz_target, request_options=request_options)
        )

    async def disassociate_applications(
        self,
        identifier: str,
        *,
        body: StreamgroupsDisassociationsRequest | StreamgroupsDisassociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisassociateApplicationsOutput:
        """When you disassociate, or unlink, an application from a stream group, you can no longer stream this
        application by using that stream group's allocated compute resources. Any streams in process will continue until
        they terminate, which helps avoid interrupting an end-user's stream. Amazon GameLift Streams will not initiate
        new streams in the stream group using the disassociated application. The disassociate action does not affect the
        stream capacity of a stream group. To disassociate an application, the stream group must be in ACTIVE status. If
        you disassociate the default application, Amazon GameLift Streams will automatically choose a new default
        application from the remaining associated applications. To change which application is the default application,
        call UpdateStreamGroup and specify a new DefaultApplicationIdentifier.

        Args:
            identifier: A stream group to disassociate these applications from. This value is an Amazon Resource Name
                (ARN) or ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_applications(
                identifier, body=body, request_options=request_options
            ),
        )

    async def export_stream_session_files(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        body: (
            StreamgroupsStreamsessionsExportfilesRequest | StreamgroupsStreamsessionsExportfilesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Export the files that your application modifies or generates in a stream session, which can help you debug or
        verify your application. When your application runs, it generates output files such as logs, diagnostic
        information, crash dumps, save files, user data, screenshots, and so on. The files can be defined by the engine
        or frameworks that your application uses, or information that you've programmed your application to output. You
        can only call this action on a stream session that is in progress, specifically in one of the following statuses
        ACTIVE, CONNECTED, PENDING_CLIENT_RECONNECTION, and RECONNECTING. You must provide an Amazon Simple Storage
        Service (Amazon S3) bucket to store the files in. When the session ends, Amazon GameLift Streams produces a
        compressed folder that contains all of the files and directories that were modified or created by the
        application during the stream session. AWS uses your security credentials to authenticate and authorize access
        to your Amazon S3 bucket. Amazon GameLift Streams collects the following generated and modified files. Find them
        in the corresponding folders in the .zip archive. application/: The folder where your application or game i

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            stream_session_identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.export_stream_session_files(
                identifier, stream_session_identifier, body=body, request_options=request_options
            ),
        )

    async def get_player_connection_details(
        self,
        x_amz_target: XAmzTargetGetPlayerConnectionDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: EC2 (server SDK 5.x or later), Container Retrieves connection
        details for game clients to connect to game sessions. Player gateway benefits: DDoS protection with negligible
        impact to latency. To enable player gateway on your fleet, set PlayerGatewayMode to ENABLED or REQUIRED when
        calling CreateFleet or CreateContainerFleet. How to use: After creating a game session and adding players, call
        this operation with the game session ID and player IDs. When player gateway is enabled, the response includes
        connection endpoints and player gateway tokens that your game clients can use to connect to the game session
        through player gateway. To learn more about player gateway integration, see DDoS protection with Amazon GameLift
        Servers player gateway. When player gateway is disabled or in locations where player gateway is not supported,
        this operation returns game server connection information without player gateway tokens, so that your game
        clients directly connect to the game server endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidGameSessionStatusException; InvalidRequestException;
                LimitExceededException; NotFoundException; UnauthorizedException; UnsupportedRegionException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_player_connection_details(x_amz_target, request_options=request_options)
        )

    async def list_application_shader_caches(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListApplicationShaderCachesOutput:
        """Lists the shader caches associated with an Amazon GameLift Streams application. Each shader cache entry
        includes its status, associated stream groups, and size in bytes. Returns shader caches associated with the
        specified Amazon GameLift Streams application in all statuses.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_application_shader_caches(identifier, request_options=request_options)
        )

    async def list_container_group_definition_versions(
        self,
        x_amz_target: XAmzTargetListContainerGroupDefinitionVersionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves all versions of a container group
        definition. Use the pagination parameters to retrieve results in a set of sequential pages. Request options: Get
        all versions of a specified container group definition. Specify the container group definition name or ARN
        value. (If the ARN value has a version number, it's ignored.) Results: If successful, this operation returns the
        complete properties of a set of container group definition versions that match the request. This operation
        returns the list of container group definitions in descending version order (latest first). Learn more Manage a
        container group definition

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException;
                UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_container_group_definition_versions(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_fleet_deployments(
        self,
        x_amz_target: XAmzTargetListFleetDeploymentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves a collection of container fleet
        deployments in an Amazon Web Services Region. Use the pagination parameters to retrieve results as a set of
        sequential pages. Request options Get a list of all deployments. Call this operation without specifying a fleet
        ID. Get a list of all deployments for a fleet. Specify the container fleet ID or ARN value. Results If
        successful, this operation returns a list of deployments that match the request parameters. A NextToken value is
        also returned if there are more result pages to retrieve. Deployments are returned starting with the latest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException;
                UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_fleet_deployments(x_amz_target, request_options=request_options)
        )

    async def remove_stream_group_locations(
        self, identifier: str, locations: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Removes a set of remote locations from this stream group. To remove a location, the stream group must be in
        ACTIVE status. When you remove a location, Amazon GameLift Streams releases allocated compute resources in that
        location. Stream sessions can no longer start from removed locations in a stream group. Amazon GameLift Streams
        also deletes the content files of all associated applications that were in Amazon GameLift Streams's internal
        Amazon S3 bucket at this location. You cannot remove the Amazon Web Services Region location where you initially
        created this stream group, known as the primary location. However, you can set the stream capacity to zero to
        avoid incurring costs for allocated compute resources in that location.

        Args:
            identifier: A stream group to remove the specified locations from. This value is an Amazon Resource Name
                (ARN) or ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            locations: A set of locations to remove this stream group. For example, us-east-1. For a complete list of
                locations that Amazon GameLift Streams supports, refer to Regions, quotas, and limitations in the Amazon
                GameLift Streams Developer Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.remove_stream_group_locations(
                identifier, locations, request_options=request_options
            ),
        )

    async def request_upload_credentials2(
        self,
        x_amz_target: XAmzTargetRequestUploadCredentialsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: EC2 Retrieves a fresh set of credentials for use when
        uploading a new set of game build files to Amazon GameLift Servers's Amazon S3. This is done as part of the
        build creation process; see CreateBuild. To request new credentials, specify the build ID as returned with an
        initial CreateBuild request. If successful, a new set of credentials are returned, along with the S3 storage
        location associated with the build ID. Learn more Create a Build with Files in S3 All APIs by task

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.request_upload_credentials2(x_amz_target, request_options=request_options)
        )

    async def resolve_alias2(
        self, x_amz_target: XAmzTargetResolveAliasOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This API works with the following fleet types: EC2, Anywhere, Container Attempts to retrieve a fleet ID that
        is associated with an alias. Specify a unique alias identifier. If the alias has a SIMPLE routing strategy,
        Amazon GameLift Servers returns a fleet ID. If the alias has a TERMINAL routing strategy, the result is a
        TerminalRoutingStrategyException. Related actions All APIs by task

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException;
                TerminalRoutingStrategyException; UnauthorizedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.resolve_alias2(x_amz_target, request_options=request_options))

    async def resume_game_server_group2(
        self,
        x_amz_target: XAmzTargetResumeGameServerGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: EC2 (FleetIQ) Reinstates activity on a game server group after
        it has been suspended. A game server group might be suspended by the SuspendGameServerGroup operation, or it
        might be suspended involuntarily due to a configuration problem. In the second case, you can manually resume
        activity on the group once the configuration problem has been resolved. Refer to the game server group status
        and status reason for more information on why group activity is suspended. To resume activity, specify a game
        server group ARN and the type of activity to be resumed. If successful, a GameServerGroup object is returned
        showing that the resumed activity is no longer listed in SuspendedActions. Learn more Amazon GameLift Servers
        FleetIQ Guide

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.resume_game_server_group2(x_amz_target, request_options=request_options)
        )

    async def revoke_stream_url(
        self,
        identifier: str,
        stream_url_identifier: str,
        *,
        body: StreamgroupsStreamurlsRevokeRequest | StreamgroupsStreamurlsRevokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Revokes a stream URL so that it can no longer start new stream sessions. By default, stream sessions that are
        already running continue until they end on their own. To also end running sessions, set RevocationMode to
        REVOKE_AND_TERMINATE_SESSIONS. Revoking a stream URL is permanent. The status of the stream URL changes to
        REVOKED.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                This is the stream group that owns the stream URL.
            stream_url_identifier: The unique identifier of the stream URL to revoke. Specify a stream URL ID or Amazon
                Resource Name (ARN). Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamurl/sg-1AB2C3De4/su-1AB2C3De4. Example ID:
                su-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.revoke_stream_url(
                identifier, stream_url_identifier, body=body, request_options=request_options
            ),
        )

    async def suspend_game_server_group2(
        self,
        x_amz_target: XAmzTargetSuspendGameServerGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: EC2 (FleetIQ) Temporarily stops activity on a game server
        group without terminating instances or the game server group. You can restart activity by calling
        ResumeGameServerGroup. You can suspend the following activity: Instance type replacement - This activity
        evaluates the current game hosting viability of all Spot instance types that are defined for the game server
        group. It updates the Auto Scaling group to remove nonviable Spot Instance types, which have a higher chance of
        game server interruptions. It then balances capacity across the remaining viable Spot Instance types. When this
        activity is suspended, the Auto Scaling group continues with its current balance, regardless of viability.
        Instance protection, utilization metrics, and capacity scaling activities continue to be active. To suspend
        activity, specify a game server group ARN and the type of activity to be suspended. If successful, a
        GameServerGroup object is returned showing that the activity is listed in SuspendedActions. Learn more Amazon
        GameLift Servers FleetIQ Guide

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.suspend_game_server_group2(x_amz_target, request_options=request_options)
        )

    async def terminate_game_session(
        self,
        x_amz_target: XAmzTargetTerminateGameSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: EC2, Anywhere, Container Ends a game session that's currently
        in progress. Use this action to terminate any game session that isn't in ERROR status. Terminating a game
        session is the most efficient way to free up a server process when it's hosting a game session that's in a bad
        state or not ending properly. You can use this action to terminate a game session that's being hosted on any
        type of Amazon GameLift Servers fleet compute, including computes for managed EC2, managed container, and
        Anywhere fleets. The game server must be integrated with Amazon GameLift Servers server SDK 5.x or greater.
        Request options Request termination for a single game session. Provide the game session ID and the termination
        mode. There are two potential methods for terminating a game session: Initiate a graceful termination using the
        normal game session shutdown sequence. With this mode, the Amazon GameLift Servers service prompts the server
        process that's hosting the game session by calling the server SDK callback method OnProcessTerminate(). The
        callback implementation is part of the custom game server code. It might involve a variety of actions to grace

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidGameSessionStatusException; InvalidRequestException;
                NotFoundException; NotReadyException; UnauthorizedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.terminate_game_session(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_stream_group_locations(
        self,
        identifier: str,
        *,
        body: StreamgroupsLocationsRequest | StreamgroupsLocationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AddStreamGroupLocationsOutput, AddStreamGroupLocationsErrorBody]:
        """Add locations that can host stream sessions. To add a location, the stream group must be in ACTIVE status.
        You configure locations and their corresponding capacity for each stream group. Creating a stream group in a
        location that's nearest to your end users can help minimize latency and improve quality. This operation
        provisions stream capacity at the specified locations. By default, all locations have 1 or 2 capacity, depending
        on the stream class option: 2 for 'High' and 1 for 'Ultra' and 'Win2022'. This operation also copies the content
        files of all associated applications to an internal S3 bucket at each location. This allows Amazon GameLift
        Streams to host performant stream sessions.

        Args:
            identifier: A stream group to add the specified locations to. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups/{Identifier}/locations"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsLocationsRequest | StreamgroupsLocationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=json_decoder[AddStreamGroupLocationsOutput],
            error_mapper=add_stream_group_locations_error_mapper,
            request_options=request_options,
        )

    def associate_applications(
        self,
        identifier: str,
        *,
        body: StreamgroupsAssociationsRequest | StreamgroupsAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateApplicationsOutput, AssociateApplicationsErrorBody]:
        """When you associate, or link, an application with a stream group, then Amazon GameLift Streams can launch the
        application using the stream group's allocated compute resources. The stream group must be in ACTIVE status. You
        can reverse this action by using DisassociateApplications. If a stream group does not already have a linked
        application, Amazon GameLift Streams will automatically assign the first application provided in
        ApplicationIdentifiers as the default.

        Args:
            identifier: A stream group to associate to the applications. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups/{Identifier}/associations"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsAssociationsRequest | StreamgroupsAssociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=json_decoder[AssociateApplicationsOutput],
            error_mapper=associate_applications_error_mapper,
            request_options=request_options,
        )

    def claim_game_server2(
        self, x_amz_target: XAmzTargetClaimGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ClaimGameServer2ErrorBody]:
        """This API works with the following fleet types: EC2 (FleetIQ) Locates an available game server and temporarily
        reserves it to host gameplay and players. This operation is called from a game client or client service (such as
        a matchmaker) to request hosting resources for a new game session. In response, Amazon GameLift Servers FleetIQ
        locates an available game server, places it in CLAIMED status for 60 seconds, and returns connection information
        that players can use to connect to the game server. To claim a game server, identify a game server group. You
        can also specify a game server ID, although this approach bypasses Amazon GameLift Servers FleetIQ placement
        optimization. Optionally, include game data to pass to the game server at the start of a game session, such as a
        game map or player information. Add filter options to further restrict how a game server is chosen, such as only
        allowing game servers on ACTIVE instances to be claimed. When a game server is successfully claimed, connection
        information is returned. A claimed game server's utilization status remains AVAILABLE while the claim status is
        set to CLAIMED for up to 60 seconds. This time period gives the game server time to

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ClaimGameServer"),
            headers=[
                param[XAmzTargetClaimGameServerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=claim_game_server2_error_mapper,
            request_options=request_options,
        )

    def create_stream_session_admin_shell(
        self, identifier: str, stream_session_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CreateStreamSessionAdminShellOutput, CreateStreamSessionAdminShellErrorBody]:
        """Creates an administrative terminal session with full access to the live runtime environment of the Amazon
        GameLift Streams stream session. Use the returned credentials (SessionId, StreamUrl and TokenValue) with the
        Amazon Web Services Systems Manager Session Manager plugin for the CLI to access the terminal session. The
        stream session must be in one of the following statuses: ACTIVE, CONNECTED, PENDING_CLIENT_RECONNECTION, or
        RECONNECTING. The StreamUrl is valid for 60 seconds. After it expires, call this operation again to get a new
        URL. The returned credentials grant full access to the live runtime environment of the Amazon GameLift Streams
        stream session. The operator who connects to the terminal session has the same level of access that your Amazon
        GameLift Streams applications have, including potentially user input, screen images, and application data files.
        Grant permissions to call this operation only to trusted IAM identities that require live runtime environment
        access.

        Args:
            identifier: The stream group that runs this stream session. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            stream_session_identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}/access"
            ),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamSessionIdentifier", stream_session_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=json_decoder[CreateStreamSessionAdminShellOutput],
            error_mapper=create_stream_session_admin_shell_error_mapper,
            request_options=request_options,
        )

    def create_stream_session_connection(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        body: (
            StreamgroupsStreamsessionsConnectionsRequest | StreamgroupsStreamsessionsConnectionsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamSessionConnectionOutput, CreateStreamSessionConnectionErrorBody]:
        """Enables clients to reconnect to a stream session while preserving all session state and data in the
        disconnected session. This reconnection process can be initiated when a stream session is in either
        PENDING_CLIENT_RECONNECTION or ACTIVE status. The process works as follows: Initial disconnect: When a client
        disconnects or loses connection, the stream session transitions from CONNECTED to PENDING_CLIENT_RECONNECTION
        Reconnection time window: Clients have ConnectionTimeoutSeconds (defined in StartStreamSession) to reconnect
        before session termination Your backend server must call CreateStreamSessionConnection to initiate reconnection
        Session transitions to RECONNECTING status Reconnection completion: On successful CreateStreamSessionConnection,
        session status changes to ACTIVE Provide the new connection information to the requesting client Client must
        establish connection within ConnectionTimeoutSeconds Session terminates automatically if client fails to connect
        in time For more information about the stream session lifecycle, see Stream sessions in the Amazon GameLift
        Streams Developer Guide. To begin re-connecting to an existing stream session, specify the stream group ID and
        strea

        Args:
            identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                The stream group that you want to run this stream session with. The stream group must be in ACTIVE
                status.
            stream_session_identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567. The stream session must be in PENDING_CLIENT_RECONNECTION or ACTIVE status.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}/connections"
            ),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamSessionIdentifier", stream_session_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                StreamgroupsStreamsessionsConnectionsRequest | StreamgroupsStreamsessionsConnectionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=json_decoder[CreateStreamSessionConnectionOutput],
            error_mapper=create_stream_session_connection_error_mapper,
            request_options=request_options,
        )

    def describe_container_group_port_mappings(
        self,
        x_amz_target: XAmzTargetDescribeContainerGroupPortMappingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContainerGroupPortMappingsErrorBody]:
        """This API works with the following fleet types: Container Retrieves the port mappings for a container group
        running on a container fleet. Port mappings show how container ports are mapped to connection ports on the fleet
        instance. Use this operation to find the connection port for a specific container on a fleet instance. Request
        options Get port mappings for a game server container group. Provide the fleet ID, set ContainerGroupType to
        GAME_SERVER, and specify the ComputeName for the game server container group. Get port mappings for a
        per-instance container group. Provide the fleet ID, set ContainerGroupType to PER_INSTANCE, and specify the
        InstanceId for the instance. Optionally filter results to a single container by providing a ContainerName.
        Results This operation returns the fleet ID, fleet ARN, location, container group definition ARN, container
        group type, compute name (for game server container groups), instance ID, and a list of
        ContainerGroupPortMapping objects. Each object contains the container name, runtime ID, and a list of port
        mappings that show how container ports map to connection ports on the instance. Learn more Connect to containers
        Create a container group de

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContainerGroupPortMappings"),
            headers=[
                param[XAmzTargetDescribeContainerGroupPortMappingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_container_group_port_mappings_error_mapper,
            request_options=request_options,
        )

    def describe_fleet_deployment(
        self,
        x_amz_target: XAmzTargetDescribeFleetDeploymentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFleetDeploymentErrorBody]:
        """This API works with the following fleet types: Container Retrieves information about a managed container
        fleet deployment. Request options Get information about the latest deployment for a specific fleet. Provide the
        fleet ID or ARN. Get information about a specific deployment. Provide the fleet ID or ARN and the deployment ID.
        Results If successful, a FleetDeployment object is returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFleetDeployment"),
            headers=[
                param[XAmzTargetDescribeFleetDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_fleet_deployment_error_mapper,
            request_options=request_options,
        )

    def disassociate_applications(
        self,
        identifier: str,
        *,
        body: StreamgroupsDisassociationsRequest | StreamgroupsDisassociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateApplicationsOutput, DisassociateApplicationsErrorBody]:
        """When you disassociate, or unlink, an application from a stream group, you can no longer stream this
        application by using that stream group's allocated compute resources. Any streams in process will continue until
        they terminate, which helps avoid interrupting an end-user's stream. Amazon GameLift Streams will not initiate
        new streams in the stream group using the disassociated application. The disassociate action does not affect the
        stream capacity of a stream group. To disassociate an application, the stream group must be in ACTIVE status. If
        you disassociate the default application, Amazon GameLift Streams will automatically choose a new default
        application from the remaining associated applications. To change which application is the default application,
        call UpdateStreamGroup and specify a new DefaultApplicationIdentifier.

        Args:
            identifier: A stream group to disassociate these applications from. This value is an Amazon Resource Name
                (ARN) or ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups/{Identifier}/disassociations"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsDisassociationsRequest | StreamgroupsDisassociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=json_decoder[DisassociateApplicationsOutput],
            error_mapper=disassociate_applications_error_mapper,
            request_options=request_options,
        )

    def export_stream_session_files(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        body: (
            StreamgroupsStreamsessionsExportfilesRequest | StreamgroupsStreamsessionsExportfilesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ExportStreamSessionFilesErrorBody]:
        """Export the files that your application modifies or generates in a stream session, which can help you debug or
        verify your application. When your application runs, it generates output files such as logs, diagnostic
        information, crash dumps, save files, user data, screenshots, and so on. The files can be defined by the engine
        or frameworks that your application uses, or information that you've programmed your application to output. You
        can only call this action on a stream session that is in progress, specifically in one of the following statuses
        ACTIVE, CONNECTED, PENDING_CLIENT_RECONNECTION, and RECONNECTING. You must provide an Amazon Simple Storage
        Service (Amazon S3) bucket to store the files in. When the session ends, Amazon GameLift Streams produces a
        compressed folder that contains all of the files and directories that were modified or created by the
        application during the stream session. AWS uses your security credentials to authenticate and authorize access
        to your Amazon S3 bucket. Amazon GameLift Streams collects the following generated and modified files. Find them
        in the corresponding folders in the .zip archive. application/: The folder where your application or game i

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            stream_session_identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary(
                "/streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}/exportfiles"
            ),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamSessionIdentifier", stream_session_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                StreamgroupsStreamsessionsExportfilesRequest | StreamgroupsStreamsessionsExportfilesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=export_stream_session_files_error_mapper,
            request_options=request_options,
        )

    def get_player_connection_details(
        self,
        x_amz_target: XAmzTargetGetPlayerConnectionDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPlayerConnectionDetailsErrorBody]:
        """This API works with the following fleet types: EC2 (server SDK 5.x or later), Container Retrieves connection
        details for game clients to connect to game sessions. Player gateway benefits: DDoS protection with negligible
        impact to latency. To enable player gateway on your fleet, set PlayerGatewayMode to ENABLED or REQUIRED when
        calling CreateFleet or CreateContainerFleet. How to use: After creating a game session and adding players, call
        this operation with the game session ID and player IDs. When player gateway is enabled, the response includes
        connection endpoints and player gateway tokens that your game clients can use to connect to the game session
        through player gateway. To learn more about player gateway integration, see DDoS protection with Amazon GameLift
        Servers player gateway. When player gateway is disabled or in locations where player gateway is not supported,
        this operation returns game server connection information without player gateway tokens, so that your game
        clients directly connect to the game server endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPlayerConnectionDetails"),
            headers=[
                param[XAmzTargetGetPlayerConnectionDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_player_connection_details_error_mapper,
            request_options=request_options,
        )

    def list_application_shader_caches(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListApplicationShaderCachesOutput, ListApplicationShaderCachesErrorBody]:
        """Lists the shader caches associated with an Amazon GameLift Streams application. Each shader cache entry
        includes its status, associated stream groups, and size in bytes. Returns shader caches associated with the
        specified Amazon GameLift Streams application in all statuses.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/applications/{Identifier}/shadercaches"),
            path_params=[param[str]("Identifier", identifier)],
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=json_decoder[ListApplicationShaderCachesOutput],
            error_mapper=list_application_shader_caches_error_mapper,
            request_options=request_options,
        )

    def list_container_group_definition_versions(
        self,
        x_amz_target: XAmzTargetListContainerGroupDefinitionVersionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContainerGroupDefinitionVersionsErrorBody]:
        """This API works with the following fleet types: Container Retrieves all versions of a container group
        definition. Use the pagination parameters to retrieve results in a set of sequential pages. Request options: Get
        all versions of a specified container group definition. Specify the container group definition name or ARN
        value. (If the ARN value has a version number, it's ignored.) Results: If successful, this operation returns the
        complete properties of a set of container group definition versions that match the request. This operation
        returns the list of container group definitions in descending version order (latest first). Learn more Manage a
        container group definition

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContainerGroupDefinitionVersions"),
            headers=[
                param[XAmzTargetListContainerGroupDefinitionVersionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_container_group_definition_versions_error_mapper,
            request_options=request_options,
        )

    def list_fleet_deployments(
        self, x_amz_target: XAmzTargetListFleetDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFleetDeploymentsErrorBody]:
        """This API works with the following fleet types: Container Retrieves a collection of container fleet
        deployments in an Amazon Web Services Region. Use the pagination parameters to retrieve results as a set of
        sequential pages. Request options Get a list of all deployments. Call this operation without specifying a fleet
        ID. Get a list of all deployments for a fleet. Specify the container fleet ID or ARN value. Results If
        successful, this operation returns a list of deployments that match the request parameters. A NextToken value is
        also returned if there are more result pages to retrieve. Deployments are returned starting with the latest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFleetDeployments"),
            headers=[
                param[XAmzTargetListFleetDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_fleet_deployments_error_mapper,
            request_options=request_options,
        )

    def remove_stream_group_locations(
        self, identifier: str, locations: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, RemoveStreamGroupLocationsErrorBody]:
        """Removes a set of remote locations from this stream group. To remove a location, the stream group must be in
        ACTIVE status. When you remove a location, Amazon GameLift Streams releases allocated compute resources in that
        location. Stream sessions can no longer start from removed locations in a stream group. Amazon GameLift Streams
        also deletes the content files of all associated applications that were in Amazon GameLift Streams's internal
        Amazon S3 bucket at this location. You cannot remove the Amazon Web Services Region location where you initially
        created this stream group, known as the primary location. However, you can set the stream capacity to zero to
        avoid incurring costs for allocated compute resources in that location.

        Args:
            identifier: A stream group to remove the specified locations from. This value is an Amazon Resource Name
                (ARN) or ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            locations: A set of locations to remove this stream group. For example, us-east-1. For a complete list of
                locations that Amazon GameLift Streams supports, refer to Regions, quotas, and limitations in the Amazon
                GameLift Streams Developer Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/streamgroups/{Identifier}/locations"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[param[list[str]]("locations", locations)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=json_decoder[str],
            error_mapper=remove_stream_group_locations_error_mapper,
            request_options=request_options,
        )

    def request_upload_credentials2(
        self,
        x_amz_target: XAmzTargetRequestUploadCredentialsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RequestUploadCredentials2ErrorBody]:
        """This API works with the following fleet types: EC2 Retrieves a fresh set of credentials for use when
        uploading a new set of game build files to Amazon GameLift Servers's Amazon S3. This is done as part of the
        build creation process; see CreateBuild. To request new credentials, specify the build ID as returned with an
        initial CreateBuild request. If successful, a new set of credentials are returned, along with the S3 storage
        location associated with the build ID. Learn more Create a Build with Files in S3 All APIs by task

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RequestUploadCredentials"),
            headers=[
                param[XAmzTargetRequestUploadCredentialsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=request_upload_credentials2_error_mapper,
            request_options=request_options,
        )

    def resolve_alias2(
        self, x_amz_target: XAmzTargetResolveAliasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ResolveAlias2ErrorBody]:
        """This API works with the following fleet types: EC2, Anywhere, Container Attempts to retrieve a fleet ID that
        is associated with an alias. Specify a unique alias identifier. If the alias has a SIMPLE routing strategy,
        Amazon GameLift Servers returns a fleet ID. If the alias has a TERMINAL routing strategy, the result is a
        TerminalRoutingStrategyException. Related actions All APIs by task

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ResolveAlias"),
            headers=[
                param[XAmzTargetResolveAliasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=resolve_alias2_error_mapper,
            request_options=request_options,
        )

    def resume_game_server_group2(
        self, x_amz_target: XAmzTargetResumeGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ResumeGameServerGroup2ErrorBody]:
        """This API works with the following fleet types: EC2 (FleetIQ) Reinstates activity on a game server group after
        it has been suspended. A game server group might be suspended by the SuspendGameServerGroup operation, or it
        might be suspended involuntarily due to a configuration problem. In the second case, you can manually resume
        activity on the group once the configuration problem has been resolved. Refer to the game server group status
        and status reason for more information on why group activity is suspended. To resume activity, specify a game
        server group ARN and the type of activity to be resumed. If successful, a GameServerGroup object is returned
        showing that the resumed activity is no longer listed in SuspendedActions. Learn more Amazon GameLift Servers
        FleetIQ Guide

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ResumeGameServerGroup"),
            headers=[
                param[XAmzTargetResumeGameServerGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=resume_game_server_group2_error_mapper,
            request_options=request_options,
        )

    def revoke_stream_url(
        self,
        identifier: str,
        stream_url_identifier: str,
        *,
        body: StreamgroupsStreamurlsRevokeRequest | StreamgroupsStreamurlsRevokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RevokeStreamUrlErrorBody]:
        """Revokes a stream URL so that it can no longer start new stream sessions. By default, stream sessions that are
        already running continue until they end on their own. To also end running sessions, set RevocationMode to
        REVOKE_AND_TERMINATE_SESSIONS. Revoking a stream URL is permanent. The status of the stream URL changes to
        REVOKED.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                This is the stream group that owns the stream URL.
            stream_url_identifier: The unique identifier of the stream URL to revoke. Specify a stream URL ID or Amazon
                Resource Name (ARN). Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamurl/sg-1AB2C3De4/su-1AB2C3De4. Example ID:
                su-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamurls/{StreamUrlIdentifier}/revoke"),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamUrlIdentifier", stream_url_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsStreamurlsRevokeRequest | StreamgroupsStreamurlsRevokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=json_decoder[str],
            error_mapper=revoke_stream_url_error_mapper,
            request_options=request_options,
        )

    def suspend_game_server_group2(
        self,
        x_amz_target: XAmzTargetSuspendGameServerGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SuspendGameServerGroup2ErrorBody]:
        """This API works with the following fleet types: EC2 (FleetIQ) Temporarily stops activity on a game server
        group without terminating instances or the game server group. You can restart activity by calling
        ResumeGameServerGroup. You can suspend the following activity: Instance type replacement - This activity
        evaluates the current game hosting viability of all Spot instance types that are defined for the game server
        group. It updates the Auto Scaling group to remove nonviable Spot Instance types, which have a higher chance of
        game server interruptions. It then balances capacity across the remaining viable Spot Instance types. When this
        activity is suspended, the Auto Scaling group continues with its current balance, regardless of viability.
        Instance protection, utilization metrics, and capacity scaling activities continue to be active. To suspend
        activity, specify a game server group ARN and the type of activity to be suspended. If successful, a
        GameServerGroup object is returned showing that the activity is listed in SuspendedActions. Learn more Amazon
        GameLift Servers FleetIQ Guide

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SuspendGameServerGroup"),
            headers=[
                param[XAmzTargetSuspendGameServerGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=suspend_game_server_group2_error_mapper,
            request_options=request_options,
        )

    def terminate_game_session(
        self, x_amz_target: XAmzTargetTerminateGameSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TerminateGameSessionErrorBody]:
        """This API works with the following fleet types: EC2, Anywhere, Container Ends a game session that's currently
        in progress. Use this action to terminate any game session that isn't in ERROR status. Terminating a game
        session is the most efficient way to free up a server process when it's hosting a game session that's in a bad
        state or not ending properly. You can use this action to terminate a game session that's being hosted on any
        type of Amazon GameLift Servers fleet compute, including computes for managed EC2, managed container, and
        Anywhere fleets. The game server must be integrated with Amazon GameLift Servers server SDK 5.x or greater.
        Request options Request termination for a single game session. Provide the game session ID and the termination
        mode. There are two potential methods for terminating a game session: Initiate a graceful termination using the
        normal game session shutdown sequence. With this mode, the Amazon GameLift Servers service prompts the server
        process that's hosting the game session by calling the server SDK callback method OnProcessTerminate(). The
        callback implementation is part of the custom game server code. It might involve a variety of actions to grace

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TerminateGameSession"),
            headers=[
                param[XAmzTargetTerminateGameSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=terminate_game_session_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_stream_group_locations(
        self,
        identifier: str,
        *,
        body: StreamgroupsLocationsRequest | StreamgroupsLocationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AddStreamGroupLocationsOutput, AddStreamGroupLocationsErrorBody]:
        """Add locations that can host stream sessions. To add a location, the stream group must be in ACTIVE status.
        You configure locations and their corresponding capacity for each stream group. Creating a stream group in a
        location that's nearest to your end users can help minimize latency and improve quality. This operation
        provisions stream capacity at the specified locations. By default, all locations have 1 or 2 capacity, depending
        on the stream class option: 2 for 'High' and 1 for 'Ultra' and 'Win2022'. This operation also copies the content
        files of all associated applications to an internal S3 bucket at each location. This allows Amazon GameLift
        Streams to host performant stream sessions.

        Args:
            identifier: A stream group to add the specified locations to. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups/{Identifier}/locations"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsLocationsRequest | StreamgroupsLocationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=async_json_decoder[AddStreamGroupLocationsOutput],
            error_mapper=add_stream_group_locations_error_mapper,
            request_options=request_options,
        )

    async def associate_applications(
        self,
        identifier: str,
        *,
        body: StreamgroupsAssociationsRequest | StreamgroupsAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateApplicationsOutput, AssociateApplicationsErrorBody]:
        """When you associate, or link, an application with a stream group, then Amazon GameLift Streams can launch the
        application using the stream group's allocated compute resources. The stream group must be in ACTIVE status. You
        can reverse this action by using DisassociateApplications. If a stream group does not already have a linked
        application, Amazon GameLift Streams will automatically assign the first application provided in
        ApplicationIdentifiers as the default.

        Args:
            identifier: A stream group to associate to the applications. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups/{Identifier}/associations"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsAssociationsRequest | StreamgroupsAssociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=async_json_decoder[AssociateApplicationsOutput],
            error_mapper=associate_applications_error_mapper,
            request_options=request_options,
        )

    async def claim_game_server2(
        self, x_amz_target: XAmzTargetClaimGameServerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ClaimGameServer2ErrorBody]:
        """This API works with the following fleet types: EC2 (FleetIQ) Locates an available game server and temporarily
        reserves it to host gameplay and players. This operation is called from a game client or client service (such as
        a matchmaker) to request hosting resources for a new game session. In response, Amazon GameLift Servers FleetIQ
        locates an available game server, places it in CLAIMED status for 60 seconds, and returns connection information
        that players can use to connect to the game server. To claim a game server, identify a game server group. You
        can also specify a game server ID, although this approach bypasses Amazon GameLift Servers FleetIQ placement
        optimization. Optionally, include game data to pass to the game server at the start of a game session, such as a
        game map or player information. Add filter options to further restrict how a game server is chosen, such as only
        allowing game servers on ACTIVE instances to be claimed. When a game server is successfully claimed, connection
        information is returned. A claimed game server's utilization status remains AVAILABLE while the claim status is
        set to CLAIMED for up to 60 seconds. This time period gives the game server time to

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ClaimGameServer"),
            headers=[
                param[XAmzTargetClaimGameServerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=claim_game_server2_error_mapper,
            request_options=request_options,
        )

    async def create_stream_session_admin_shell(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamSessionAdminShellOutput, CreateStreamSessionAdminShellErrorBody]:
        """Creates an administrative terminal session with full access to the live runtime environment of the Amazon
        GameLift Streams stream session. Use the returned credentials (SessionId, StreamUrl and TokenValue) with the
        Amazon Web Services Systems Manager Session Manager plugin for the CLI to access the terminal session. The
        stream session must be in one of the following statuses: ACTIVE, CONNECTED, PENDING_CLIENT_RECONNECTION, or
        RECONNECTING. The StreamUrl is valid for 60 seconds. After it expires, call this operation again to get a new
        URL. The returned credentials grant full access to the live runtime environment of the Amazon GameLift Streams
        stream session. The operator who connects to the terminal session has the same level of access that your Amazon
        GameLift Streams applications have, including potentially user input, screen images, and application data files.
        Grant permissions to call this operation only to trusted IAM identities that require live runtime environment
        access.

        Args:
            identifier: The stream group that runs this stream session. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            stream_session_identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}/access"
            ),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamSessionIdentifier", stream_session_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=async_json_decoder[CreateStreamSessionAdminShellOutput],
            error_mapper=create_stream_session_admin_shell_error_mapper,
            request_options=request_options,
        )

    async def create_stream_session_connection(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        body: (
            StreamgroupsStreamsessionsConnectionsRequest | StreamgroupsStreamsessionsConnectionsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamSessionConnectionOutput, CreateStreamSessionConnectionErrorBody]:
        """Enables clients to reconnect to a stream session while preserving all session state and data in the
        disconnected session. This reconnection process can be initiated when a stream session is in either
        PENDING_CLIENT_RECONNECTION or ACTIVE status. The process works as follows: Initial disconnect: When a client
        disconnects or loses connection, the stream session transitions from CONNECTED to PENDING_CLIENT_RECONNECTION
        Reconnection time window: Clients have ConnectionTimeoutSeconds (defined in StartStreamSession) to reconnect
        before session termination Your backend server must call CreateStreamSessionConnection to initiate reconnection
        Session transitions to RECONNECTING status Reconnection completion: On successful CreateStreamSessionConnection,
        session status changes to ACTIVE Provide the new connection information to the requesting client Client must
        establish connection within ConnectionTimeoutSeconds Session terminates automatically if client fails to connect
        in time For more information about the stream session lifecycle, see Stream sessions in the Amazon GameLift
        Streams Developer Guide. To begin re-connecting to an existing stream session, specify the stream group ID and
        strea

        Args:
            identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                The stream group that you want to run this stream session with. The stream group must be in ACTIVE
                status.
            stream_session_identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567. The stream session must be in PENDING_CLIENT_RECONNECTION or ACTIVE status.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}/connections"
            ),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamSessionIdentifier", stream_session_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                StreamgroupsStreamsessionsConnectionsRequest | StreamgroupsStreamsessionsConnectionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=async_json_decoder[CreateStreamSessionConnectionOutput],
            error_mapper=create_stream_session_connection_error_mapper,
            request_options=request_options,
        )

    async def describe_container_group_port_mappings(
        self,
        x_amz_target: XAmzTargetDescribeContainerGroupPortMappingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContainerGroupPortMappingsErrorBody]:
        """This API works with the following fleet types: Container Retrieves the port mappings for a container group
        running on a container fleet. Port mappings show how container ports are mapped to connection ports on the fleet
        instance. Use this operation to find the connection port for a specific container on a fleet instance. Request
        options Get port mappings for a game server container group. Provide the fleet ID, set ContainerGroupType to
        GAME_SERVER, and specify the ComputeName for the game server container group. Get port mappings for a
        per-instance container group. Provide the fleet ID, set ContainerGroupType to PER_INSTANCE, and specify the
        InstanceId for the instance. Optionally filter results to a single container by providing a ContainerName.
        Results This operation returns the fleet ID, fleet ARN, location, container group definition ARN, container
        group type, compute name (for game server container groups), instance ID, and a list of
        ContainerGroupPortMapping objects. Each object contains the container name, runtime ID, and a list of port
        mappings that show how container ports map to connection ports on the instance. Learn more Connect to containers
        Create a container group de

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContainerGroupPortMappings"),
            headers=[
                param[XAmzTargetDescribeContainerGroupPortMappingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_container_group_port_mappings_error_mapper,
            request_options=request_options,
        )

    async def describe_fleet_deployment(
        self,
        x_amz_target: XAmzTargetDescribeFleetDeploymentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFleetDeploymentErrorBody]:
        """This API works with the following fleet types: Container Retrieves information about a managed container
        fleet deployment. Request options Get information about the latest deployment for a specific fleet. Provide the
        fleet ID or ARN. Get information about a specific deployment. Provide the fleet ID or ARN and the deployment ID.
        Results If successful, a FleetDeployment object is returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFleetDeployment"),
            headers=[
                param[XAmzTargetDescribeFleetDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_fleet_deployment_error_mapper,
            request_options=request_options,
        )

    async def disassociate_applications(
        self,
        identifier: str,
        *,
        body: StreamgroupsDisassociationsRequest | StreamgroupsDisassociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateApplicationsOutput, DisassociateApplicationsErrorBody]:
        """When you disassociate, or unlink, an application from a stream group, you can no longer stream this
        application by using that stream group's allocated compute resources. Any streams in process will continue until
        they terminate, which helps avoid interrupting an end-user's stream. Amazon GameLift Streams will not initiate
        new streams in the stream group using the disassociated application. The disassociate action does not affect the
        stream capacity of a stream group. To disassociate an application, the stream group must be in ACTIVE status. If
        you disassociate the default application, Amazon GameLift Streams will automatically choose a new default
        application from the remaining associated applications. To change which application is the default application,
        call UpdateStreamGroup and specify a new DefaultApplicationIdentifier.

        Args:
            identifier: A stream group to disassociate these applications from. This value is an Amazon Resource Name
                (ARN) or ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups/{Identifier}/disassociations"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsDisassociationsRequest | StreamgroupsDisassociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=async_json_decoder[DisassociateApplicationsOutput],
            error_mapper=disassociate_applications_error_mapper,
            request_options=request_options,
        )

    async def export_stream_session_files(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        body: (
            StreamgroupsStreamsessionsExportfilesRequest | StreamgroupsStreamsessionsExportfilesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ExportStreamSessionFilesErrorBody]:
        """Export the files that your application modifies or generates in a stream session, which can help you debug or
        verify your application. When your application runs, it generates output files such as logs, diagnostic
        information, crash dumps, save files, user data, screenshots, and so on. The files can be defined by the engine
        or frameworks that your application uses, or information that you've programmed your application to output. You
        can only call this action on a stream session that is in progress, specifically in one of the following statuses
        ACTIVE, CONNECTED, PENDING_CLIENT_RECONNECTION, and RECONNECTING. You must provide an Amazon Simple Storage
        Service (Amazon S3) bucket to store the files in. When the session ends, Amazon GameLift Streams produces a
        compressed folder that contains all of the files and directories that were modified or created by the
        application during the stream session. AWS uses your security credentials to authenticate and authorize access
        to your Amazon S3 bucket. Amazon GameLift Streams collects the following generated and modified files. Find them
        in the corresponding folders in the .zip archive. application/: The folder where your application or game i

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            stream_session_identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary(
                "/streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}/exportfiles"
            ),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamSessionIdentifier", stream_session_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                StreamgroupsStreamsessionsExportfilesRequest | StreamgroupsStreamsessionsExportfilesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=export_stream_session_files_error_mapper,
            request_options=request_options,
        )

    async def get_player_connection_details(
        self,
        x_amz_target: XAmzTargetGetPlayerConnectionDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPlayerConnectionDetailsErrorBody]:
        """This API works with the following fleet types: EC2 (server SDK 5.x or later), Container Retrieves connection
        details for game clients to connect to game sessions. Player gateway benefits: DDoS protection with negligible
        impact to latency. To enable player gateway on your fleet, set PlayerGatewayMode to ENABLED or REQUIRED when
        calling CreateFleet or CreateContainerFleet. How to use: After creating a game session and adding players, call
        this operation with the game session ID and player IDs. When player gateway is enabled, the response includes
        connection endpoints and player gateway tokens that your game clients can use to connect to the game session
        through player gateway. To learn more about player gateway integration, see DDoS protection with Amazon GameLift
        Servers player gateway. When player gateway is disabled or in locations where player gateway is not supported,
        this operation returns game server connection information without player gateway tokens, so that your game
        clients directly connect to the game server endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPlayerConnectionDetails"),
            headers=[
                param[XAmzTargetGetPlayerConnectionDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_player_connection_details_error_mapper,
            request_options=request_options,
        )

    async def list_application_shader_caches(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListApplicationShaderCachesOutput, ListApplicationShaderCachesErrorBody]:
        """Lists the shader caches associated with an Amazon GameLift Streams application. Each shader cache entry
        includes its status, associated stream groups, and size in bytes. Returns shader caches associated with the
        specified Amazon GameLift Streams application in all statuses.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/applications/{Identifier}/shadercaches"),
            path_params=[param[str]("Identifier", identifier)],
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=async_json_decoder[ListApplicationShaderCachesOutput],
            error_mapper=list_application_shader_caches_error_mapper,
            request_options=request_options,
        )

    async def list_container_group_definition_versions(
        self,
        x_amz_target: XAmzTargetListContainerGroupDefinitionVersionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContainerGroupDefinitionVersionsErrorBody]:
        """This API works with the following fleet types: Container Retrieves all versions of a container group
        definition. Use the pagination parameters to retrieve results in a set of sequential pages. Request options: Get
        all versions of a specified container group definition. Specify the container group definition name or ARN
        value. (If the ARN value has a version number, it's ignored.) Results: If successful, this operation returns the
        complete properties of a set of container group definition versions that match the request. This operation
        returns the list of container group definitions in descending version order (latest first). Learn more Manage a
        container group definition

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContainerGroupDefinitionVersions"),
            headers=[
                param[XAmzTargetListContainerGroupDefinitionVersionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_container_group_definition_versions_error_mapper,
            request_options=request_options,
        )

    async def list_fleet_deployments(
        self,
        x_amz_target: XAmzTargetListFleetDeploymentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFleetDeploymentsErrorBody]:
        """This API works with the following fleet types: Container Retrieves a collection of container fleet
        deployments in an Amazon Web Services Region. Use the pagination parameters to retrieve results as a set of
        sequential pages. Request options Get a list of all deployments. Call this operation without specifying a fleet
        ID. Get a list of all deployments for a fleet. Specify the container fleet ID or ARN value. Results If
        successful, this operation returns a list of deployments that match the request parameters. A NextToken value is
        also returned if there are more result pages to retrieve. Deployments are returned starting with the latest.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFleetDeployments"),
            headers=[
                param[XAmzTargetListFleetDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_fleet_deployments_error_mapper,
            request_options=request_options,
        )

    async def remove_stream_group_locations(
        self, identifier: str, locations: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, RemoveStreamGroupLocationsErrorBody]:
        """Removes a set of remote locations from this stream group. To remove a location, the stream group must be in
        ACTIVE status. When you remove a location, Amazon GameLift Streams releases allocated compute resources in that
        location. Stream sessions can no longer start from removed locations in a stream group. Amazon GameLift Streams
        also deletes the content files of all associated applications that were in Amazon GameLift Streams's internal
        Amazon S3 bucket at this location. You cannot remove the Amazon Web Services Region location where you initially
        created this stream group, known as the primary location. However, you can set the stream capacity to zero to
        avoid incurring costs for allocated compute resources in that location.

        Args:
            identifier: A stream group to remove the specified locations from. This value is an Amazon Resource Name
                (ARN) or ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            locations: A set of locations to remove this stream group. For example, us-east-1. For a complete list of
                locations that Amazon GameLift Streams supports, refer to Regions, quotas, and limitations in the Amazon
                GameLift Streams Developer Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/streamgroups/{Identifier}/locations"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[param[list[str]]("locations", locations)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=async_json_decoder[str],
            error_mapper=remove_stream_group_locations_error_mapper,
            request_options=request_options,
        )

    async def request_upload_credentials2(
        self,
        x_amz_target: XAmzTargetRequestUploadCredentialsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RequestUploadCredentials2ErrorBody]:
        """This API works with the following fleet types: EC2 Retrieves a fresh set of credentials for use when
        uploading a new set of game build files to Amazon GameLift Servers's Amazon S3. This is done as part of the
        build creation process; see CreateBuild. To request new credentials, specify the build ID as returned with an
        initial CreateBuild request. If successful, a new set of credentials are returned, along with the S3 storage
        location associated with the build ID. Learn more Create a Build with Files in S3 All APIs by task

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RequestUploadCredentials"),
            headers=[
                param[XAmzTargetRequestUploadCredentialsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=request_upload_credentials2_error_mapper,
            request_options=request_options,
        )

    async def resolve_alias2(
        self, x_amz_target: XAmzTargetResolveAliasOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ResolveAlias2ErrorBody]:
        """This API works with the following fleet types: EC2, Anywhere, Container Attempts to retrieve a fleet ID that
        is associated with an alias. Specify a unique alias identifier. If the alias has a SIMPLE routing strategy,
        Amazon GameLift Servers returns a fleet ID. If the alias has a TERMINAL routing strategy, the result is a
        TerminalRoutingStrategyException. Related actions All APIs by task

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ResolveAlias"),
            headers=[
                param[XAmzTargetResolveAliasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=resolve_alias2_error_mapper,
            request_options=request_options,
        )

    async def resume_game_server_group2(
        self,
        x_amz_target: XAmzTargetResumeGameServerGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResumeGameServerGroup2ErrorBody]:
        """This API works with the following fleet types: EC2 (FleetIQ) Reinstates activity on a game server group after
        it has been suspended. A game server group might be suspended by the SuspendGameServerGroup operation, or it
        might be suspended involuntarily due to a configuration problem. In the second case, you can manually resume
        activity on the group once the configuration problem has been resolved. Refer to the game server group status
        and status reason for more information on why group activity is suspended. To resume activity, specify a game
        server group ARN and the type of activity to be resumed. If successful, a GameServerGroup object is returned
        showing that the resumed activity is no longer listed in SuspendedActions. Learn more Amazon GameLift Servers
        FleetIQ Guide

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ResumeGameServerGroup"),
            headers=[
                param[XAmzTargetResumeGameServerGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=resume_game_server_group2_error_mapper,
            request_options=request_options,
        )

    async def revoke_stream_url(
        self,
        identifier: str,
        stream_url_identifier: str,
        *,
        body: StreamgroupsStreamurlsRevokeRequest | StreamgroupsStreamurlsRevokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RevokeStreamUrlErrorBody]:
        """Revokes a stream URL so that it can no longer start new stream sessions. By default, stream sessions that are
        already running continue until they end on their own. To also end running sessions, set RevocationMode to
        REVOKE_AND_TERMINATE_SESSIONS. Revoking a stream URL is permanent. The status of the stream URL changes to
        REVOKED.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                This is the stream group that owns the stream URL.
            stream_url_identifier: The unique identifier of the stream URL to revoke. Specify a stream URL ID or Amazon
                Resource Name (ARN). Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamurl/sg-1AB2C3De4/su-1AB2C3De4. Example ID:
                su-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamurls/{StreamUrlIdentifier}/revoke"),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamUrlIdentifier", stream_url_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsStreamurlsRevokeRequest | StreamgroupsStreamurlsRevokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4_gameliftstreams,
            decoder=async_json_decoder[str],
            error_mapper=revoke_stream_url_error_mapper,
            request_options=request_options,
        )

    async def suspend_game_server_group2(
        self,
        x_amz_target: XAmzTargetSuspendGameServerGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SuspendGameServerGroup2ErrorBody]:
        """This API works with the following fleet types: EC2 (FleetIQ) Temporarily stops activity on a game server
        group without terminating instances or the game server group. You can restart activity by calling
        ResumeGameServerGroup. You can suspend the following activity: Instance type replacement - This activity
        evaluates the current game hosting viability of all Spot instance types that are defined for the game server
        group. It updates the Auto Scaling group to remove nonviable Spot Instance types, which have a higher chance of
        game server interruptions. It then balances capacity across the remaining viable Spot Instance types. When this
        activity is suspended, the Auto Scaling group continues with its current balance, regardless of viability.
        Instance protection, utilization metrics, and capacity scaling activities continue to be active. To suspend
        activity, specify a game server group ARN and the type of activity to be suspended. If successful, a
        GameServerGroup object is returned showing that the activity is listed in SuspendedActions. Learn more Amazon
        GameLift Servers FleetIQ Guide

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SuspendGameServerGroup"),
            headers=[
                param[XAmzTargetSuspendGameServerGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=suspend_game_server_group2_error_mapper,
            request_options=request_options,
        )

    async def terminate_game_session(
        self,
        x_amz_target: XAmzTargetTerminateGameSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TerminateGameSessionErrorBody]:
        """This API works with the following fleet types: EC2, Anywhere, Container Ends a game session that's currently
        in progress. Use this action to terminate any game session that isn't in ERROR status. Terminating a game
        session is the most efficient way to free up a server process when it's hosting a game session that's in a bad
        state or not ending properly. You can use this action to terminate a game session that's being hosted on any
        type of Amazon GameLift Servers fleet compute, including computes for managed EC2, managed container, and
        Anywhere fleets. The game server must be integrated with Amazon GameLift Servers server SDK 5.x or greater.
        Request options Request termination for a single game session. Provide the game session ID and the termination
        mode. There are two potential methods for terminating a game session: Initiate a graceful termination using the
        normal game session shutdown sequence. With this mode, the Amazon GameLift Servers service prompts the server
        process that's hosting the game session by calling the server SDK callback method OnProcessTerminate(). The
        callback implementation is part of the custom game server code. It might involve a variety of actions to grace

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TerminateGameSession"),
            headers=[
                param[XAmzTargetTerminateGameSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=terminate_game_session_error_mapper,
            request_options=request_options,
        )
