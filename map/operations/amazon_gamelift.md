<!-- Generated file — do not edit; regenerated with the SDK. -->

# AmazonGamelift — operations

Accessor: `client.amazon_gamelift` · Source: `amazon_gamelift/apis/amazon_gamelift.py` · 107 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.amazon_gamelift.accept_match

- **Route**: `POST /#AcceptMatch`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_match(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AcceptMatchErrorBody]`
- **Error**: `AcceptMatchErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_gamelift/models/enums/x_amz_target.py` |
| `AcceptMatchErrorBody` | `amazon_gamelift/errors/accept_match_error.py` |

### client.amazon_gamelift.claim_game_server

- **Route**: `POST /#ClaimGameServer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def claim_game_server(x_amz_target: XAmzTargetClaimGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ClaimGameServerErrorBody]`
- **Error**: `ClaimGameServerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetClaimGameServerOrStr` | `amazon_gamelift/models/enums/x_amz_target_claim_game_server.py` |
| `ClaimGameServerErrorBody` | `amazon_gamelift/errors/claim_game_server_error.py` |

### client.amazon_gamelift.create_alias

- **Route**: `POST /#CreateAlias`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_alias(x_amz_target: XAmzTargetCreateAliasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAliasErrorBody]`
- **Error**: `CreateAliasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateAliasOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_alias.py` |
| `CreateAliasErrorBody` | `amazon_gamelift/errors/create_alias_error.py` |

### client.amazon_gamelift.create_build

- **Route**: `POST /#CreateBuild`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_build(x_amz_target: XAmzTargetCreateBuildOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateBuildErrorBody]`
- **Error**: `CreateBuildErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateBuildOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_build.py` |
| `CreateBuildErrorBody` | `amazon_gamelift/errors/create_build_error.py` |

### client.amazon_gamelift.create_fleet

- **Route**: `POST /#CreateFleet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_fleet(x_amz_target: XAmzTargetCreateFleetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateFleetErrorBody]`
- **Error**: `CreateFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateFleetOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_fleet.py` |
| `CreateFleetErrorBody` | `amazon_gamelift/errors/create_fleet_error.py` |

### client.amazon_gamelift.create_fleet_locations

- **Route**: `POST /#CreateFleetLocations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_fleet_locations(x_amz_target: XAmzTargetCreateFleetLocationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateFleetLocationsErrorBody]`
- **Error**: `CreateFleetLocationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateFleetLocationsOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_fleet_locations.py` |
| `CreateFleetLocationsErrorBody` | `amazon_gamelift/errors/create_fleet_locations_error.py` |

### client.amazon_gamelift.create_game_server_group

- **Route**: `POST /#CreateGameServerGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_game_server_group(x_amz_target: XAmzTargetCreateGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGameServerGroupErrorBody]`
- **Error**: `CreateGameServerGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateGameServerGroupOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_game_server_group.py` |
| `CreateGameServerGroupErrorBody` | `amazon_gamelift/errors/create_game_server_group_error.py` |

### client.amazon_gamelift.create_game_session

- **Route**: `POST /#CreateGameSession`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_game_session(x_amz_target: XAmzTargetCreateGameSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGameSessionErrorBody]`
- **Error**: `CreateGameSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateGameSessionOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_game_session.py` |
| `CreateGameSessionErrorBody` | `amazon_gamelift/errors/create_game_session_error.py` |

### client.amazon_gamelift.create_game_session_queue

- **Route**: `POST /#CreateGameSessionQueue`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_game_session_queue(x_amz_target: XAmzTargetCreateGameSessionQueueOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGameSessionQueueErrorBody]`
- **Error**: `CreateGameSessionQueueErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateGameSessionQueueOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_game_session_queue.py` |
| `CreateGameSessionQueueErrorBody` | `amazon_gamelift/errors/create_game_session_queue_error.py` |

### client.amazon_gamelift.create_location

- **Route**: `POST /#CreateLocation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_location(x_amz_target: XAmzTargetCreateLocationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLocationErrorBody]`
- **Error**: `CreateLocationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateLocationOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_location.py` |
| `CreateLocationErrorBody` | `amazon_gamelift/errors/create_location_error.py` |

### client.amazon_gamelift.create_matchmaking_configuration

- **Route**: `POST /#CreateMatchmakingConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_matchmaking_configuration(x_amz_target: XAmzTargetCreateMatchmakingConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateMatchmakingConfigurationErrorBody]`
- **Error**: `CreateMatchmakingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateMatchmakingConfigurationOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_matchmaking_configuration.py` |
| `CreateMatchmakingConfigurationErrorBody` | `amazon_gamelift/errors/create_matchmaking_configuration_error.py` |

### client.amazon_gamelift.create_matchmaking_rule_set

- **Route**: `POST /#CreateMatchmakingRuleSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_matchmaking_rule_set(x_amz_target: XAmzTargetCreateMatchmakingRuleSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateMatchmakingRuleSetErrorBody]`
- **Error**: `CreateMatchmakingRuleSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateMatchmakingRuleSetOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_matchmaking_rule_set.py` |
| `CreateMatchmakingRuleSetErrorBody` | `amazon_gamelift/errors/create_matchmaking_rule_set_error.py` |

### client.amazon_gamelift.create_player_session

- **Route**: `POST /#CreatePlayerSession`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_player_session(x_amz_target: XAmzTargetCreatePlayerSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePlayerSessionErrorBody]`
- **Error**: `CreatePlayerSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreatePlayerSessionOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_player_session.py` |
| `CreatePlayerSessionErrorBody` | `amazon_gamelift/errors/create_player_session_error.py` |

### client.amazon_gamelift.create_player_sessions

- **Route**: `POST /#CreatePlayerSessions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_player_sessions(x_amz_target: XAmzTargetCreatePlayerSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePlayerSessionsErrorBody]`
- **Error**: `CreatePlayerSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreatePlayerSessionsOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_player_sessions.py` |
| `CreatePlayerSessionsErrorBody` | `amazon_gamelift/errors/create_player_sessions_error.py` |

