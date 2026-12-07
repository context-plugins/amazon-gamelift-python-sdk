<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_gamelift/apis/operations.py` · 20 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.add_stream_group_locations

- **Route**: `POST /streamgroups/{Identifier}/locations`
- **Auth**: `sigv4_gameliftstreams`
- **Server**: `secondary`
- **Signature**: `def add_stream_group_locations(identifier: str, *, body: StreamgroupsLocationsRequest | StreamgroupsLocationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier` · `body` — JSON body
- **Returns (parsed)**: `AddStreamGroupLocationsOutput`
- **Returns (raw)**: `ApiResult[AddStreamGroupLocationsOutput, AddStreamGroupLocationsErrorBody]`
- **Error**: `AddStreamGroupLocationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamgroupsLocationsRequest` | `amazon_gamelift/models/streamgroups_locations_request.py` |
| `StreamgroupsLocationsRequestDict` | `amazon_gamelift/models/streamgroups_locations_request.py` |
| `AddStreamGroupLocationsOutput` | `amazon_gamelift/models/add_stream_group_locations_output.py` |
| `AddStreamGroupLocationsErrorBody` | `amazon_gamelift/errors/add_stream_group_locations_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_gamelift/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.operations.associate_applications

- **Route**: `POST /streamgroups/{Identifier}/associations`
- **Auth**: `sigv4_gameliftstreams`
- **Server**: `secondary`
- **Signature**: `def associate_applications(identifier: str, *, body: StreamgroupsAssociationsRequest | StreamgroupsAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier` · `body` — JSON body
- **Returns (parsed)**: `AssociateApplicationsOutput`
- **Returns (raw)**: `ApiResult[AssociateApplicationsOutput, AssociateApplicationsErrorBody]`
- **Error**: `AssociateApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamgroupsAssociationsRequest` | `amazon_gamelift/models/streamgroups_associations_request.py` |
| `StreamgroupsAssociationsRequestDict` | `amazon_gamelift/models/streamgroups_associations_request.py` |
| `AssociateApplicationsOutput` | `amazon_gamelift/models/associate_applications_output.py` |
| `AssociateApplicationsErrorBody` | `amazon_gamelift/errors/associate_applications_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_gamelift/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.operations.claim_game_server2

- **Route**: `POST /#ClaimGameServer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def claim_game_server2(x_amz_target: XAmzTargetClaimGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ClaimGameServer2ErrorBody]`
- **Error**: `ClaimGameServer2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetClaimGameServerOrStr` | `amazon_gamelift/models/enums/x_amz_target_claim_game_server.py` |
| `ClaimGameServer2ErrorBody` | `amazon_gamelift/errors/claim_game_server2_error.py` |

### client.operations.create_stream_session_admin_shell

- **Route**: `POST /streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}/access`
- **Auth**: `sigv4_gameliftstreams`
- **Server**: `secondary`
- **Signature**: `def create_stream_session_admin_shell(identifier: str, stream_session_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`, `stream_session_identifier`
- **Params**: `identifier` — path `Identifier` · `stream_session_identifier` — path `StreamSessionIdentifier`
- **Returns (parsed)**: `CreateStreamSessionAdminShellOutput`
- **Returns (raw)**: `ApiResult[CreateStreamSessionAdminShellOutput, CreateStreamSessionAdminShellErrorBody]`
- **Error**: `CreateStreamSessionAdminShellErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `StreamSessionAccessNotReadyException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateStreamSessionAdminShellOutput` | `amazon_gamelift/models/create_stream_session_admin_shell_output.py` |
| `CreateStreamSessionAdminShellErrorBody` | `amazon_gamelift/errors/create_stream_session_admin_shell_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `StreamSessionAccessNotReadyException` | `amazon_gamelift/models/stream_session_access_not_ready_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.operations.create_stream_session_connection

- **Route**: `POST /streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}/connections`
- **Auth**: `sigv4_gameliftstreams`
- **Server**: `secondary`
- **Signature**: `def create_stream_session_connection(identifier: str, stream_session_identifier: str, *, body: StreamgroupsStreamsessionsConnectionsRequest | StreamgroupsStreamsessionsConnectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`, `stream_session_identifier`
- **Params**: `identifier` — path `Identifier` · `stream_session_identifier` — path `StreamSessionIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateStreamSessionConnectionOutput`
- **Returns (raw)**: `ApiResult[CreateStreamSessionConnectionOutput, CreateStreamSessionConnectionErrorBody]`
- **Error**: `CreateStreamSessionConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `GameliftstreamsConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamgroupsStreamsessionsConnectionsRequest` | `amazon_gamelift/models/streamgroups_streamsessions_connections_request.py` |
| `StreamgroupsStreamsessionsConnectionsRequestDict` | `amazon_gamelift/models/streamgroups_streamsessions_connections_request.py` |
| `CreateStreamSessionConnectionOutput` | `amazon_gamelift/models/create_stream_session_connection_output.py` |
| `CreateStreamSessionConnectionErrorBody` | `amazon_gamelift/errors/create_stream_session_connection_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `GameliftstreamsConflictException` | `amazon_gamelift/models/gameliftstreams_conflict_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.operations.describe_container_group_port_mappings

- **Route**: `POST /#DescribeContainerGroupPortMappings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_container_group_port_mappings(x_amz_target: XAmzTargetDescribeContainerGroupPortMappingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeContainerGroupPortMappingsErrorBody]`
- **Error**: `DescribeContainerGroupPortMappingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeContainerGroupPortMappingsOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_container_group_port_mappings.py` |
| `DescribeContainerGroupPortMappingsErrorBody` | `amazon_gamelift/errors/describe_container_group_port_mappings_error.py` |

### client.operations.describe_fleet_deployment

- **Route**: `POST /#DescribeFleetDeployment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fleet_deployment(x_amz_target: XAmzTargetDescribeFleetDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetDeploymentErrorBody]`
- **Error**: `DescribeFleetDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetDeploymentOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_fleet_deployment.py` |
| `DescribeFleetDeploymentErrorBody` | `amazon_gamelift/errors/describe_fleet_deployment_error.py` |

### client.operations.disassociate_applications

- **Route**: `POST /streamgroups/{Identifier}/disassociations`
- **Auth**: `sigv4_gameliftstreams`
- **Server**: `secondary`
- **Signature**: `def disassociate_applications(identifier: str, *, body: StreamgroupsDisassociationsRequest | StreamgroupsDisassociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier` · `body` — JSON body
- **Returns (parsed)**: `DisassociateApplicationsOutput`
- **Returns (raw)**: `ApiResult[DisassociateApplicationsOutput, DisassociateApplicationsErrorBody]`
- **Error**: `DisassociateApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamgroupsDisassociationsRequest` | `amazon_gamelift/models/streamgroups_disassociations_request.py` |
| `StreamgroupsDisassociationsRequestDict` | `amazon_gamelift/models/streamgroups_disassociations_request.py` |
| `DisassociateApplicationsOutput` | `amazon_gamelift/models/disassociate_applications_output.py` |
| `DisassociateApplicationsErrorBody` | `amazon_gamelift/errors/disassociate_applications_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.operations.export_stream_session_files

- **Route**: `PUT /streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}/exportfiles`
- **Auth**: `sigv4_gameliftstreams`
- **Server**: `secondary`
- **Signature**: `def export_stream_session_files(identifier: str, stream_session_identifier: str, *, body: StreamgroupsStreamsessionsExportfilesRequest | StreamgroupsStreamsessionsExportfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`, `stream_session_identifier`
- **Params**: `identifier` — path `Identifier` · `stream_session_identifier` — path `StreamSessionIdentifier` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ExportStreamSessionFilesErrorBody]`
- **Error**: `ExportStreamSessionFilesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamgroupsStreamsessionsExportfilesRequest` | `amazon_gamelift/models/streamgroups_streamsessions_exportfiles_request.py` |
| `StreamgroupsStreamsessionsExportfilesRequestDict` | `amazon_gamelift/models/streamgroups_streamsessions_exportfiles_request.py` |
| `ExportStreamSessionFilesErrorBody` | `amazon_gamelift/errors/export_stream_session_files_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.operations.get_player_connection_details

- **Route**: `POST /#GetPlayerConnectionDetails`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_player_connection_details(x_amz_target: XAmzTargetGetPlayerConnectionDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPlayerConnectionDetailsErrorBody]`
- **Error**: `GetPlayerConnectionDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPlayerConnectionDetailsOrStr` | `amazon_gamelift/models/enums/x_amz_target_get_player_connection_details.py` |
| `GetPlayerConnectionDetailsErrorBody` | `amazon_gamelift/errors/get_player_connection_details_error.py` |

### client.operations.list_application_shader_caches

- **Route**: `GET /applications/{Identifier}/shadercaches`
- **Auth**: `sigv4_gameliftstreams`
- **Server**: `secondary`
- **Signature**: `def list_application_shader_caches(identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier`
- **Returns (parsed)**: `ListApplicationShaderCachesOutput`
- **Returns (raw)**: `ApiResult[ListApplicationShaderCachesOutput, ListApplicationShaderCachesErrorBody]`
- **Error**: `ListApplicationShaderCachesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListApplicationShaderCachesOutput` | `amazon_gamelift/models/list_application_shader_caches_output.py` |
| `ListApplicationShaderCachesErrorBody` | `amazon_gamelift/errors/list_application_shader_caches_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.operations.list_container_group_definition_versions

- **Route**: `POST /#ListContainerGroupDefinitionVersions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_container_group_definition_versions(x_amz_target: XAmzTargetListContainerGroupDefinitionVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListContainerGroupDefinitionVersionsErrorBody]`
- **Error**: `ListContainerGroupDefinitionVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListContainerGroupDefinitionVersionsOrStr` | `amazon_gamelift/models/enums/x_amz_target_list_container_group_definition_versions.py` |
| `ListContainerGroupDefinitionVersionsErrorBody` | `amazon_gamelift/errors/list_container_group_definition_versions_error.py` |

### client.operations.list_fleet_deployments

- **Route**: `POST /#ListFleetDeployments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_fleet_deployments(x_amz_target: XAmzTargetListFleetDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFleetDeploymentsErrorBody]`
- **Error**: `ListFleetDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFleetDeploymentsOrStr` | `amazon_gamelift/models/enums/x_amz_target_list_fleet_deployments.py` |
| `ListFleetDeploymentsErrorBody` | `amazon_gamelift/errors/list_fleet_deployments_error.py` |

### client.operations.remove_stream_group_locations

- **Route**: `DELETE /streamgroups/{Identifier}/locations`
- **Auth**: `sigv4_gameliftstreams`
- **Server**: `secondary`
- **Signature**: `def remove_stream_group_locations(identifier: str, locations: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`, `locations`
- **Params**: `identifier` — path `Identifier` · `locations` — query
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, RemoveStreamGroupLocationsErrorBody]`
- **Error**: `RemoveStreamGroupLocationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RemoveStreamGroupLocationsErrorBody` | `amazon_gamelift/errors/remove_stream_group_locations_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.operations.request_upload_credentials2