### client.amazon_gamelift.create_script

- **Route**: `POST /#CreateScript`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_script(x_amz_target: XAmzTargetCreateScriptOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateScriptErrorBody]`
- **Error**: `CreateScriptErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateScriptOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_script.py` |
| `CreateScriptErrorBody` | `amazon_gamelift/errors/create_script_error.py` |

### client.amazon_gamelift.create_vpc_peering_authorization

- **Route**: `POST /#CreateVpcPeeringAuthorization`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpc_peering_authorization(x_amz_target: XAmzTargetCreateVpcPeeringAuthorizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateVpcPeeringAuthorizationErrorBody]`
- **Error**: `CreateVpcPeeringAuthorizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateVpcPeeringAuthorizationOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_vpc_peering_authorization.py` |
| `CreateVpcPeeringAuthorizationErrorBody` | `amazon_gamelift/errors/create_vpc_peering_authorization_error.py` |

### client.amazon_gamelift.create_vpc_peering_connection

- **Route**: `POST /#CreateVpcPeeringConnection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpc_peering_connection(x_amz_target: XAmzTargetCreateVpcPeeringConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateVpcPeeringConnectionErrorBody]`
- **Error**: `CreateVpcPeeringConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateVpcPeeringConnectionOrStr` | `amazon_gamelift/models/enums/x_amz_target_create_vpc_peering_connection.py` |
| `CreateVpcPeeringConnectionErrorBody` | `amazon_gamelift/errors/create_vpc_peering_connection_error.py` |

### client.amazon_gamelift.delete_alias

- **Route**: `POST /#DeleteAlias`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_alias(x_amz_target: XAmzTargetDeleteAliasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAliasErrorBody]`
- **Error**: `DeleteAliasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAliasOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_alias.py` |
| `DeleteAliasErrorBody` | `amazon_gamelift/errors/delete_alias_error.py` |

### client.amazon_gamelift.delete_build

- **Route**: `POST /#DeleteBuild`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_build(x_amz_target: XAmzTargetDeleteBuildOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBuildErrorBody]`
- **Error**: `DeleteBuildErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteBuildOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_build.py` |
| `DeleteBuildErrorBody` | `amazon_gamelift/errors/delete_build_error.py` |

### client.amazon_gamelift.delete_fleet

- **Route**: `POST /#DeleteFleet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_fleet(x_amz_target: XAmzTargetDeleteFleetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFleetErrorBody]`
- **Error**: `DeleteFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteFleetOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_fleet.py` |
| `DeleteFleetErrorBody` | `amazon_gamelift/errors/delete_fleet_error.py` |

### client.amazon_gamelift.delete_fleet_locations

- **Route**: `POST /#DeleteFleetLocations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_fleet_locations(x_amz_target: XAmzTargetDeleteFleetLocationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFleetLocationsErrorBody]`
- **Error**: `DeleteFleetLocationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteFleetLocationsOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_fleet_locations.py` |
| `DeleteFleetLocationsErrorBody` | `amazon_gamelift/errors/delete_fleet_locations_error.py` |

### client.amazon_gamelift.delete_game_server_group

- **Route**: `POST /#DeleteGameServerGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_game_server_group(x_amz_target: XAmzTargetDeleteGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteGameServerGroupErrorBody]`
- **Error**: `DeleteGameServerGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteGameServerGroupOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_game_server_group.py` |
| `DeleteGameServerGroupErrorBody` | `amazon_gamelift/errors/delete_game_server_group_error.py` |

### client.amazon_gamelift.delete_game_session_queue

- **Route**: `POST /#DeleteGameSessionQueue`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_game_session_queue(x_amz_target: XAmzTargetDeleteGameSessionQueueOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteGameSessionQueueErrorBody]`
- **Error**: `DeleteGameSessionQueueErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteGameSessionQueueOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_game_session_queue.py` |
| `DeleteGameSessionQueueErrorBody` | `amazon_gamelift/errors/delete_game_session_queue_error.py` |

### client.amazon_gamelift.delete_location

- **Route**: `POST /#DeleteLocation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_location(x_amz_target: XAmzTargetDeleteLocationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLocationErrorBody]`
- **Error**: `DeleteLocationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteLocationOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_location.py` |
| `DeleteLocationErrorBody` | `amazon_gamelift/errors/delete_location_error.py` |

### client.amazon_gamelift.delete_matchmaking_configuration

- **Route**: `POST /#DeleteMatchmakingConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_matchmaking_configuration(x_amz_target: XAmzTargetDeleteMatchmakingConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteMatchmakingConfigurationErrorBody]`
- **Error**: `DeleteMatchmakingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteMatchmakingConfigurationOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_matchmaking_configuration.py` |
| `DeleteMatchmakingConfigurationErrorBody` | `amazon_gamelift/errors/delete_matchmaking_configuration_error.py` |

### client.amazon_gamelift.delete_matchmaking_rule_set

- **Route**: `POST /#DeleteMatchmakingRuleSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_matchmaking_rule_set(x_amz_target: XAmzTargetDeleteMatchmakingRuleSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteMatchmakingRuleSetErrorBody]`
- **Error**: `DeleteMatchmakingRuleSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteMatchmakingRuleSetOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_matchmaking_rule_set.py` |
| `DeleteMatchmakingRuleSetErrorBody` | `amazon_gamelift/errors/delete_matchmaking_rule_set_error.py` |

### client.amazon_gamelift.delete_scaling_policy

- **Route**: `POST /#DeleteScalingPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_scaling_policy(x_amz_target: XAmzTargetDeleteScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteScalingPolicyErrorBody]`
- **Error**: `DeleteScalingPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteScalingPolicyOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_scaling_policy.py` |
| `DeleteScalingPolicyErrorBody` | `amazon_gamelift/errors/delete_scaling_policy_error.py` |

### client.amazon_gamelift.delete_script