- **Route**: `POST /#RequestUploadCredentials`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def request_upload_credentials2(x_amz_target: XAmzTargetRequestUploadCredentialsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RequestUploadCredentials2ErrorBody]`
- **Error**: `RequestUploadCredentials2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRequestUploadCredentialsOrStr` | `amazon_gamelift/models/enums/x_amz_target_request_upload_credentials.py` |
| `RequestUploadCredentials2ErrorBody` | `amazon_gamelift/errors/request_upload_credentials2_error.py` |

### client.operations.resolve_alias2

- **Route**: `POST /#ResolveAlias`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def resolve_alias2(x_amz_target: XAmzTargetResolveAliasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResolveAlias2ErrorBody]`
- **Error**: `ResolveAlias2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetResolveAliasOrStr` | `amazon_gamelift/models/enums/x_amz_target_resolve_alias.py` |
| `ResolveAlias2ErrorBody` | `amazon_gamelift/errors/resolve_alias2_error.py` |

### client.operations.resume_game_server_group2

- **Route**: `POST /#ResumeGameServerGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def resume_game_server_group2(x_amz_target: XAmzTargetResumeGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResumeGameServerGroup2ErrorBody]`
- **Error**: `ResumeGameServerGroup2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetResumeGameServerGroupOrStr` | `amazon_gamelift/models/enums/x_amz_target_resume_game_server_group.py` |
| `ResumeGameServerGroup2ErrorBody` | `amazon_gamelift/errors/resume_game_server_group2_error.py` |

### client.operations.revoke_stream_url

- **Route**: `POST /streamgroups/{Identifier}/streamurls/{StreamUrlIdentifier}/revoke`
- **Auth**: `sigv4_gameliftstreams`
- **Server**: `secondary`
- **Signature**: `def revoke_stream_url(identifier: str, stream_url_identifier: str, *, body: StreamgroupsStreamurlsRevokeRequest | StreamgroupsStreamurlsRevokeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`, `stream_url_identifier`
- **Params**: `identifier` — path `Identifier` · `stream_url_identifier` — path `StreamUrlIdentifier` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, RevokeStreamUrlErrorBody]`
- **Error**: `RevokeStreamUrlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamgroupsStreamurlsRevokeRequest` | `amazon_gamelift/models/streamgroups_streamurls_revoke_request.py` |
| `StreamgroupsStreamurlsRevokeRequestDict` | `amazon_gamelift/models/streamgroups_streamurls_revoke_request.py` |
| `RevokeStreamUrlErrorBody` | `amazon_gamelift/errors/revoke_stream_url_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.operations.suspend_game_server_group2

- **Route**: `POST /#SuspendGameServerGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def suspend_game_server_group2(x_amz_target: XAmzTargetSuspendGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SuspendGameServerGroup2ErrorBody]`
- **Error**: `SuspendGameServerGroup2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSuspendGameServerGroupOrStr` | `amazon_gamelift/models/enums/x_amz_target_suspend_game_server_group.py` |
| `SuspendGameServerGroup2ErrorBody` | `amazon_gamelift/errors/suspend_game_server_group2_error.py` |

### client.operations.terminate_game_session

- **Route**: `POST /#TerminateGameSession`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def terminate_game_session(x_amz_target: XAmzTargetTerminateGameSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TerminateGameSessionErrorBody]`
- **Error**: `TerminateGameSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTerminateGameSessionOrStr` | `amazon_gamelift/models/enums/x_amz_target_terminate_game_session.py` |
| `TerminateGameSessionErrorBody` | `amazon_gamelift/errors/terminate_game_session_error.py` |