- **Route**: `POST /#DeleteScript`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_script(x_amz_target: XAmzTargetDeleteScriptOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteScriptErrorBody]`
- **Error**: `DeleteScriptErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteScriptOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_script.py` |
| `DeleteScriptErrorBody` | `amazon_gamelift/errors/delete_script_error.py` |

### client.amazon_gamelift.delete_vpc_peering_authorization

- **Route**: `POST /#DeleteVpcPeeringAuthorization`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpc_peering_authorization(x_amz_target: XAmzTargetDeleteVpcPeeringAuthorizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteVpcPeeringAuthorizationErrorBody]`
- **Error**: `DeleteVpcPeeringAuthorizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteVpcPeeringAuthorizationOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_vpc_peering_authorization.py` |
| `DeleteVpcPeeringAuthorizationErrorBody` | `amazon_gamelift/errors/delete_vpc_peering_authorization_error.py` |

### client.amazon_gamelift.delete_vpc_peering_connection

- **Route**: `POST /#DeleteVpcPeeringConnection`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpc_peering_connection(x_amz_target: XAmzTargetDeleteVpcPeeringConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteVpcPeeringConnectionErrorBody]`
- **Error**: `DeleteVpcPeeringConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteVpcPeeringConnectionOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_vpc_peering_connection.py` |
| `DeleteVpcPeeringConnectionErrorBody` | `amazon_gamelift/errors/delete_vpc_peering_connection_error.py` |

### client.amazon_gamelift.deregister_compute

- **Route**: `POST /#DeregisterCompute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deregister_compute(x_amz_target: XAmzTargetDeregisterComputeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterComputeErrorBody]`
- **Error**: `DeregisterComputeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeregisterComputeOrStr` | `amazon_gamelift/models/enums/x_amz_target_deregister_compute.py` |
| `DeregisterComputeErrorBody` | `amazon_gamelift/errors/deregister_compute_error.py` |

### client.amazon_gamelift.deregister_game_server

- **Route**: `POST /#DeregisterGameServer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deregister_game_server(x_amz_target: XAmzTargetDeregisterGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterGameServerErrorBody]`
- **Error**: `DeregisterGameServerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeregisterGameServerOrStr` | `amazon_gamelift/models/enums/x_amz_target_deregister_game_server.py` |
| `DeregisterGameServerErrorBody` | `amazon_gamelift/errors/deregister_game_server_error.py` |

### client.amazon_gamelift.describe_alias

- **Route**: `POST /#DescribeAlias`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_alias(x_amz_target: XAmzTargetDescribeAliasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAliasErrorBody]`
- **Error**: `DescribeAliasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAliasOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_alias.py` |
| `DescribeAliasErrorBody` | `amazon_gamelift/errors/describe_alias_error.py` |

### client.amazon_gamelift.describe_build

- **Route**: `POST /#DescribeBuild`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_build(x_amz_target: XAmzTargetDescribeBuildOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeBuildErrorBody]`
- **Error**: `DescribeBuildErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeBuildOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_build.py` |
| `DescribeBuildErrorBody` | `amazon_gamelift/errors/describe_build_error.py` |

### client.amazon_gamelift.describe_compute

- **Route**: `POST /#DescribeCompute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_compute(x_amz_target: XAmzTargetDescribeComputeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeComputeErrorBody]`
- **Error**: `DescribeComputeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeComputeOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_compute.py` |
| `DescribeComputeErrorBody` | `amazon_gamelift/errors/describe_compute_error.py` |

### client.amazon_gamelift.describe_ec2_instance_limits

- **Route**: `POST /#DescribeEC2InstanceLimits`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ec2_instance_limits(x_amz_target: XAmzTargetDescribeEc2InstanceLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEc2InstanceLimitsErrorBody]`
- **Error**: `DescribeEc2InstanceLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEc2InstanceLimitsOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_ec2_instance_limits.py` |
| `DescribeEc2InstanceLimitsErrorBody` | `amazon_gamelift/errors/describe_ec2_instance_limits_error.py` |

### client.amazon_gamelift.describe_fleet_attributes

- **Route**: `POST /#DescribeFleetAttributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fleet_attributes(x_amz_target: XAmzTargetDescribeFleetAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetAttributesErrorBody]`
- **Error**: `DescribeFleetAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetAttributesOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_fleet_attributes.py` |
| `DescribeFleetAttributesErrorBody` | `amazon_gamelift/errors/describe_fleet_attributes_error.py` |

### client.amazon_gamelift.describe_fleet_capacity

- **Route**: `POST /#DescribeFleetCapacity`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fleet_capacity(x_amz_target: XAmzTargetDescribeFleetCapacityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetCapacityErrorBody]`
- **Error**: `DescribeFleetCapacityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetCapacityOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_fleet_capacity.py` |
| `DescribeFleetCapacityErrorBody` | `amazon_gamelift/errors/describe_fleet_capacity_error.py` |

### client.amazon_gamelift.describe_fleet_events

- **Route**: `POST /#DescribeFleetEvents`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fleet_events(x_amz_target: XAmzTargetDescribeFleetEventsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetEventsErrorBody]`
- **Error**: `DescribeFleetEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetEventsOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_fleet_events.py` |
| `DescribeFleetEventsErrorBody` | `amazon_gamelift/errors/describe_fleet_events_error.py` |

### client.amazon_gamelift.describe_fleet_location_attributes

- **Route**: `POST /#DescribeFleetLocationAttributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fleet_location_attributes(x_amz_target: XAmzTargetDescribeFleetLocationAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetLocationAttributesErrorBody]`
- **Error**: `DescribeFleetLocationAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetLocationAttributesOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_fleet_location_attributes.py` |
| `DescribeFleetLocationAttributesErrorBody` | `amazon_gamelift/errors/describe_fleet_location_attributes_error.py` |

### client.amazon_gamelift.describe_fleet_location_capacity

- **Route**: `POST /#DescribeFleetLocationCapacity`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fleet_location_capacity(x_amz_target: XAmzTargetDescribeFleetLocationCapacityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetLocationCapacityErrorBody]`
- **Error**: `DescribeFleetLocationCapacityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetLocationCapacityOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_fleet_location_capacity.py` |
| `DescribeFleetLocationCapacityErrorBody` | `amazon_gamelift/errors/describe_fleet_location_capacity_error.py` |

### client.amazon_gamelift.describe_fleet_location_utilization

- **Route**: `POST /#DescribeFleetLocationUtilization`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fleet_location_utilization(x_amz_target: XAmzTargetDescribeFleetLocationUtilizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetLocationUtilizationErrorBody]`
- **Error**: `DescribeFleetLocationUtilizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetLocationUtilizationOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_fleet_location_utilization.py` |
| `DescribeFleetLocationUtilizationErrorBody` | `amazon_gamelift/errors/describe_fleet_location_utilization_error.py` |

### client.amazon_gamelift.describe_fleet_port_settings

- **Route**: `POST /#DescribeFleetPortSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fleet_port_settings(x_amz_target: XAmzTargetDescribeFleetPortSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetPortSettingsErrorBody]`
- **Error**: `DescribeFleetPortSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetPortSettingsOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_fleet_port_settings.py` |
| `DescribeFleetPortSettingsErrorBody` | `amazon_gamelift/errors/describe_fleet_port_settings_error.py` |

### client.amazon_gamelift.describe_fleet_utilization

- **Route**: `POST /#DescribeFleetUtilization`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fleet_utilization(x_amz_target: XAmzTargetDescribeFleetUtilizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFleetUtilizationErrorBody]`
- **Error**: `DescribeFleetUtilizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFleetUtilizationOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_fleet_utilization.py` |
| `DescribeFleetUtilizationErrorBody` | `amazon_gamelift/errors/describe_fleet_utilization_error.py` |

### client.amazon_gamelift.describe_game_server

- **Route**: `POST /#DescribeGameServer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_game_server(x_amz_target: XAmzTargetDescribeGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGameServerErrorBody]`
- **Error**: `DescribeGameServerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGameServerOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_game_server.py` |
| `DescribeGameServerErrorBody` | `amazon_gamelift/errors/describe_game_server_error.py` |

### client.amazon_gamelift.describe_game_server_group

- **Route**: `POST /#DescribeGameServerGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_game_server_group(x_amz_target: XAmzTargetDescribeGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGameServerGroupErrorBody]`
- **Error**: `DescribeGameServerGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGameServerGroupOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_game_server_group.py` |
| `DescribeGameServerGroupErrorBody` | `amazon_gamelift/errors/describe_game_server_group_error.py` |

### client.amazon_gamelift.describe_game_server_instances

- **Route**: `POST /#DescribeGameServerInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_game_server_instances(x_amz_target: XAmzTargetDescribeGameServerInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGameServerInstancesErrorBody]`
- **Error**: `DescribeGameServerInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGameServerInstancesOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_game_server_instances.py` |
| `DescribeGameServerInstancesErrorBody` | `amazon_gamelift/errors/describe_game_server_instances_error.py` |

### client.amazon_gamelift.describe_game_session_details

- **Route**: `POST /#DescribeGameSessionDetails`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_game_session_details(x_amz_target: XAmzTargetDescribeGameSessionDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGameSessionDetailsErrorBody]`
- **Error**: `DescribeGameSessionDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGameSessionDetailsOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_game_session_details.py` |
| `DescribeGameSessionDetailsErrorBody` | `amazon_gamelift/errors/describe_game_session_details_error.py` |

### client.amazon_gamelift.describe_game_session_placement

- **Route**: `POST /#DescribeGameSessionPlacement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_game_session_placement(x_amz_target: XAmzTargetDescribeGameSessionPlacementOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGameSessionPlacementErrorBody]`
- **Error**: `DescribeGameSessionPlacementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGameSessionPlacementOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_game_session_placement.py` |
| `DescribeGameSessionPlacementErrorBody` | `amazon_gamelift/errors/describe_game_session_placement_error.py` |

### client.amazon_gamelift.describe_game_session_queues

- **Route**: `POST /#DescribeGameSessionQueues`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_game_session_queues(x_amz_target: XAmzTargetDescribeGameSessionQueuesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGameSessionQueuesErrorBody]`
- **Error**: `DescribeGameSessionQueuesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGameSessionQueuesOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_game_session_queues.py` |
| `DescribeGameSessionQueuesErrorBody` | `amazon_gamelift/errors/describe_game_session_queues_error.py` |

### client.amazon_gamelift.describe_game_sessions

- **Route**: `POST /#DescribeGameSessions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_game_sessions(x_amz_target: XAmzTargetDescribeGameSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGameSessionsErrorBody]`
- **Error**: `DescribeGameSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGameSessionsOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_game_sessions.py` |
| `DescribeGameSessionsErrorBody` | `amazon_gamelift/errors/describe_game_sessions_error.py` |

### client.amazon_gamelift.describe_instances

- **Route**: `POST /#DescribeInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instances(x_amz_target: XAmzTargetDescribeInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeInstancesErrorBody]`
- **Error**: `DescribeInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeInstancesOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_instances.py` |
| `DescribeInstancesErrorBody` | `amazon_gamelift/errors/describe_instances_error.py` |

### client.amazon_gamelift.describe_matchmaking

- **Route**: `POST /#DescribeMatchmaking`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_matchmaking(x_amz_target: XAmzTargetDescribeMatchmakingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMatchmakingErrorBody]`
- **Error**: `DescribeMatchmakingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeMatchmakingOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_matchmaking.py` |
| `DescribeMatchmakingErrorBody` | `amazon_gamelift/errors/describe_matchmaking_error.py` |

### client.amazon_gamelift.describe_matchmaking_configurations

- **Route**: `POST /#DescribeMatchmakingConfigurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_matchmaking_configurations(x_amz_target: XAmzTargetDescribeMatchmakingConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMatchmakingConfigurationsErrorBody]`
- **Error**: `DescribeMatchmakingConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeMatchmakingConfigurationsOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_matchmaking_configurations.py` |
| `DescribeMatchmakingConfigurationsErrorBody` | `amazon_gamelift/errors/describe_matchmaking_configurations_error.py` |

### client.amazon_gamelift.describe_matchmaking_rule_sets

- **Route**: `POST /#DescribeMatchmakingRuleSets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_matchmaking_rule_sets(x_amz_target: XAmzTargetDescribeMatchmakingRuleSetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMatchmakingRuleSetsErrorBody]`
- **Error**: `DescribeMatchmakingRuleSetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeMatchmakingRuleSetsOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_matchmaking_rule_sets.py` |
| `DescribeMatchmakingRuleSetsErrorBody` | `amazon_gamelift/errors/describe_matchmaking_rule_sets_error.py` |

### client.amazon_gamelift.describe_player_sessions

- **Route**: `POST /#DescribePlayerSessions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_player_sessions(x_amz_target: XAmzTargetDescribePlayerSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePlayerSessionsErrorBody]`
- **Error**: `DescribePlayerSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribePlayerSessionsOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_player_sessions.py` |
| `DescribePlayerSessionsErrorBody` | `amazon_gamelift/errors/describe_player_sessions_error.py` |

### client.amazon_gamelift.describe_runtime_configuration

- **Route**: `POST /#DescribeRuntimeConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_runtime_configuration(x_amz_target: XAmzTargetDescribeRuntimeConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRuntimeConfigurationErrorBody]`
- **Error**: `DescribeRuntimeConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRuntimeConfigurationOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_runtime_configuration.py` |
| `DescribeRuntimeConfigurationErrorBody` | `amazon_gamelift/errors/describe_runtime_configuration_error.py` |

### client.amazon_gamelift.describe_scaling_policies

- **Route**: `POST /#DescribeScalingPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_scaling_policies(x_amz_target: XAmzTargetDescribeScalingPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeScalingPoliciesErrorBody]`
- **Error**: `DescribeScalingPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeScalingPoliciesOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_scaling_policies.py` |
| `DescribeScalingPoliciesErrorBody` | `amazon_gamelift/errors/describe_scaling_policies_error.py` |

### client.amazon_gamelift.describe_script

- **Route**: `POST /#DescribeScript`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_script(x_amz_target: XAmzTargetDescribeScriptOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeScriptErrorBody]`
- **Error**: `DescribeScriptErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeScriptOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_script.py` |
| `DescribeScriptErrorBody` | `amazon_gamelift/errors/describe_script_error.py` |

### client.amazon_gamelift.describe_vpc_peering_authorizations

- **Route**: `POST /#DescribeVpcPeeringAuthorizations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_peering_authorizations(x_amz_target: XAmzTargetDescribeVpcPeeringAuthorizationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeVpcPeeringAuthorizationsErrorBody]`
- **Error**: `DescribeVpcPeeringAuthorizationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeVpcPeeringAuthorizationsOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_vpc_peering_authorizations.py` |
| `DescribeVpcPeeringAuthorizationsErrorBody` | `amazon_gamelift/errors/describe_vpc_peering_authorizations_error.py` |

### client.amazon_gamelift.describe_vpc_peering_connections

- **Route**: `POST /#DescribeVpcPeeringConnections`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_peering_connections(x_amz_target: XAmzTargetDescribeVpcPeeringConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeVpcPeeringConnectionsErrorBody]`
- **Error**: `DescribeVpcPeeringConnectionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeVpcPeeringConnectionsOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_vpc_peering_connections.py` |
| `DescribeVpcPeeringConnectionsErrorBody` | `amazon_gamelift/errors/describe_vpc_peering_connections_error.py` |

### client.amazon_gamelift.get_compute_access

- **Route**: `POST /#GetComputeAccess`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_compute_access(x_amz_target: XAmzTargetGetComputeAccessOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetComputeAccessErrorBody]`
- **Error**: `GetComputeAccessErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetComputeAccessOrStr` | `amazon_gamelift/models/enums/x_amz_target_get_compute_access.py` |
| `GetComputeAccessErrorBody` | `amazon_gamelift/errors/get_compute_access_error.py` |

### client.amazon_gamelift.get_compute_auth_token

- **Route**: `POST /#GetComputeAuthToken`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_compute_auth_token(x_amz_target: XAmzTargetGetComputeAuthTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetComputeAuthTokenErrorBody]`
- **Error**: `GetComputeAuthTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetComputeAuthTokenOrStr` | `amazon_gamelift/models/enums/x_amz_target_get_compute_auth_token.py` |
| `GetComputeAuthTokenErrorBody` | `amazon_gamelift/errors/get_compute_auth_token_error.py` |

### client.amazon_gamelift.get_game_session_log_url

- **Route**: `POST /#GetGameSessionLogUrl`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_game_session_log_url(x_amz_target: XAmzTargetGetGameSessionLogUrlOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetGameSessionLogUrlErrorBody]`
- **Error**: `GetGameSessionLogUrlErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetGameSessionLogUrlOrStr` | `amazon_gamelift/models/enums/x_amz_target_get_game_session_log_url.py` |
| `GetGameSessionLogUrlErrorBody` | `amazon_gamelift/errors/get_game_session_log_url_error.py` |

### client.amazon_gamelift.get_instance_access

- **Route**: `POST /#GetInstanceAccess`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_instance_access(x_amz_target: XAmzTargetGetInstanceAccessOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInstanceAccessErrorBody]`
- **Error**: `GetInstanceAccessErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInstanceAccessOrStr` | `amazon_gamelift/models/enums/x_amz_target_get_instance_access.py` |
| `GetInstanceAccessErrorBody` | `amazon_gamelift/errors/get_instance_access_error.py` |

### client.amazon_gamelift.list_aliases

- **Route**: `POST /#ListAliases`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_aliases(x_amz_target: XAmzTargetListAliasesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAliasesErrorBody]`
- **Error**: `ListAliasesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAliasesOrStr` | `amazon_gamelift/models/enums/x_amz_target_list_aliases.py` |
| `ListAliasesErrorBody` | `amazon_gamelift/errors/list_aliases_error.py` |

### client.amazon_gamelift.list_builds

- **Route**: `POST /#ListBuilds`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_builds(x_amz_target: XAmzTargetListBuildsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBuildsErrorBody]`
- **Error**: `ListBuildsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBuildsOrStr` | `amazon_gamelift/models/enums/x_amz_target_list_builds.py` |
| `ListBuildsErrorBody` | `amazon_gamelift/errors/list_builds_error.py` |

### client.amazon_gamelift.list_compute

- **Route**: `POST /#ListCompute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_compute(x_amz_target: XAmzTargetListComputeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListComputeErrorBody]`
- **Error**: `ListComputeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListComputeOrStr` | `amazon_gamelift/models/enums/x_amz_target_list_compute.py` |
| `ListComputeErrorBody` | `amazon_gamelift/errors/list_compute_error.py` |

### client.amazon_gamelift.list_fleets

- **Route**: `POST /#ListFleets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_fleets(x_amz_target: XAmzTargetListFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFleetsErrorBody]`
- **Error**: `ListFleetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFleetsOrStr` | `amazon_gamelift/models/enums/x_amz_target_list_fleets.py` |
| `ListFleetsErrorBody` | `amazon_gamelift/errors/list_fleets_error.py` |

### client.amazon_gamelift.list_game_server_groups

- **Route**: `POST /#ListGameServerGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_game_server_groups(x_amz_target: XAmzTargetListGameServerGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGameServerGroupsErrorBody]`
- **Error**: `ListGameServerGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListGameServerGroupsOrStr` | `amazon_gamelift/models/enums/x_amz_target_list_game_server_groups.py` |
| `ListGameServerGroupsErrorBody` | `amazon_gamelift/errors/list_game_server_groups_error.py` |

### client.amazon_gamelift.list_game_servers

- **Route**: `POST /#ListGameServers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_game_servers(x_amz_target: XAmzTargetListGameServersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGameServersErrorBody]`
- **Error**: `ListGameServersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListGameServersOrStr` | `amazon_gamelift/models/enums/x_amz_target_list_game_servers.py` |
| `ListGameServersErrorBody` | `amazon_gamelift/errors/list_game_servers_error.py` |

### client.amazon_gamelift.list_locations

- **Route**: `POST /#ListLocations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_locations(x_amz_target: XAmzTargetListLocationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListLocationsErrorBody]`
- **Error**: `ListLocationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListLocationsOrStr` | `amazon_gamelift/models/enums/x_amz_target_list_locations.py` |
| `ListLocationsErrorBody` | `amazon_gamelift/errors/list_locations_error.py` |

### client.amazon_gamelift.list_scripts

- **Route**: `POST /#ListScripts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_scripts(x_amz_target: XAmzTargetListScriptsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListScriptsErrorBody]`
- **Error**: `ListScriptsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListScriptsOrStr` | `amazon_gamelift/models/enums/x_amz_target_list_scripts.py` |
| `ListScriptsErrorBody` | `amazon_gamelift/errors/list_scripts_error.py` |

### client.amazon_gamelift.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_gamelift/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_gamelift/errors/list_tags_for_resource_error.py` |

### client.amazon_gamelift.list_tags_for_resource2

- **Route**: `GET /tags/{ResourceArn}`
- **Auth**: `sigv4_gameliftstreams`
- **Server**: `secondary`
- **Signature**: `def list_tags_for_resource2(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn`
- **Returns (parsed)**: `GameliftstreamsListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[GameliftstreamsListTagsForResourceResponse, ListTagsForResource2ErrorBody]`
- **Error**: `ListTagsForResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GameliftstreamsListTagsForResourceResponse` | `amazon_gamelift/models/gameliftstreams_list_tags_for_resource_response.py` |
| `ListTagsForResource2ErrorBody` | `amazon_gamelift/errors/list_tags_for_resource2_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.amazon_gamelift.put_scaling_policy

- **Route**: `POST /#PutScalingPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_scaling_policy(x_amz_target: XAmzTargetPutScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutScalingPolicyErrorBody]`
- **Error**: `PutScalingPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutScalingPolicyOrStr` | `amazon_gamelift/models/enums/x_amz_target_put_scaling_policy.py` |
| `PutScalingPolicyErrorBody` | `amazon_gamelift/errors/put_scaling_policy_error.py` |

### client.amazon_gamelift.register_compute

- **Route**: `POST /#RegisterCompute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_compute(x_amz_target: XAmzTargetRegisterComputeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterComputeErrorBody]`
- **Error**: `RegisterComputeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterComputeOrStr` | `amazon_gamelift/models/enums/x_amz_target_register_compute.py` |
| `RegisterComputeErrorBody` | `amazon_gamelift/errors/register_compute_error.py` |

### client.amazon_gamelift.register_game_server

- **Route**: `POST /#RegisterGameServer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_game_server(x_amz_target: XAmzTargetRegisterGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterGameServerErrorBody]`
- **Error**: `RegisterGameServerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterGameServerOrStr` | `amazon_gamelift/models/enums/x_amz_target_register_game_server.py` |
| `RegisterGameServerErrorBody` | `amazon_gamelift/errors/register_game_server_error.py` |

### client.amazon_gamelift.request_upload_credentials

- **Route**: `POST /#RequestUploadCredentials`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def request_upload_credentials(x_amz_target: XAmzTargetRequestUploadCredentialsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RequestUploadCredentialsErrorBody]`
- **Error**: `RequestUploadCredentialsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRequestUploadCredentialsOrStr` | `amazon_gamelift/models/enums/x_amz_target_request_upload_credentials.py` |
| `RequestUploadCredentialsErrorBody` | `amazon_gamelift/errors/request_upload_credentials_error.py` |

### client.amazon_gamelift.resolve_alias

- **Route**: `POST /#ResolveAlias`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def resolve_alias(x_amz_target: XAmzTargetResolveAliasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResolveAliasErrorBody]`
- **Error**: `ResolveAliasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetResolveAliasOrStr` | `amazon_gamelift/models/enums/x_amz_target_resolve_alias.py` |
| `ResolveAliasErrorBody` | `amazon_gamelift/errors/resolve_alias_error.py` |

### client.amazon_gamelift.resume_game_server_group

- **Route**: `POST /#ResumeGameServerGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def resume_game_server_group(x_amz_target: XAmzTargetResumeGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResumeGameServerGroupErrorBody]`
- **Error**: `ResumeGameServerGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetResumeGameServerGroupOrStr` | `amazon_gamelift/models/enums/x_amz_target_resume_game_server_group.py` |
| `ResumeGameServerGroupErrorBody` | `amazon_gamelift/errors/resume_game_server_group_error.py` |

### client.amazon_gamelift.search_game_sessions

- **Route**: `POST /#SearchGameSessions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_game_sessions(x_amz_target: XAmzTargetSearchGameSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SearchGameSessionsErrorBody]`
- **Error**: `SearchGameSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSearchGameSessionsOrStr` | `amazon_gamelift/models/enums/x_amz_target_search_game_sessions.py` |
| `SearchGameSessionsErrorBody` | `amazon_gamelift/errors/search_game_sessions_error.py` |

### client.amazon_gamelift.start_fleet_actions

- **Route**: `POST /#StartFleetActions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_fleet_actions(x_amz_target: XAmzTargetStartFleetActionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartFleetActionsErrorBody]`
- **Error**: `StartFleetActionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartFleetActionsOrStr` | `amazon_gamelift/models/enums/x_amz_target_start_fleet_actions.py` |
| `StartFleetActionsErrorBody` | `amazon_gamelift/errors/start_fleet_actions_error.py` |

### client.amazon_gamelift.start_game_session_placement

- **Route**: `POST /#StartGameSessionPlacement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_game_session_placement(x_amz_target: XAmzTargetStartGameSessionPlacementOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartGameSessionPlacementErrorBody]`
- **Error**: `StartGameSessionPlacementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartGameSessionPlacementOrStr` | `amazon_gamelift/models/enums/x_amz_target_start_game_session_placement.py` |
| `StartGameSessionPlacementErrorBody` | `amazon_gamelift/errors/start_game_session_placement_error.py` |

### client.amazon_gamelift.start_match_backfill

- **Route**: `POST /#StartMatchBackfill`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_match_backfill(x_amz_target: XAmzTargetStartMatchBackfillOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartMatchBackfillErrorBody]`
- **Error**: `StartMatchBackfillErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartMatchBackfillOrStr` | `amazon_gamelift/models/enums/x_amz_target_start_match_backfill.py` |
| `StartMatchBackfillErrorBody` | `amazon_gamelift/errors/start_match_backfill_error.py` |

### client.amazon_gamelift.start_matchmaking

- **Route**: `POST /#StartMatchmaking`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_matchmaking(x_amz_target: XAmzTargetStartMatchmakingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartMatchmakingErrorBody]`
- **Error**: `StartMatchmakingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartMatchmakingOrStr` | `amazon_gamelift/models/enums/x_amz_target_start_matchmaking.py` |
| `StartMatchmakingErrorBody` | `amazon_gamelift/errors/start_matchmaking_error.py` |

### client.amazon_gamelift.stop_fleet_actions

- **Route**: `POST /#StopFleetActions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_fleet_actions(x_amz_target: XAmzTargetStopFleetActionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopFleetActionsErrorBody]`
- **Error**: `StopFleetActionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopFleetActionsOrStr` | `amazon_gamelift/models/enums/x_amz_target_stop_fleet_actions.py` |
| `StopFleetActionsErrorBody` | `amazon_gamelift/errors/stop_fleet_actions_error.py` |

### client.amazon_gamelift.stop_game_session_placement

- **Route**: `POST /#StopGameSessionPlacement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_game_session_placement(x_amz_target: XAmzTargetStopGameSessionPlacementOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopGameSessionPlacementErrorBody]`
- **Error**: `StopGameSessionPlacementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopGameSessionPlacementOrStr` | `amazon_gamelift/models/enums/x_amz_target_stop_game_session_placement.py` |
| `StopGameSessionPlacementErrorBody` | `amazon_gamelift/errors/stop_game_session_placement_error.py` |

### client.amazon_gamelift.stop_matchmaking

- **Route**: `POST /#StopMatchmaking`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_matchmaking(x_amz_target: XAmzTargetStopMatchmakingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopMatchmakingErrorBody]`
- **Error**: `StopMatchmakingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopMatchmakingOrStr` | `amazon_gamelift/models/enums/x_amz_target_stop_matchmaking.py` |
| `StopMatchmakingErrorBody` | `amazon_gamelift/errors/stop_matchmaking_error.py` |

### client.amazon_gamelift.suspend_game_server_group

- **Route**: `POST /#SuspendGameServerGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def suspend_game_server_group(x_amz_target: XAmzTargetSuspendGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SuspendGameServerGroupErrorBody]`
- **Error**: `SuspendGameServerGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSuspendGameServerGroupOrStr` | `amazon_gamelift/models/enums/x_amz_target_suspend_game_server_group.py` |
| `SuspendGameServerGroupErrorBody` | `amazon_gamelift/errors/suspend_game_server_group_error.py` |

### client.amazon_gamelift.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_gamelift/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_gamelift/errors/tag_resource_error.py` |

### client.amazon_gamelift.tag_resource2

- **Route**: `POST /tags/{ResourceArn}`
- **Auth**: `sigv4_gameliftstreams`
- **Server**: `secondary`
- **Signature**: `def tag_resource2(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResource2ErrorBody]`
- **Error**: `TagResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_gamelift/models/tags_request.py` |
| `TagsRequestDict` | `amazon_gamelift/models/tags_request.py` |
| `TagResource2ErrorBody` | `amazon_gamelift/errors/tag_resource2_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.amazon_gamelift.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_gamelift/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_gamelift/errors/untag_resource_error.py` |

### client.amazon_gamelift.untag_resource2

- **Route**: `DELETE /tags/{ResourceArn}`
- **Auth**: `sigv4_gameliftstreams`
- **Server**: `secondary`
- **Signature**: `def untag_resource2(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `ResourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResource2ErrorBody]`
- **Error**: `UntagResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResource2ErrorBody` | `amazon_gamelift/errors/untag_resource2_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.amazon_gamelift.update_alias

- **Route**: `POST /#UpdateAlias`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_alias(x_amz_target: XAmzTargetUpdateAliasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAliasErrorBody]`
- **Error**: `UpdateAliasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateAliasOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_alias.py` |
| `UpdateAliasErrorBody` | `amazon_gamelift/errors/update_alias_error.py` |

### client.amazon_gamelift.update_build

- **Route**: `POST /#UpdateBuild`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_build(x_amz_target: XAmzTargetUpdateBuildOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateBuildErrorBody]`
- **Error**: `UpdateBuildErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateBuildOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_build.py` |
| `UpdateBuildErrorBody` | `amazon_gamelift/errors/update_build_error.py` |

### client.amazon_gamelift.update_fleet_attributes

- **Route**: `POST /#UpdateFleetAttributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_fleet_attributes(x_amz_target: XAmzTargetUpdateFleetAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFleetAttributesErrorBody]`
- **Error**: `UpdateFleetAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateFleetAttributesOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_fleet_attributes.py` |
| `UpdateFleetAttributesErrorBody` | `amazon_gamelift/errors/update_fleet_attributes_error.py` |

### client.amazon_gamelift.update_fleet_capacity

- **Route**: `POST /#UpdateFleetCapacity`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_fleet_capacity(x_amz_target: XAmzTargetUpdateFleetCapacityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFleetCapacityErrorBody]`
- **Error**: `UpdateFleetCapacityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateFleetCapacityOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_fleet_capacity.py` |
| `UpdateFleetCapacityErrorBody` | `amazon_gamelift/errors/update_fleet_capacity_error.py` |

### client.amazon_gamelift.update_fleet_port_settings

- **Route**: `POST /#UpdateFleetPortSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_fleet_port_settings(x_amz_target: XAmzTargetUpdateFleetPortSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFleetPortSettingsErrorBody]`
- **Error**: `UpdateFleetPortSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateFleetPortSettingsOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_fleet_port_settings.py` |
| `UpdateFleetPortSettingsErrorBody` | `amazon_gamelift/errors/update_fleet_port_settings_error.py` |

### client.amazon_gamelift.update_game_server

- **Route**: `POST /#UpdateGameServer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_game_server(x_amz_target: XAmzTargetUpdateGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateGameServerErrorBody]`
- **Error**: `UpdateGameServerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateGameServerOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_game_server.py` |
| `UpdateGameServerErrorBody` | `amazon_gamelift/errors/update_game_server_error.py` |

### client.amazon_gamelift.update_game_server_group

- **Route**: `POST /#UpdateGameServerGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_game_server_group(x_amz_target: XAmzTargetUpdateGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateGameServerGroupErrorBody]`
- **Error**: `UpdateGameServerGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateGameServerGroupOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_game_server_group.py` |
| `UpdateGameServerGroupErrorBody` | `amazon_gamelift/errors/update_game_server_group_error.py` |

### client.amazon_gamelift.update_game_session

- **Route**: `POST /#UpdateGameSession`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_game_session(x_amz_target: XAmzTargetUpdateGameSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateGameSessionErrorBody]`
- **Error**: `UpdateGameSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateGameSessionOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_game_session.py` |
| `UpdateGameSessionErrorBody` | `amazon_gamelift/errors/update_game_session_error.py` |

### client.amazon_gamelift.update_game_session_queue

- **Route**: `POST /#UpdateGameSessionQueue`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_game_session_queue(x_amz_target: XAmzTargetUpdateGameSessionQueueOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateGameSessionQueueErrorBody]`
- **Error**: `UpdateGameSessionQueueErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateGameSessionQueueOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_game_session_queue.py` |
| `UpdateGameSessionQueueErrorBody` | `amazon_gamelift/errors/update_game_session_queue_error.py` |

### client.amazon_gamelift.update_matchmaking_configuration

- **Route**: `POST /#UpdateMatchmakingConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_matchmaking_configuration(x_amz_target: XAmzTargetUpdateMatchmakingConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateMatchmakingConfigurationErrorBody]`
- **Error**: `UpdateMatchmakingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateMatchmakingConfigurationOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_matchmaking_configuration.py` |
| `UpdateMatchmakingConfigurationErrorBody` | `amazon_gamelift/errors/update_matchmaking_configuration_error.py` |

### client.amazon_gamelift.update_runtime_configuration

- **Route**: `POST /#UpdateRuntimeConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_runtime_configuration(x_amz_target: XAmzTargetUpdateRuntimeConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRuntimeConfigurationErrorBody]`
- **Error**: `UpdateRuntimeConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateRuntimeConfigurationOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_runtime_configuration.py` |
| `UpdateRuntimeConfigurationErrorBody` | `amazon_gamelift/errors/update_runtime_configuration_error.py` |

### client.amazon_gamelift.update_script

- **Route**: `POST /#UpdateScript`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_script(x_amz_target: XAmzTargetUpdateScriptOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateScriptErrorBody]`
- **Error**: `UpdateScriptErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateScriptOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_script.py` |
| `UpdateScriptErrorBody` | `amazon_gamelift/errors/update_script_error.py` |

### client.amazon_gamelift.validate_matchmaking_rule_set

- **Route**: `POST /#ValidateMatchmakingRuleSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def validate_matchmaking_rule_set(x_amz_target: XAmzTargetValidateMatchmakingRuleSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ValidateMatchmakingRuleSetErrorBody]`
- **Error**: `ValidateMatchmakingRuleSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetValidateMatchmakingRuleSetOrStr` | `amazon_gamelift/models/enums/x_amz_target_validate_matchmaking_rule_set.py` |
| `ValidateMatchmakingRuleSetErrorBody` | `amazon_gamelift/errors/validate_matchmaking_rule_set_error.py` |

