# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonGameliftClient](amazon_gamelift/client.py)

## AmazonGamelift

> Source: [AmazonGamelift](amazon_gamelift/apis/amazon_gamelift.py)

<details>
<summary><code>def accept_match(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AcceptMatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Registers a player's acceptance or rejection of a proposed FlexMatch match. A matchmaking configuration may require player acceptance; if so, then matches built with that configuration cannot be completed unless all players accept the proposed match within a specified time limit. When FlexMatch builds a match, all the matchmaking tickets involved in the proposed match are placed into status REQUIRES_ACCEPTANCE. This is a trigger for your game to get acceptance from all players in each ticket. Calls to this action are only valid for tickets that are in this status; calls for tickets not in this status result in an error. To register acceptance, specify the ticket ID, one or more players, and an acceptance response. When all players have accepted, Amazon GameLift Servers advances the matchmaking tickets to status PLACING, and attempts to create a new game session for the match. If any player rejects the match, or if acceptances are not received before a specified timeout, the proposed match is dropped. Each matchmaking ticket in the failed match is handled as follows: If the ticket has one or more players who rej

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.accept_match(XAmzTarget.GAME_LIFT_ACCEPT_MATCH)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptMatchErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.accept_match(XAmzTarget.GAME_LIFT_ACCEPT_MATCH)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptMatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_gamelift/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [AcceptMatchErrorBody](amazon_gamelift/errors/accept_match_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AcceptMatchErrorBody](amazon_gamelift/errors/accept_match_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def claim_game_server(x_amz_target: XAmzTargetClaimGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ClaimGameServerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Locates an available game server and temporarily reserves it to host gameplay and players. This operation is called from a game client or client service (such as a matchmaker) to request hosting resources for a new game session. In response, Amazon GameLift Servers FleetIQ locates an available game server, places it in CLAIMED status for 60 seconds, and returns connection information that players can use to connect to the game server. To claim a game server, identify a game server group. You can also specify a game server ID, although this approach bypasses Amazon GameLift Servers FleetIQ placement optimization. Optionally, include game data to pass to the game server at the start of a game session, such as a game map or player information. Add filter options to further restrict how a game server is chosen, such as only allowing game servers on ACTIVE instances to be claimed. When a game server is successfully claimed, connection information is returned. A claimed game server's utilization status remains AVAILABLE while the claim status is set to CLAIMED for up to 60 seconds. This time period gives the game server time to

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.claim_game_server(
    XAmzTargetClaimGameServer.GAME_LIFT_CLAIM_GAME_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClaimGameServerErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.claim_game_server(
    XAmzTargetClaimGameServer.GAME_LIFT_CLAIM_GAME_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClaimGameServerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetClaimGameServerOrStr](amazon_gamelift/models/enums/x_amz_target_claim_game_server.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ClaimGameServerErrorBody](amazon_gamelift/errors/claim_game_server_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ClaimGameServerErrorBody](amazon_gamelift/errors/claim_game_server_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_alias(x_amz_target: XAmzTargetCreateAliasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Creates an alias for a fleet. In most situations, you can use an alias ID in place of a fleet ID. An alias provides a level of abstraction for a fleet that is useful when redirecting player traffic from one fleet to another, such as when updating your game build. Amazon GameLift Servers supports two types of routing strategies for aliases: simple and terminal. A simple alias points to an active fleet. A terminal alias is used to display messaging or link to a URL instead of routing players to an active fleet. For example, you might use a terminal alias when a game version is no longer supported and you want to direct players to an upgrade site. To create a fleet alias, specify an alias name, routing strategy, and optional description. Each simple alias can point to only one fleet, but a fleet can have multiple aliases. If successful, a new alias record is returned, including an alias ID and an ARN. You can reassign an alias to another fleet by calling UpdateAlias. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_alias(XAmzTargetCreateAlias.GAME_LIFT_CREATE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAliasErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_alias(XAmzTargetCreateAlias.GAME_LIFT_CREATE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateAliasOrStr](amazon_gamelift/models/enums/x_amz_target_create_alias.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateAliasErrorBody](amazon_gamelift/errors/create_alias_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAliasErrorBody](amazon_gamelift/errors/create_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_build(x_amz_target: XAmzTargetCreateBuildOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateBuildErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere Creates a new Amazon GameLift Servers build resource for your game server binary files. Combine game server binaries into a zip file for use with Amazon GameLift Servers. When setting up a new game build for Amazon GameLift Servers, we recommend using the CLI command upload-build . This helper command combines two tasks: (1) it uploads your build files from a file directory to an Amazon GameLift Servers Amazon S3 location, and (2) it creates a new build resource. You can use the CreateBuild operation in the following scenarios: Create a new game build with build files that are in an Amazon S3 location under an Amazon Web Services account that you control. To use this option, you give Amazon GameLift Servers access to the Amazon S3 bucket. With permissions in place, specify a build name, operating system, and the Amazon S3 storage location of your game build. Upload your build files to a Amazon GameLift Servers Amazon S3 location. To use this option, specify a build name and operating system. This operation creates a new build resource and also returns an Amazon S3 location with temporary access credentials. Use the creden

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_build(XAmzTargetCreateBuild.GAME_LIFT_CREATE_BUILD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBuildErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_build(XAmzTargetCreateBuild.GAME_LIFT_CREATE_BUILD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBuildErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateBuildOrStr](amazon_gamelift/models/enums/x_amz_target_create_build.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateBuildErrorBody](amazon_gamelift/errors/create_build_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateBuildErrorBody](amazon_gamelift/errors/create_build_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_fleet(x_amz_target: XAmzTargetCreateFleetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateFleetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Creates a fleet of compute resources to host your game servers. Use this operation to set up a fleet for the following compute types: Managed EC2 fleet An EC2 fleet is a set of Amazon Elastic Compute Cloud (Amazon EC2) instances. Your game server build is deployed to each fleet instance. Amazon GameLift Servers manages the fleet's instances and controls the lifecycle of game server processes, which host game sessions for players. EC2 fleets can have instances in multiple locations. Each instance in the fleet is designated a Compute. To create an EC2 fleet, provide these required parameters: Either BuildId or ScriptId ComputeType set to EC2 (the default value) EC2InboundPermissions EC2InstanceType FleetType Name RuntimeConfiguration with at least one ServerProcesses configuration If successful, this operation creates a new fleet resource and places it in NEW status while Amazon GameLift Servers initiates the fleet creation workflow. To debug your fleet, fetch logs, view performance metrics or other actions on the fleet, create a development fleet with port 22/3389 open. As a best practice, we recommend opening p

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_fleet(XAmzTargetCreateFleet.GAME_LIFT_CREATE_FLEET)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFleetErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_fleet(XAmzTargetCreateFleet.GAME_LIFT_CREATE_FLEET)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateFleetOrStr](amazon_gamelift/models/enums/x_amz_target_create_fleet.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateFleetErrorBody](amazon_gamelift/errors/create_fleet_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateFleetErrorBody](amazon_gamelift/errors/create_fleet_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_fleet_locations(x_amz_target: XAmzTargetCreateFleetLocationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateFleetLocationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Adds remote locations to an EC2 fleet and begins populating the new locations with instances. The new instances conform to the fleet's instance type, auto-scaling, and other configuration settings. You can't add remote locations to a fleet that resides in an Amazon Web Services Region that doesn't support multiple locations. Fleets created prior to March 2021 can't support multiple locations. To add fleet locations, specify the fleet to be updated and provide a list of one or more locations. If successful, this operation returns the list of added locations with their status set to NEW. Amazon GameLift Servers initiates the process of starting an instance in each added location. You can track the status of each new location by monitoring location creation events using DescribeFleetEvents. Learn more Setting up fleets Update fleet locations Amazon GameLift Servers service locations for managed hosting.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_fleet_locations(
    XAmzTargetCreateFleetLocations.GAME_LIFT_CREATE_FLEET_LOCATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFleetLocationsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_fleet_locations(
    XAmzTargetCreateFleetLocations.GAME_LIFT_CREATE_FLEET_LOCATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFleetLocationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateFleetLocationsOrStr](amazon_gamelift/models/enums/x_amz_target_create_fleet_locations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateFleetLocationsErrorBody](amazon_gamelift/errors/create_fleet_locations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateFleetLocationsErrorBody](amazon_gamelift/errors/create_fleet_locations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_game_server_group(x_amz_target: XAmzTargetCreateGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGameServerGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Creates a Amazon GameLift Servers FleetIQ game server group for managing game hosting on a collection of Amazon Elastic Compute Cloud instances for game hosting. This operation creates the game server group, creates an Auto Scaling group in your Amazon Web Services account, and establishes a link between the two groups. You can view the status of your game server groups in the Amazon GameLift Servers console. Game server group metrics and events are emitted to Amazon CloudWatch. Before creating a new game server group, you must have the following: An Amazon Elastic Compute Cloud launch template that specifies how to launch Amazon Elastic Compute Cloud instances with your game server build. For more information, see Launching an Instance from a Launch Template in the Amazon Elastic Compute Cloud User Guide. An IAM role that extends limited access to your Amazon Web Services account to allow Amazon GameLift Servers FleetIQ to create and interact with the Auto Scaling group. For more information, see Create IAM roles for cross-service interaction in the Amazon GameLift Servers FleetIQ Developer Guide. To create a new game se

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_game_server_group(
    XAmzTargetCreateGameServerGroup.GAME_LIFT_CREATE_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGameServerGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_game_server_group(
    XAmzTargetCreateGameServerGroup.GAME_LIFT_CREATE_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGameServerGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateGameServerGroupOrStr](amazon_gamelift/models/enums/x_amz_target_create_game_server_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateGameServerGroupErrorBody](amazon_gamelift/errors/create_game_server_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGameServerGroupErrorBody](amazon_gamelift/errors/create_game_server_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_game_session(x_amz_target: XAmzTargetCreateGameSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGameSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Creates a multiplayer game session for players in a specific fleet location. This operation prompts an available server process to start a game session and retrieves connection information for the new game session. As an alternative, consider using the Amazon GameLift Servers game session placement feature with StartGameSessionPlacement, which uses the FleetIQ algorithm and queues to optimize the placement process. When creating a game session, you specify exactly where you want to place it and provide a set of game session configuration settings. The target fleet must be in ACTIVE status. You can use this operation in the following ways: To create a game session on an instance in a fleet's home Region, provide a fleet or alias ID along with your game session configuration. To create a game session on an instance in a fleet's remote location, provide a fleet or alias ID and a location name, along with your game session configuration. To create a game session on an instance in an Anywhere fleet, specify the fleet's custom location. If successful, Amazon GameLift Servers initiates a workflow to start a new game s

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_game_session(
    XAmzTargetCreateGameSession.GAME_LIFT_CREATE_GAME_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGameSessionErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_game_session(
    XAmzTargetCreateGameSession.GAME_LIFT_CREATE_GAME_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGameSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateGameSessionOrStr](amazon_gamelift/models/enums/x_amz_target_create_game_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateGameSessionErrorBody](amazon_gamelift/errors/create_game_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGameSessionErrorBody](amazon_gamelift/errors/create_game_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_game_session_queue(x_amz_target: XAmzTargetCreateGameSessionQueueOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGameSessionQueueErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Creates a placement queue that processes requests for new game sessions. A queue finds the best available game server, then prompts it to start a new game session. A game session queue is configured with a set of destinations (Amazon GameLift Servers fleets or aliases) that determine where the queue can place new game sessions. These destinations can span multiple Amazon Web Services Regions, can use different instance types, and can include both Spot and On-Demand fleets. If the queue includes multi-location fleets, the queue can place game sessions in any of a fleet's remote locations. You can configure a queue to determine how it selects the best available placement for a new game session. Queues can prioritize placement decisions based on a combination of location, hosting cost, and player latency. You can set up the queue to use the default prioritization or provide alternate instructions using PriorityConfiguration. Request options Use this operation to make these common types of requests. Create a queue with the minimum required parameters. Name Destinations (This parameter isn't required, but a queue ca

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_game_session_queue(
    XAmzTargetCreateGameSessionQueue.GAME_LIFT_CREATE_GAME_SESSION_QUEUE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGameSessionQueueErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_game_session_queue(
    XAmzTargetCreateGameSessionQueue.GAME_LIFT_CREATE_GAME_SESSION_QUEUE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGameSessionQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateGameSessionQueueOrStr](amazon_gamelift/models/enums/x_amz_target_create_game_session_queue.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateGameSessionQueueErrorBody](amazon_gamelift/errors/create_game_session_queue_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGameSessionQueueErrorBody](amazon_gamelift/errors/create_game_session_queue_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_location(x_amz_target: XAmzTargetCreateLocationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLocationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Anywhere Creates a custom location for use in an Anywhere fleet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_location(XAmzTargetCreateLocation.GAME_LIFT_CREATE_LOCATION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_location(
    XAmzTargetCreateLocation.GAME_LIFT_CREATE_LOCATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLocationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateLocationOrStr](amazon_gamelift/models/enums/x_amz_target_create_location.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateLocationErrorBody](amazon_gamelift/errors/create_location_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLocationErrorBody](amazon_gamelift/errors/create_location_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_matchmaking_configuration(x_amz_target: XAmzTargetCreateMatchmakingConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateMatchmakingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Defines a new matchmaking configuration for use with FlexMatch. Whether you are using FlexMatch with Amazon GameLift Servers hosting or as a standalone matchmaking service, the matchmaking configuration sets out rules for matching players and forming teams. If you're also using Amazon GameLift Servers hosting, it defines how to start game sessions for each match. Your matchmaking system can use multiple configurations to handle different game scenarios. All matchmaking requests identify the matchmaking configuration to use and provide player attributes consistent with that configuration. To create a matchmaking configuration, you must provide the following: configuration name and FlexMatch mode (with or without Amazon GameLift Servers hosting); a rule set that specifies how to evaluate players and find acceptable matches; whether player acceptance is required; and the maximum time allowed for a matchmaking attempt. When using FlexMatch with Amazon GameLift Servers hosting, you also need to identify the game session queue to use when starting a game session for the match. In addition, you must set up an Amazon S

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_matchmaking_configuration(
    XAmzTargetCreateMatchmakingConfiguration.GAME_LIFT_CREATE_MATCHMAKING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMatchmakingConfigurationErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_matchmaking_configuration(
    XAmzTargetCreateMatchmakingConfiguration.GAME_LIFT_CREATE_MATCHMAKING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMatchmakingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateMatchmakingConfigurationOrStr](amazon_gamelift/models/enums/x_amz_target_create_matchmaking_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateMatchmakingConfigurationErrorBody](amazon_gamelift/errors/create_matchmaking_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateMatchmakingConfigurationErrorBody](amazon_gamelift/errors/create_matchmaking_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_matchmaking_rule_set(x_amz_target: XAmzTargetCreateMatchmakingRuleSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateMatchmakingRuleSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Creates a new rule set for FlexMatch matchmaking. A rule set describes the type of match to create, such as the number and size of teams. It also sets the parameters for acceptable player matches, such as minimum skill level or character type. To create a matchmaking rule set, provide unique rule set name and the rule set body in JSON format. Rule sets must be defined in the same Region as the matchmaking configuration they are used with. Since matchmaking rule sets cannot be edited, it is a good idea to check the rule set syntax using ValidateMatchmakingRuleSet before creating a new rule set. Learn more Build a rule set Design a matchmaker Matchmaking with FlexMatch

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_matchmaking_rule_set(
    XAmzTargetCreateMatchmakingRuleSet.GAME_LIFT_CREATE_MATCHMAKING_RULE_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMatchmakingRuleSetErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_matchmaking_rule_set(
    XAmzTargetCreateMatchmakingRuleSet.GAME_LIFT_CREATE_MATCHMAKING_RULE_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMatchmakingRuleSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateMatchmakingRuleSetOrStr](amazon_gamelift/models/enums/x_amz_target_create_matchmaking_rule_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateMatchmakingRuleSetErrorBody](amazon_gamelift/errors/create_matchmaking_rule_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateMatchmakingRuleSetErrorBody](amazon_gamelift/errors/create_matchmaking_rule_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_player_session(x_amz_target: XAmzTargetCreatePlayerSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePlayerSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Reserves an open player slot in a game session for a player. New player sessions can be created in any game session with an open slot that is in ACTIVE status and has a player creation policy of ACCEPT_ALL. You can add a group of players to a game session with CreatePlayerSessions . To create a player session, specify a game session ID, player ID, and optionally a set of player data. If successful, a slot is reserved in the game session for the player and a new PlayerSessions object is returned with a player session ID. The player references the player session ID when sending a connection request to the game session, and the game server can use it to validate the player reservation with the Amazon GameLift Servers service. Player sessions cannot be updated. The maximum number of players per game session is 200. It is not adjustable. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_player_session(
    XAmzTargetCreatePlayerSession.GAME_LIFT_CREATE_PLAYER_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePlayerSessionErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_player_session(
    XAmzTargetCreatePlayerSession.GAME_LIFT_CREATE_PLAYER_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePlayerSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreatePlayerSessionOrStr](amazon_gamelift/models/enums/x_amz_target_create_player_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreatePlayerSessionErrorBody](amazon_gamelift/errors/create_player_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePlayerSessionErrorBody](amazon_gamelift/errors/create_player_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_player_sessions(x_amz_target: XAmzTargetCreatePlayerSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePlayerSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Reserves open slots in a game session for a group of players. New player sessions can be created in any game session with an open slot that is in ACTIVE status and has a player creation policy of ACCEPT_ALL. To add a single player to a game session, use CreatePlayerSession To create player sessions, specify a game session ID and a list of player IDs. Optionally, provide a set of player data for each player ID. If successful, a slot is reserved in the game session for each player, and new PlayerSession objects are returned with player session IDs. Each player references their player session ID when sending a connection request to the game session, and the game server can use it to validate the player reservation with the Amazon GameLift Servers service. Player sessions cannot be updated. The maximum number of players per game session is 200. It is not adjustable. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_player_sessions(
    XAmzTargetCreatePlayerSessions.GAME_LIFT_CREATE_PLAYER_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePlayerSessionsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_player_sessions(
    XAmzTargetCreatePlayerSessions.GAME_LIFT_CREATE_PLAYER_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePlayerSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreatePlayerSessionsOrStr](amazon_gamelift/models/enums/x_amz_target_create_player_sessions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreatePlayerSessionsErrorBody](amazon_gamelift/errors/create_player_sessions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePlayerSessionsErrorBody](amazon_gamelift/errors/create_player_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_script(x_amz_target: XAmzTargetCreateScriptOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateScriptErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere Creates a new script record for your Amazon GameLift Servers Realtime script. Realtime scripts are JavaScript that provide configuration settings and optional custom game logic for your game. The script is deployed when you create a Amazon GameLift Servers Realtime fleet to host your game sessions. Script logic is executed during an active game session. To create a new script record, specify a script name and provide the script file(s). The script files and all dependencies must be zipped into a single file. You can pull the zip file from either of these locations: A locally available directory. Use the ZipFile parameter for this option. An Amazon Simple Storage Service (Amazon S3) bucket under your Amazon Web Services account. Use the StorageLocation parameter for this option. You'll need to have an Identity Access Management (IAM) role that allows the Amazon GameLift Servers service to access your S3 bucket. If the call is successful, a new script record is created with a unique script ID. If the script file is provided as a local file, the file is uploaded to an Amazon GameLift Servers-owned S3 bucket and the script re

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_script(XAmzTargetCreateScript.GAME_LIFT_CREATE_SCRIPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateScriptErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_script(
    XAmzTargetCreateScript.GAME_LIFT_CREATE_SCRIPT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateScriptErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateScriptOrStr](amazon_gamelift/models/enums/x_amz_target_create_script.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateScriptErrorBody](amazon_gamelift/errors/create_script_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateScriptErrorBody](amazon_gamelift/errors/create_script_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_vpc_peering_authorization(x_amz_target: XAmzTargetCreateVpcPeeringAuthorizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateVpcPeeringAuthorizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Requests authorization to create or delete a peer connection between the VPC for your Amazon GameLift Servers fleet and a virtual private cloud (VPC) in your Amazon Web Services account. VPC peering enables the game servers on your fleet to communicate directly with other Amazon Web Services resources. After you've received authorization, use CreateVpcPeeringConnection to establish the peering connection. For more information, see VPC Peering with Amazon GameLift Servers Fleets. You can peer with VPCs that are owned by any Amazon Web Services account you have access to, including the account that you use to manage your Amazon GameLift Servers fleets. You cannot peer with VPCs that are in different Regions. To request authorization to create a connection, call this operation from the Amazon Web Services account with the VPC that you want to peer to your Amazon GameLift Servers fleet. For example, to enable your game servers to retrieve data from a DynamoDB table, use the account that manages that DynamoDB resource. Identify the following values: (1) The ID of the VPC that you want to peer with, and (2) the ID of the Amazon Web Servi

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_vpc_peering_authorization(
    XAmzTargetCreateVpcPeeringAuthorization.GAME_LIFT_CREATE_VPC_PEERING_AUTHORIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcPeeringAuthorizationErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_vpc_peering_authorization(
    XAmzTargetCreateVpcPeeringAuthorization.GAME_LIFT_CREATE_VPC_PEERING_AUTHORIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcPeeringAuthorizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateVpcPeeringAuthorizationOrStr](amazon_gamelift/models/enums/x_amz_target_create_vpc_peering_authorization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateVpcPeeringAuthorizationErrorBody](amazon_gamelift/errors/create_vpc_peering_authorization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateVpcPeeringAuthorizationErrorBody](amazon_gamelift/errors/create_vpc_peering_authorization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_vpc_peering_connection(x_amz_target: XAmzTargetCreateVpcPeeringConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateVpcPeeringConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Establishes a VPC peering connection between a virtual private cloud (VPC) in an Amazon Web Services account with the VPC for your Amazon GameLift Servers fleet. VPC peering enables the game servers on your fleet to communicate directly with other Amazon Web Services resources. You can peer with VPCs in any Amazon Web Services account that you have access to, including the account that you use to manage your Amazon GameLift Servers fleets. You cannot peer with VPCs that are in different Regions. For more information, see VPC Peering with Amazon GameLift Servers Fleets. Before calling this operation to establish the peering connection, you first need to use CreateVpcPeeringAuthorization and identify the VPC you want to peer with. Once the authorization for the specified VPC is issued, you have 24 hours to establish the connection. These two operations handle all tasks necessary to peer the two VPCs, including acceptance, updating routing tables, etc. To establish the connection, call this operation from the Amazon Web Services account that is used to manage the Amazon GameLift Servers fleets. Identify the following values: (1) The I

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.create_vpc_peering_connection(
    XAmzTargetCreateVpcPeeringConnection.GAME_LIFT_CREATE_VPC_PEERING_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcPeeringConnectionErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.create_vpc_peering_connection(
    XAmzTargetCreateVpcPeeringConnection.GAME_LIFT_CREATE_VPC_PEERING_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcPeeringConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateVpcPeeringConnectionOrStr](amazon_gamelift/models/enums/x_amz_target_create_vpc_peering_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateVpcPeeringConnectionErrorBody](amazon_gamelift/errors/create_vpc_peering_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateVpcPeeringConnectionErrorBody](amazon_gamelift/errors/create_vpc_peering_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_alias(x_amz_target: XAmzTargetDeleteAliasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Deletes an alias. This operation removes all record of the alias. Game clients attempting to access a server process using the deleted alias receive an error. To delete an alias, specify the alias ID to be deleted. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.delete_alias(XAmzTargetDeleteAlias.GAME_LIFT_DELETE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAliasErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.delete_alias(XAmzTargetDeleteAlias.GAME_LIFT_DELETE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAliasOrStr](amazon_gamelift/models/enums/x_amz_target_delete_alias.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteAliasErrorBody](amazon_gamelift/errors/delete_alias_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAliasErrorBody](amazon_gamelift/errors/delete_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_build(x_amz_target: XAmzTargetDeleteBuildOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteBuildErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Deletes a build. This operation permanently deletes the build resource and any uploaded build files. Deleting a build does not affect the status of any active fleets using the build, but you can no longer create new fleets with the deleted build. To delete a build, specify the build ID. Learn more Upload a Custom Server Build All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.delete_build(XAmzTargetDeleteBuild.GAME_LIFT_DELETE_BUILD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBuildErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.delete_build(XAmzTargetDeleteBuild.GAME_LIFT_DELETE_BUILD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBuildErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteBuildOrStr](amazon_gamelift/models/enums/x_amz_target_delete_build.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteBuildErrorBody](amazon_gamelift/errors/delete_build_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteBuildErrorBody](amazon_gamelift/errors/delete_build_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_fleet(x_amz_target: XAmzTargetDeleteFleetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteFleetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere Deletes all resources and information related to a fleet and shuts down any currently running fleet instances, including those in remote locations. If the fleet being deleted has a VPC peering connection, you first need to get a valid authorization (good for 24 hours) by calling CreateVpcPeeringAuthorization. You don't need to explicitly delete the VPC peering connection. To delete a fleet, specify the fleet ID to be terminated. During the deletion process, the fleet status is changed to DELETING. When completed, the status switches to TERMINATED and the fleet event FLEET_DELETED is emitted. Learn more Setting up Amazon GameLift Servers Fleets

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.delete_fleet(XAmzTargetDeleteFleet.GAME_LIFT_DELETE_FLEET)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFleetErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.delete_fleet(XAmzTargetDeleteFleet.GAME_LIFT_DELETE_FLEET)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteFleetOrStr](amazon_gamelift/models/enums/x_amz_target_delete_fleet.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteFleetErrorBody](amazon_gamelift/errors/delete_fleet_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteFleetErrorBody](amazon_gamelift/errors/delete_fleet_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_fleet_locations(x_amz_target: XAmzTargetDeleteFleetLocationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteFleetLocationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Removes locations from a multi-location fleet. When deleting a location, all game server processes and all instances that are still active in the location are shut down. To delete fleet locations, identify the fleet ID and provide a list of the locations to be deleted. If successful, GameLift sets the location status to DELETING, and begins to shut down existing server processes and terminate instances in each location being deleted. When completed, the location status changes to TERMINATED. Learn more Setting up Amazon GameLift Servers fleets

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.delete_fleet_locations(
    XAmzTargetDeleteFleetLocations.GAME_LIFT_DELETE_FLEET_LOCATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFleetLocationsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.delete_fleet_locations(
    XAmzTargetDeleteFleetLocations.GAME_LIFT_DELETE_FLEET_LOCATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFleetLocationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteFleetLocationsOrStr](amazon_gamelift/models/enums/x_amz_target_delete_fleet_locations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteFleetLocationsErrorBody](amazon_gamelift/errors/delete_fleet_locations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteFleetLocationsErrorBody](amazon_gamelift/errors/delete_fleet_locations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_game_server_group(x_amz_target: XAmzTargetDeleteGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteGameServerGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Terminates a game server group and permanently deletes the game server group record. You have several options for how these resources are impacted when deleting the game server group. Depending on the type of delete operation selected, this operation might affect these resources: The game server group The corresponding Auto Scaling group All game servers that are currently running in the group To delete a game server group, identify the game server group to delete and specify the type of delete operation to initiate. Game server groups can only be deleted if they are in ACTIVE or ERROR status. If the delete request is successful, a series of operations are kicked off. The game server group status is changed to DELETE_SCHEDULED, which prevents new game servers from being registered and stops automatic scaling activity. Once all game servers in the game server group are deregistered, Amazon GameLift Servers FleetIQ can begin deleting resources. If any of the delete operations fail, the game server group is placed in ERROR status. Amazon GameLift Servers FleetIQ emits delete events to Amazon CloudWatch. Learn more Amazon Gam

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.delete_game_server_group(
    XAmzTargetDeleteGameServerGroup.GAME_LIFT_DELETE_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGameServerGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.delete_game_server_group(
    XAmzTargetDeleteGameServerGroup.GAME_LIFT_DELETE_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGameServerGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteGameServerGroupOrStr](amazon_gamelift/models/enums/x_amz_target_delete_game_server_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteGameServerGroupErrorBody](amazon_gamelift/errors/delete_game_server_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteGameServerGroupErrorBody](amazon_gamelift/errors/delete_game_server_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_game_session_queue(x_amz_target: XAmzTargetDeleteGameSessionQueueOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteGameSessionQueueErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Deletes a game session queue. Once a queue is successfully deleted, unfulfilled StartGameSessionPlacement requests that reference the queue will fail. To delete a queue, specify the queue name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.delete_game_session_queue(
    XAmzTargetDeleteGameSessionQueue.GAME_LIFT_DELETE_GAME_SESSION_QUEUE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGameSessionQueueErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.delete_game_session_queue(
    XAmzTargetDeleteGameSessionQueue.GAME_LIFT_DELETE_GAME_SESSION_QUEUE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGameSessionQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteGameSessionQueueOrStr](amazon_gamelift/models/enums/x_amz_target_delete_game_session_queue.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteGameSessionQueueErrorBody](amazon_gamelift/errors/delete_game_session_queue_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteGameSessionQueueErrorBody](amazon_gamelift/errors/delete_game_session_queue_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_location(x_amz_target: XAmzTargetDeleteLocationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLocationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Anywhere Deletes a custom location. Before deleting a custom location, review any fleets currently using the custom location and deregister the location if it is in use. For more information, see DeregisterCompute.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.delete_location(XAmzTargetDeleteLocation.GAME_LIFT_DELETE_LOCATION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLocationErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.delete_location(
    XAmzTargetDeleteLocation.GAME_LIFT_DELETE_LOCATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLocationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteLocationOrStr](amazon_gamelift/models/enums/x_amz_target_delete_location.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteLocationErrorBody](amazon_gamelift/errors/delete_location_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLocationErrorBody](amazon_gamelift/errors/delete_location_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_matchmaking_configuration(x_amz_target: XAmzTargetDeleteMatchmakingConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteMatchmakingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Permanently removes a FlexMatch matchmaking configuration. To delete, specify the configuration name. A matchmaking configuration cannot be deleted if it is being used in any active matchmaking tickets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.delete_matchmaking_configuration(
    XAmzTargetDeleteMatchmakingConfiguration.GAME_LIFT_DELETE_MATCHMAKING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMatchmakingConfigurationErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.delete_matchmaking_configuration(
    XAmzTargetDeleteMatchmakingConfiguration.GAME_LIFT_DELETE_MATCHMAKING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMatchmakingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteMatchmakingConfigurationOrStr](amazon_gamelift/models/enums/x_amz_target_delete_matchmaking_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteMatchmakingConfigurationErrorBody](amazon_gamelift/errors/delete_matchmaking_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteMatchmakingConfigurationErrorBody](amazon_gamelift/errors/delete_matchmaking_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_matchmaking_rule_set(x_amz_target: XAmzTargetDeleteMatchmakingRuleSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteMatchmakingRuleSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Deletes an existing matchmaking rule set. To delete the rule set, provide the rule set name. Rule sets cannot be deleted if they are currently being used by a matchmaking configuration. Learn more Build a rule set

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.delete_matchmaking_rule_set(
    XAmzTargetDeleteMatchmakingRuleSet.GAME_LIFT_DELETE_MATCHMAKING_RULE_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMatchmakingRuleSetErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.delete_matchmaking_rule_set(
    XAmzTargetDeleteMatchmakingRuleSet.GAME_LIFT_DELETE_MATCHMAKING_RULE_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMatchmakingRuleSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteMatchmakingRuleSetOrStr](amazon_gamelift/models/enums/x_amz_target_delete_matchmaking_rule_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteMatchmakingRuleSetErrorBody](amazon_gamelift/errors/delete_matchmaking_rule_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteMatchmakingRuleSetErrorBody](amazon_gamelift/errors/delete_matchmaking_rule_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_scaling_policy(x_amz_target: XAmzTargetDeleteScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteScalingPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Container Deletes a fleet scaling policy. Once deleted, the policy is no longer in force and Amazon GameLift Servers removes all record of it. To delete a scaling policy, specify both the scaling policy name and the fleet ID it is associated with. To temporarily suspend scaling policies, use StopFleetActions. This operation suspends all policies for the fleet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.delete_scaling_policy(
    XAmzTargetDeleteScalingPolicy.GAME_LIFT_DELETE_SCALING_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScalingPolicyErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.delete_scaling_policy(
    XAmzTargetDeleteScalingPolicy.GAME_LIFT_DELETE_SCALING_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScalingPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteScalingPolicyOrStr](amazon_gamelift/models/enums/x_amz_target_delete_scaling_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteScalingPolicyErrorBody](amazon_gamelift/errors/delete_scaling_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteScalingPolicyErrorBody](amazon_gamelift/errors/delete_scaling_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_script(x_amz_target: XAmzTargetDeleteScriptOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteScriptErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Deletes a Realtime script. This operation permanently deletes the script record. If script files were uploaded, they are also deleted (files stored in an S3 bucket are not deleted). To delete a script, specify the script ID. Before deleting a script, be sure to terminate all fleets that are deployed with the script being deleted. Fleet instances periodically check for script updates, and if the script record no longer exists, the instance will go into an error state and be unable to host game sessions. Learn more Amazon GameLift Servers Amazon GameLift Servers Realtime Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.delete_script(XAmzTargetDeleteScript.GAME_LIFT_DELETE_SCRIPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScriptErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.delete_script(
    XAmzTargetDeleteScript.GAME_LIFT_DELETE_SCRIPT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScriptErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteScriptOrStr](amazon_gamelift/models/enums/x_amz_target_delete_script.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteScriptErrorBody](amazon_gamelift/errors/delete_script_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteScriptErrorBody](amazon_gamelift/errors/delete_script_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_vpc_peering_authorization(x_amz_target: XAmzTargetDeleteVpcPeeringAuthorizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteVpcPeeringAuthorizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Cancels a pending VPC peering authorization for the specified VPC. If you need to delete an existing VPC peering connection, use DeleteVpcPeeringConnection. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.delete_vpc_peering_authorization(
    XAmzTargetDeleteVpcPeeringAuthorization.GAME_LIFT_DELETE_VPC_PEERING_AUTHORIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcPeeringAuthorizationErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.delete_vpc_peering_authorization(
    XAmzTargetDeleteVpcPeeringAuthorization.GAME_LIFT_DELETE_VPC_PEERING_AUTHORIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcPeeringAuthorizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteVpcPeeringAuthorizationOrStr](amazon_gamelift/models/enums/x_amz_target_delete_vpc_peering_authorization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteVpcPeeringAuthorizationErrorBody](amazon_gamelift/errors/delete_vpc_peering_authorization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteVpcPeeringAuthorizationErrorBody](amazon_gamelift/errors/delete_vpc_peering_authorization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_vpc_peering_connection(x_amz_target: XAmzTargetDeleteVpcPeeringConnectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteVpcPeeringConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Removes a VPC peering connection. To delete the connection, you must have a valid authorization for the VPC peering connection that you want to delete. Once a valid authorization exists, call this operation from the Amazon Web Services account that is used to manage the Amazon GameLift Servers fleets. Identify the connection to delete by the connection ID and fleet ID. If successful, the connection is removed. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.delete_vpc_peering_connection(
    XAmzTargetDeleteVpcPeeringConnection.GAME_LIFT_DELETE_VPC_PEERING_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcPeeringConnectionErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.delete_vpc_peering_connection(
    XAmzTargetDeleteVpcPeeringConnection.GAME_LIFT_DELETE_VPC_PEERING_CONNECTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcPeeringConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteVpcPeeringConnectionOrStr](amazon_gamelift/models/enums/x_amz_target_delete_vpc_peering_connection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteVpcPeeringConnectionErrorBody](amazon_gamelift/errors/delete_vpc_peering_connection_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteVpcPeeringConnectionErrorBody](amazon_gamelift/errors/delete_vpc_peering_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deregister_compute(x_amz_target: XAmzTargetDeregisterComputeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeregisterComputeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Anywhere Removes a compute resource from an Anywhere fleet. Deregistered computes can no longer host game sessions through Amazon GameLift Servers. Use this operation with an Anywhere fleet that doesn't use the Amazon GameLift Servers Agent. For Anywhere fleets with the Agent, the Agent handles all compute registry tasks for you. To deregister a compute, call this operation from the compute that's being deregistered and specify the compute name and the fleet ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.deregister_compute(
    XAmzTargetDeregisterCompute.GAME_LIFT_DEREGISTER_COMPUTE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterComputeErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.deregister_compute(
    XAmzTargetDeregisterCompute.GAME_LIFT_DEREGISTER_COMPUTE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterComputeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeregisterComputeOrStr](amazon_gamelift/models/enums/x_amz_target_deregister_compute.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeregisterComputeErrorBody](amazon_gamelift/errors/deregister_compute_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeregisterComputeErrorBody](amazon_gamelift/errors/deregister_compute_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deregister_game_server(x_amz_target: XAmzTargetDeregisterGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeregisterGameServerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Removes the game server from a game server group. As a result of this operation, the deregistered game server can no longer be claimed and will not be returned in a list of active game servers. To deregister a game server, specify the game server group and game server ID. If successful, this operation emits a CloudWatch event with termination timestamp and reason. Learn more Amazon GameLift Servers FleetIQ Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.deregister_game_server(
    XAmzTargetDeregisterGameServer.GAME_LIFT_DEREGISTER_GAME_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterGameServerErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.deregister_game_server(
    XAmzTargetDeregisterGameServer.GAME_LIFT_DEREGISTER_GAME_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterGameServerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeregisterGameServerOrStr](amazon_gamelift/models/enums/x_amz_target_deregister_game_server.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeregisterGameServerErrorBody](amazon_gamelift/errors/deregister_game_server_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeregisterGameServerErrorBody](amazon_gamelift/errors/deregister_game_server_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_alias(x_amz_target: XAmzTargetDescribeAliasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves properties for an alias. This operation returns all alias metadata and settings. To get an alias's target fleet ID only, use ResolveAlias. To get alias properties, specify the alias ID. If successful, the requested alias record is returned. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_alias(XAmzTargetDescribeAlias.GAME_LIFT_DESCRIBE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAliasErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_alias(
    XAmzTargetDescribeAlias.GAME_LIFT_DESCRIBE_ALIAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAliasOrStr](amazon_gamelift/models/enums/x_amz_target_describe_alias.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeAliasErrorBody](amazon_gamelift/errors/describe_alias_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAliasErrorBody](amazon_gamelift/errors/describe_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_build(x_amz_target: XAmzTargetDescribeBuildOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeBuildErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Retrieves properties for a custom game build. To request a build resource, specify a build ID. If successful, an object containing the build properties is returned. Learn more Upload a Custom Server Build All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_build(XAmzTargetDescribeBuild.GAME_LIFT_DESCRIBE_BUILD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBuildErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_build(
    XAmzTargetDescribeBuild.GAME_LIFT_DESCRIBE_BUILD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBuildErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeBuildOrStr](amazon_gamelift/models/enums/x_amz_target_describe_build.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeBuildErrorBody](amazon_gamelift/errors/describe_build_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeBuildErrorBody](amazon_gamelift/errors/describe_build_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_compute(x_amz_target: XAmzTargetDescribeComputeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeComputeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves properties for a specific compute resource in an Amazon GameLift Servers fleet. You can list all computes in a fleet by calling ListCompute. Request options Provide the fleet ID and compute name. The compute name varies depending on the type of fleet. For a compute in a managed EC2 fleet, provide an instance ID. Each instance in the fleet is a compute. For a compute in a managed container fleet, provide a compute name. In a container fleet, each game server container group on a fleet instance is assigned a compute name. For a compute in an Anywhere fleet, provide a registered compute name. Anywhere fleet computes are created when you register a hosting resource with the fleet. Results If successful, this operation returns details for the requested compute resource. Depending on the fleet's compute type, the result includes the following information: For a managed EC2 fleet, this operation returns information about the EC2 instance. For an Anywhere fleet, this operation returns information about the registered compute.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_compute(XAmzTargetDescribeCompute.GAME_LIFT_DESCRIBE_COMPUTE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComputeErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_compute(
    XAmzTargetDescribeCompute.GAME_LIFT_DESCRIBE_COMPUTE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComputeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeComputeOrStr](amazon_gamelift/models/enums/x_amz_target_describe_compute.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeComputeErrorBody](amazon_gamelift/errors/describe_compute_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeComputeErrorBody](amazon_gamelift/errors/describe_compute_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_ec2_instance_limits(x_amz_target: XAmzTargetDescribeEc2InstanceLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEc2InstanceLimitsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Retrieves the instance limits and current utilization for an Amazon Web Services Region or location. Instance limits control the number of instances, per instance type, per location, that your Amazon Web Services account can use. Learn more at Amazon EC2 Instance Types. The information returned includes the maximum number of instances allowed and your account's current usage across all fleets. This information can affect your ability to scale your Amazon GameLift Servers fleets. You can request a limit increase for your account by using the Service limits page in the Amazon GameLift Servers console. Instance limits differ based on whether the instances are deployed in a fleet's home Region or in a remote location. For remote locations, limits also differ based on the combination of home Region and remote location. All requests must specify an Amazon Web Services Region (either explicitly or as your default settings). To get the limit for a remote location, you must also specify the location. To learn more about how Amazon GameLift Servers handles locations, see Amazon GameLift Servers service locations. For example, the following r

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_ec2_instance_limits(
    XAmzTargetDescribeEc2InstanceLimits.GAME_LIFT_DESCRIBE_EC2_INSTANCE_LIMITS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEc2InstanceLimitsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_ec2_instance_limits(
    XAmzTargetDescribeEc2InstanceLimits.GAME_LIFT_DESCRIBE_EC2_INSTANCE_LIMITS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEc2InstanceLimitsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEc2InstanceLimitsOrStr](amazon_gamelift/models/enums/x_amz_target_describe_ec2_instance_limits.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeEc2InstanceLimitsErrorBody](amazon_gamelift/errors/describe_ec2_instance_limits_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEc2InstanceLimitsErrorBody](amazon_gamelift/errors/describe_ec2_instance_limits_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_attributes(x_amz_target: XAmzTargetDescribeFleetAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere Retrieves core fleet-wide properties for fleets in an Amazon Web Services Region. Properties include the computing hardware and deployment configuration for instances in the fleet. You can use this operation in the following ways: To get attributes for specific fleets, provide a list of fleet IDs or fleet ARNs. To get attributes for all fleets, do not provide a fleet identifier. When requesting attributes for multiple fleets, use the pagination parameters to retrieve results as a set of sequential pages. If successful, a FleetAttributes object is returned for each fleet requested, unless the fleet identifier is not found. Some API operations limit the number of fleet IDs that are allowed in one request. If a request exceeds this limit, the request fails and the error message contains the maximum allowed number. Learn more Setting up Amazon GameLift Servers fleets

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_fleet_attributes(
    XAmzTargetDescribeFleetAttributes.GAME_LIFT_DESCRIBE_FLEET_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetAttributesErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_fleet_attributes(
    XAmzTargetDescribeFleetAttributes.GAME_LIFT_DESCRIBE_FLEET_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetAttributesOrStr](amazon_gamelift/models/enums/x_amz_target_describe_fleet_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeFleetAttributesErrorBody](amazon_gamelift/errors/describe_fleet_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetAttributesErrorBody](amazon_gamelift/errors/describe_fleet_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_capacity(x_amz_target: XAmzTargetDescribeFleetCapacityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetCapacityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Container Retrieves the resource capacity settings for one or more fleets. For a container fleet, this operation also returns counts for game server container groups. With multi-location fleets, this operation retrieves data for the fleet's home Region only. To retrieve capacity for remote locations, see https://docs.aws.amazon.com/gamelift/latest/apireference/API_DescribeFleetLocationCapacity.html. This operation can be used in the following ways: To get capacity data for one or more specific fleets, provide a list of fleet IDs or fleet ARNs. To get capacity data for all fleets, do not provide a fleet identifier. When requesting multiple fleets, use the pagination parameters to retrieve results as a set of sequential pages. If successful, a FleetCapacity object is returned for each requested fleet ID. Each FleetCapacity object includes a Location property, which is set to the fleet's home Region. Capacity values are returned only for fleets that currently exist. Some API operations may limit the number of fleet IDs that are allowed in one request. If a request exceeds this limit, the request fails and the error message includes t

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_fleet_capacity(
    XAmzTargetDescribeFleetCapacity.GAME_LIFT_DESCRIBE_FLEET_CAPACITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetCapacityErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_fleet_capacity(
    XAmzTargetDescribeFleetCapacity.GAME_LIFT_DESCRIBE_FLEET_CAPACITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetCapacityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetCapacityOrStr](amazon_gamelift/models/enums/x_amz_target_describe_fleet_capacity.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeFleetCapacityErrorBody](amazon_gamelift/errors/describe_fleet_capacity_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetCapacityErrorBody](amazon_gamelift/errors/describe_fleet_capacity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_events(x_amz_target: XAmzTargetDescribeFleetEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves entries from a fleet's event log. Fleet events are initiated by changes in status, such as during fleet creation and termination, changes in capacity, etc. If a fleet has multiple locations, events are also initiated by changes to status and capacity in remote locations. You can specify a time range to limit the result set. Use the pagination parameters to retrieve results as a set of sequential pages. If successful, a collection of event log entries matching the request are returned. Learn more Setting up Amazon GameLift Servers fleets

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_fleet_events(
    XAmzTargetDescribeFleetEvents.GAME_LIFT_DESCRIBE_FLEET_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetEventsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_fleet_events(
    XAmzTargetDescribeFleetEvents.GAME_LIFT_DESCRIBE_FLEET_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetEventsOrStr](amazon_gamelift/models/enums/x_amz_target_describe_fleet_events.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeFleetEventsErrorBody](amazon_gamelift/errors/describe_fleet_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetEventsErrorBody](amazon_gamelift/errors/describe_fleet_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_location_attributes(x_amz_target: XAmzTargetDescribeFleetLocationAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetLocationAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves information on a fleet's remote locations, including life-cycle status and any suspended fleet activity. This operation can be used in the following ways: To get data for specific locations, provide a fleet identifier and a list of locations. Location data is returned in the order that it is requested. To get data for all locations, provide a fleet identifier only. Location data is returned in no particular order. When requesting attributes for multiple locations, use the pagination parameters to retrieve results as a set of sequential pages. If successful, a LocationAttributes object is returned for each requested location. If the fleet does not have a requested location, no information is returned. Learn more Setting up Amazon GameLift Servers fleets Amazon GameLift Servers service locations for managed hosting

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_fleet_location_attributes(
    XAmzTargetDescribeFleetLocationAttributes.GAME_LIFT_DESCRIBE_FLEET_LOCATION_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetLocationAttributesErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_fleet_location_attributes(
    XAmzTargetDescribeFleetLocationAttributes.GAME_LIFT_DESCRIBE_FLEET_LOCATION_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetLocationAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetLocationAttributesOrStr](amazon_gamelift/models/enums/x_amz_target_describe_fleet_location_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeFleetLocationAttributesErrorBody](amazon_gamelift/errors/describe_fleet_location_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetLocationAttributesErrorBody](amazon_gamelift/errors/describe_fleet_location_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_location_capacity(x_amz_target: XAmzTargetDescribeFleetLocationCapacityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetLocationCapacityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves the resource capacity settings for a fleet location. The data returned includes the current capacity (number of EC2 instances) and some scaling settings for the requested fleet location. For a managed container fleet, this operation also returns counts for game server container groups. Use this operation to retrieve capacity information for a fleet's remote location or home Region (you can also retrieve home Region capacity by calling DescribeFleetCapacity). To retrieve capacity data, identify a fleet and location. If successful, a FleetCapacity object is returned for the requested fleet location. Learn more Setting up Amazon GameLift Servers fleets Amazon GameLift Servers service locations for managed hosting GameLift metrics for fleets

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_fleet_location_capacity(
    XAmzTargetDescribeFleetLocationCapacity.GAME_LIFT_DESCRIBE_FLEET_LOCATION_CAPACITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetLocationCapacityErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_fleet_location_capacity(
    XAmzTargetDescribeFleetLocationCapacity.GAME_LIFT_DESCRIBE_FLEET_LOCATION_CAPACITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetLocationCapacityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetLocationCapacityOrStr](amazon_gamelift/models/enums/x_amz_target_describe_fleet_location_capacity.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeFleetLocationCapacityErrorBody](amazon_gamelift/errors/describe_fleet_location_capacity_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetLocationCapacityErrorBody](amazon_gamelift/errors/describe_fleet_location_capacity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_location_utilization(x_amz_target: XAmzTargetDescribeFleetLocationUtilizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetLocationUtilizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere Retrieves current usage data for a fleet location. Utilization data provides a snapshot of current game hosting activity at the requested location. Use this operation to retrieve utilization information for a fleet's remote location or home Region (you can also retrieve home Region utilization by calling DescribeFleetUtilization). To retrieve utilization data, identify a fleet and location. If successful, a FleetUtilization object is returned for the requested fleet location. Learn more Setting up Amazon GameLift Servers fleets Amazon GameLift Servers service locations for managed hosting GameLift metrics for fleets

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_fleet_location_utilization(
    XAmzTargetDescribeFleetLocationUtilization.GAME_LIFT_DESCRIBE_FLEET_LOCATION_UTILIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetLocationUtilizationErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_fleet_location_utilization(
    XAmzTargetDescribeFleetLocationUtilization.GAME_LIFT_DESCRIBE_FLEET_LOCATION_UTILIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetLocationUtilizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetLocationUtilizationOrStr](amazon_gamelift/models/enums/x_amz_target_describe_fleet_location_utilization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeFleetLocationUtilizationErrorBody](amazon_gamelift/errors/describe_fleet_location_utilization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetLocationUtilizationErrorBody](amazon_gamelift/errors/describe_fleet_location_utilization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_port_settings(x_amz_target: XAmzTargetDescribeFleetPortSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetPortSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Retrieves a fleet's inbound connection permissions. Connection permissions specify IP addresses and port settings that incoming traffic can use to access server processes in the fleet. Game server processes that are running in the fleet must use a port that falls within this range. Use this operation in the following ways: To retrieve the port settings for a fleet, identify the fleet's unique identifier. To check the status of recent updates to a fleet remote location, specify the fleet ID and a location. Port setting updates can take time to propagate across all locations. If successful, a set of IpPermission objects is returned for the requested fleet ID. When specifying a location, this operation returns a pending status. If the requested fleet has been deleted, the result set is empty. Learn more Setting up Amazon GameLift Servers fleets

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_fleet_port_settings(
    XAmzTargetDescribeFleetPortSettings.GAME_LIFT_DESCRIBE_FLEET_PORT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetPortSettingsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_fleet_port_settings(
    XAmzTargetDescribeFleetPortSettings.GAME_LIFT_DESCRIBE_FLEET_PORT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetPortSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetPortSettingsOrStr](amazon_gamelift/models/enums/x_amz_target_describe_fleet_port_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeFleetPortSettingsErrorBody](amazon_gamelift/errors/describe_fleet_port_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetPortSettingsErrorBody](amazon_gamelift/errors/describe_fleet_port_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_utilization(x_amz_target: XAmzTargetDescribeFleetUtilizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetUtilizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Retrieves utilization statistics for one or more fleets. Utilization data provides a snapshot of how the fleet's hosting resources are currently being used. For fleets with remote locations, this operation retrieves data for the fleet's home Region only. See DescribeFleetLocationUtilization to get utilization statistics for a fleet's remote locations. This operation can be used in the following ways: To get utilization data for one or more specific fleets, provide a list of fleet IDs or fleet ARNs. To get utilization data for all fleets, do not provide a fleet identifier. When requesting multiple fleets, use the pagination parameters to retrieve results as a set of sequential pages. If successful, a FleetUtilization object is returned for each requested fleet ID, unless the fleet identifier is not found. Each fleet utilization object includes a Location property, which is set to the fleet's home Region. Some API operations may limit the number of fleet IDs allowed in one request. If a request exceeds this limit, the request fails and the error message includes the maximum allowed. Learn more Setting up Amazon GameLift Servers Fleet

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_fleet_utilization(
    XAmzTargetDescribeFleetUtilization.GAME_LIFT_DESCRIBE_FLEET_UTILIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetUtilizationErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_fleet_utilization(
    XAmzTargetDescribeFleetUtilization.GAME_LIFT_DESCRIBE_FLEET_UTILIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetUtilizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetUtilizationOrStr](amazon_gamelift/models/enums/x_amz_target_describe_fleet_utilization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeFleetUtilizationErrorBody](amazon_gamelift/errors/describe_fleet_utilization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetUtilizationErrorBody](amazon_gamelift/errors/describe_fleet_utilization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_game_server(x_amz_target: XAmzTargetDescribeGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGameServerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Retrieves information for a registered game server. Information includes game server status, health check info, and the instance that the game server is running on. To retrieve game server information, specify the game server ID. If successful, the requested game server object is returned. Learn more Amazon GameLift Servers FleetIQ Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_game_server(
    XAmzTargetDescribeGameServer.GAME_LIFT_DESCRIBE_GAME_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameServerErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_game_server(
    XAmzTargetDescribeGameServer.GAME_LIFT_DESCRIBE_GAME_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameServerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGameServerOrStr](amazon_gamelift/models/enums/x_amz_target_describe_game_server.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeGameServerErrorBody](amazon_gamelift/errors/describe_game_server_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGameServerErrorBody](amazon_gamelift/errors/describe_game_server_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_game_server_group(x_amz_target: XAmzTargetDescribeGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGameServerGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Retrieves information on a game server group. This operation returns only properties related to Amazon GameLift Servers FleetIQ. To view or update properties for the corresponding Auto Scaling group, such as launch template, auto scaling policies, and maximum/minimum group size, access the Auto Scaling group directly. To get attributes for a game server group, provide a group name or ARN value. If successful, a GameServerGroup object is returned. Learn more Amazon GameLift Servers FleetIQ Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_game_server_group(
    XAmzTargetDescribeGameServerGroup.GAME_LIFT_DESCRIBE_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameServerGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_game_server_group(
    XAmzTargetDescribeGameServerGroup.GAME_LIFT_DESCRIBE_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameServerGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGameServerGroupOrStr](amazon_gamelift/models/enums/x_amz_target_describe_game_server_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeGameServerGroupErrorBody](amazon_gamelift/errors/describe_game_server_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGameServerGroupErrorBody](amazon_gamelift/errors/describe_game_server_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_game_server_instances(x_amz_target: XAmzTargetDescribeGameServerInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGameServerInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Retrieves status information about the Amazon EC2 instances associated with a Amazon GameLift Servers FleetIQ game server group. Use this operation to detect when instances are active or not available to host new game servers. To request status for all instances in the game server group, provide a game server group ID only. To request status for specific instances, provide the game server group ID and one or more instance IDs. Use the pagination parameters to retrieve results in sequential segments. If successful, a collection of GameServerInstance objects is returned. This operation is not designed to be called with every game server claim request; this practice can cause you to exceed your API limit, which results in errors. Instead, as a best practice, cache the results and refresh your cache no more than once every 10 seconds. Learn more Amazon GameLift Servers FleetIQ Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_game_server_instances(
    XAmzTargetDescribeGameServerInstances.GAME_LIFT_DESCRIBE_GAME_SERVER_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameServerInstancesErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_game_server_instances(
    XAmzTargetDescribeGameServerInstances.GAME_LIFT_DESCRIBE_GAME_SERVER_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameServerInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGameServerInstancesOrStr](amazon_gamelift/models/enums/x_amz_target_describe_game_server_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeGameServerInstancesErrorBody](amazon_gamelift/errors/describe_game_server_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGameServerInstancesErrorBody](amazon_gamelift/errors/describe_game_server_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_game_session_details(x_amz_target: XAmzTargetDescribeGameSessionDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGameSessionDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves additional game session properties, including the game session protection policy in force, for a set of one or more game sessions in a specific fleet location. You can optionally filter the results by current game session status. This operation can be used in the following ways: To retrieve details for all game sessions that are currently running on all locations in a fleet, provide a fleet or alias ID, with an optional status filter. This approach returns details from the fleet's home Region and all remote locations. To retrieve details for all game sessions that are currently running on a specific fleet location, provide a fleet or alias ID and a location name, with optional status filter. The location can be the fleet's home Region or any remote location. To retrieve details for a specific game session, provide the game session ID. This approach looks for the game session ID in all fleets that reside in the Amazon Web Services Region defined in the request. Use the pagination parameters to retrieve results as a set of sequential pages. If successful, a GameSessionDetail object is returned for each

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_game_session_details(
    XAmzTargetDescribeGameSessionDetails.GAME_LIFT_DESCRIBE_GAME_SESSION_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameSessionDetailsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_game_session_details(
    XAmzTargetDescribeGameSessionDetails.GAME_LIFT_DESCRIBE_GAME_SESSION_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameSessionDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGameSessionDetailsOrStr](amazon_gamelift/models/enums/x_amz_target_describe_game_session_details.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeGameSessionDetailsErrorBody](amazon_gamelift/errors/describe_game_session_details_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGameSessionDetailsErrorBody](amazon_gamelift/errors/describe_game_session_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_game_session_placement(x_amz_target: XAmzTargetDescribeGameSessionPlacementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGameSessionPlacementErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves information, including current status, about a game session placement request. To get game session placement details, specify the placement ID. This operation is not designed to be continually called to track game session status. This practice can cause you to exceed your API limit, which results in errors. Instead, you must configure an Amazon Simple Notification Service (SNS) topic to receive notifications from FlexMatch or queues. Continuously polling with DescribeGameSessionPlacement should only be used for games in development with low game session usage. For a reference implementation of event-based game session placement tracking, see Event-based game session placement guidance in the Amazon GameLift Toolkit.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_game_session_placement(
    XAmzTargetDescribeGameSessionPlacement.GAME_LIFT_DESCRIBE_GAME_SESSION_PLACEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameSessionPlacementErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_game_session_placement(
    XAmzTargetDescribeGameSessionPlacement.GAME_LIFT_DESCRIBE_GAME_SESSION_PLACEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameSessionPlacementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGameSessionPlacementOrStr](amazon_gamelift/models/enums/x_amz_target_describe_game_session_placement.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeGameSessionPlacementErrorBody](amazon_gamelift/errors/describe_game_session_placement_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGameSessionPlacementErrorBody](amazon_gamelift/errors/describe_game_session_placement_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_game_session_queues(x_amz_target: XAmzTargetDescribeGameSessionQueuesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGameSessionQueuesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves the properties for one or more game session queues. When requesting multiple queues, use the pagination parameters to retrieve results as a set of sequential pages. When specifying a list of queues, objects are returned only for queues that currently exist in the Region. Learn more View Your Queues

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_game_session_queues(
    XAmzTargetDescribeGameSessionQueues.GAME_LIFT_DESCRIBE_GAME_SESSION_QUEUES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameSessionQueuesErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_game_session_queues(
    XAmzTargetDescribeGameSessionQueues.GAME_LIFT_DESCRIBE_GAME_SESSION_QUEUES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameSessionQueuesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGameSessionQueuesOrStr](amazon_gamelift/models/enums/x_amz_target_describe_game_session_queues.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeGameSessionQueuesErrorBody](amazon_gamelift/errors/describe_game_session_queues_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGameSessionQueuesErrorBody](amazon_gamelift/errors/describe_game_session_queues_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_game_sessions(x_amz_target: XAmzTargetDescribeGameSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGameSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves a set of one or more game sessions in a specific fleet location. You can optionally filter the results by current game session status. This operation can be used in the following ways: To retrieve all game sessions that are currently running on all locations in a fleet, provide a fleet or alias ID, with an optional status filter. This approach returns all game sessions in the fleet's home Region and all remote locations. To retrieve all game sessions that are currently running on a specific fleet location, provide a fleet or alias ID and a location name, with optional status filter. The location can be the fleet's home Region or any remote location. To retrieve a specific game session, provide the game session ID. This approach looks for the game session ID in all fleets that reside in the Amazon Web Services Region defined in the request. Use the pagination parameters to retrieve results as a set of sequential pages. If successful, a GameSession object is returned for each game session that matches the request. This operation is not designed to be continually called to track game session status. This

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_game_sessions(
    XAmzTargetDescribeGameSessions.GAME_LIFT_DESCRIBE_GAME_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameSessionsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_game_sessions(
    XAmzTargetDescribeGameSessions.GAME_LIFT_DESCRIBE_GAME_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGameSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGameSessionsOrStr](amazon_gamelift/models/enums/x_amz_target_describe_game_sessions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeGameSessionsErrorBody](amazon_gamelift/errors/describe_game_sessions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGameSessionsErrorBody](amazon_gamelift/errors/describe_game_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_instances(x_amz_target: XAmzTargetDescribeInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeInstancesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Container Retrieves information about the EC2 instances in an Amazon GameLift Servers managed fleet, including instance ID, connection data, and status. You can use this operation with a multi-location fleet to get location-specific instance information. As an alternative, use the operations https://docs.aws.amazon.com/gamelift/latest/apireference/API_ListCompute and https://docs.aws.amazon.com/gamelift/latest/apireference/API_DescribeCompute to retrieve information for compute resources, including EC2 and Anywhere fleets. You can call this operation in the following ways: To get information on all instances in a fleet's home Region, specify the fleet ID. To get information on all instances in a fleet's remote location, specify the fleet ID and location name. To get information on a specific instance in a fleet, specify the fleet ID and instance ID. Use the pagination parameters to retrieve results as a set of sequential pages. If successful, this operation returns Instance objects for each requested instance, listed in no particular order. If you call this operation for an Anywhere fleet, you receive an InvalidRequestException. L

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_instances(
    XAmzTargetDescribeInstances.GAME_LIFT_DESCRIBE_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInstancesErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_instances(
    XAmzTargetDescribeInstances.GAME_LIFT_DESCRIBE_INSTANCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeInstancesOrStr](amazon_gamelift/models/enums/x_amz_target_describe_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeInstancesErrorBody](amazon_gamelift/errors/describe_instances_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeInstancesErrorBody](amazon_gamelift/errors/describe_instances_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_matchmaking(x_amz_target: XAmzTargetDescribeMatchmakingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMatchmakingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves one or more matchmaking tickets. Use this operation to retrieve ticket information, including--after a successful match is made--connection information for the resulting new game session. To request matchmaking tickets, provide a list of up to 10 ticket IDs. If the request is successful, a ticket object is returned for each requested ID that currently exists. This operation is not designed to be continually called to track matchmaking ticket status. This practice can cause you to exceed your API limit, which results in errors. Instead, as a best practice, set up an Amazon Simple Notification Service to receive notifications, and provide the topic ARN in the matchmaking configuration. Learn more Add FlexMatch to a game client Set Up FlexMatch event notification

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_matchmaking(
    XAmzTargetDescribeMatchmaking.GAME_LIFT_DESCRIBE_MATCHMAKING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMatchmakingErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_matchmaking(
    XAmzTargetDescribeMatchmaking.GAME_LIFT_DESCRIBE_MATCHMAKING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMatchmakingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeMatchmakingOrStr](amazon_gamelift/models/enums/x_amz_target_describe_matchmaking.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeMatchmakingErrorBody](amazon_gamelift/errors/describe_matchmaking_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMatchmakingErrorBody](amazon_gamelift/errors/describe_matchmaking_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_matchmaking_configurations(x_amz_target: XAmzTargetDescribeMatchmakingConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMatchmakingConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves the details of FlexMatch matchmaking configurations. This operation offers the following options: (1) retrieve all matchmaking configurations, (2) retrieve configurations for a specified list, or (3) retrieve all configurations that use a specified rule set name. When requesting multiple items, use the pagination parameters to retrieve results as a set of sequential pages. If successful, a configuration is returned for each requested name. When specifying a list of names, only configurations that currently exist are returned. Learn more Setting up FlexMatch matchmakers

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_matchmaking_configurations(
    XAmzTargetDescribeMatchmakingConfigurations.GAME_LIFT_DESCRIBE_MATCHMAKING_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMatchmakingConfigurationsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_matchmaking_configurations(
    XAmzTargetDescribeMatchmakingConfigurations.GAME_LIFT_DESCRIBE_MATCHMAKING_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMatchmakingConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeMatchmakingConfigurationsOrStr](amazon_gamelift/models/enums/x_amz_target_describe_matchmaking_configurations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeMatchmakingConfigurationsErrorBody](amazon_gamelift/errors/describe_matchmaking_configurations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMatchmakingConfigurationsErrorBody](amazon_gamelift/errors/describe_matchmaking_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_matchmaking_rule_sets(x_amz_target: XAmzTargetDescribeMatchmakingRuleSetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeMatchmakingRuleSetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves the details for FlexMatch matchmaking rule sets. You can request all existing rule sets for the Region, or provide a list of one or more rule set names. When requesting multiple items, use the pagination parameters to retrieve results as a set of sequential pages. If successful, a rule set is returned for each requested name. Learn more Build a rule set

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_matchmaking_rule_sets(
    XAmzTargetDescribeMatchmakingRuleSets.GAME_LIFT_DESCRIBE_MATCHMAKING_RULE_SETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMatchmakingRuleSetsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_matchmaking_rule_sets(
    XAmzTargetDescribeMatchmakingRuleSets.GAME_LIFT_DESCRIBE_MATCHMAKING_RULE_SETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMatchmakingRuleSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeMatchmakingRuleSetsOrStr](amazon_gamelift/models/enums/x_amz_target_describe_matchmaking_rule_sets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeMatchmakingRuleSetsErrorBody](amazon_gamelift/errors/describe_matchmaking_rule_sets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeMatchmakingRuleSetsErrorBody](amazon_gamelift/errors/describe_matchmaking_rule_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_player_sessions(x_amz_target: XAmzTargetDescribePlayerSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribePlayerSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves properties for one or more player sessions. This action can be used in the following ways: To retrieve a specific player session, provide the player session ID only. To retrieve all player sessions in a game session, provide the game session ID only. To retrieve all player sessions for a specific player, provide a player ID only. To request player sessions, specify either a player session ID, game session ID, or player ID. You can filter this request by player session status. If you provide a specific PlayerSessionId or PlayerId, Amazon GameLift Servers ignores the filter criteria. Use the pagination parameters to retrieve results as a set of sequential pages. If successful, a PlayerSession object is returned for each session that matches the request. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_player_sessions(
    XAmzTargetDescribePlayerSessions.GAME_LIFT_DESCRIBE_PLAYER_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePlayerSessionsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_player_sessions(
    XAmzTargetDescribePlayerSessions.GAME_LIFT_DESCRIBE_PLAYER_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePlayerSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribePlayerSessionsOrStr](amazon_gamelift/models/enums/x_amz_target_describe_player_sessions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribePlayerSessionsErrorBody](amazon_gamelift/errors/describe_player_sessions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribePlayerSessionsErrorBody](amazon_gamelift/errors/describe_player_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_runtime_configuration(x_amz_target: XAmzTargetDescribeRuntimeConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRuntimeConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Retrieves a fleet's runtime configuration settings. The runtime configuration determines which server processes run, and how, on computes in the fleet. For managed EC2 fleets, the runtime configuration describes server processes that run on each fleet instance. You can update a fleet's runtime configuration at any time using UpdateRuntimeConfiguration. To get the current runtime configuration for a fleet, provide the fleet ID. If successful, a RuntimeConfiguration object is returned for the requested fleet. If the requested fleet has been deleted, the result set is empty. Learn more Setting up Amazon GameLift Servers fleets Running multiple processes on a fleet

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_runtime_configuration(
    XAmzTargetDescribeRuntimeConfiguration.GAME_LIFT_DESCRIBE_RUNTIME_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRuntimeConfigurationErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_runtime_configuration(
    XAmzTargetDescribeRuntimeConfiguration.GAME_LIFT_DESCRIBE_RUNTIME_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRuntimeConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRuntimeConfigurationOrStr](amazon_gamelift/models/enums/x_amz_target_describe_runtime_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeRuntimeConfigurationErrorBody](amazon_gamelift/errors/describe_runtime_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRuntimeConfigurationErrorBody](amazon_gamelift/errors/describe_runtime_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_scaling_policies(x_amz_target: XAmzTargetDescribeScalingPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeScalingPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Container Retrieves all scaling policies applied to a fleet. To get a fleet's scaling policies, specify the fleet ID. You can filter this request by policy status, such as to retrieve only active scaling policies. Use the pagination parameters to retrieve results as a set of sequential pages. If successful, set of ScalingPolicy objects is returned for the fleet. A fleet may have all of its scaling policies suspended. This operation does not affect the status of the scaling policies, which remains ACTIVE.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_scaling_policies(
    XAmzTargetDescribeScalingPolicies.GAME_LIFT_DESCRIBE_SCALING_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScalingPoliciesErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_scaling_policies(
    XAmzTargetDescribeScalingPolicies.GAME_LIFT_DESCRIBE_SCALING_POLICIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScalingPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeScalingPoliciesOrStr](amazon_gamelift/models/enums/x_amz_target_describe_scaling_policies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeScalingPoliciesErrorBody](amazon_gamelift/errors/describe_scaling_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeScalingPoliciesErrorBody](amazon_gamelift/errors/describe_scaling_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_script(x_amz_target: XAmzTargetDescribeScriptOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeScriptErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Retrieves properties for a Realtime script. To request a script record, specify the script ID. If successful, an object containing the script properties is returned. Learn more Amazon GameLift Servers Amazon GameLift Servers Realtime Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_script(XAmzTargetDescribeScript.GAME_LIFT_DESCRIBE_SCRIPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScriptErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_script(
    XAmzTargetDescribeScript.GAME_LIFT_DESCRIBE_SCRIPT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScriptErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeScriptOrStr](amazon_gamelift/models/enums/x_amz_target_describe_script.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeScriptErrorBody](amazon_gamelift/errors/describe_script_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeScriptErrorBody](amazon_gamelift/errors/describe_script_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_vpc_peering_authorizations(x_amz_target: XAmzTargetDescribeVpcPeeringAuthorizationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeVpcPeeringAuthorizationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Retrieves valid VPC peering authorizations that are pending for the Amazon Web Services account. This operation returns all VPC peering authorizations and requests for peering. This includes those initiated and received by this account. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_vpc_peering_authorizations(
    XAmzTargetDescribeVpcPeeringAuthorizations.GAME_LIFT_DESCRIBE_VPC_PEERING_AUTHORIZATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVpcPeeringAuthorizationsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_vpc_peering_authorizations(
    XAmzTargetDescribeVpcPeeringAuthorizations.GAME_LIFT_DESCRIBE_VPC_PEERING_AUTHORIZATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVpcPeeringAuthorizationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeVpcPeeringAuthorizationsOrStr](amazon_gamelift/models/enums/x_amz_target_describe_vpc_peering_authorizations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeVpcPeeringAuthorizationsErrorBody](amazon_gamelift/errors/describe_vpc_peering_authorizations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeVpcPeeringAuthorizationsErrorBody](amazon_gamelift/errors/describe_vpc_peering_authorizations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_vpc_peering_connections(x_amz_target: XAmzTargetDescribeVpcPeeringConnectionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeVpcPeeringConnectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Retrieves information on VPC peering connections. Use this operation to get peering information for all fleets or for one specific fleet ID. To retrieve connection information, call this operation from the Amazon Web Services account that is used to manage the Amazon GameLift Servers fleets. Specify a fleet ID or leave the parameter empty to retrieve all connection records. If successful, the retrieved information includes both active and pending connections. Active connections identify the IpV4 CIDR block that the VPC uses to connect. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.describe_vpc_peering_connections(
    XAmzTargetDescribeVpcPeeringConnections.GAME_LIFT_DESCRIBE_VPC_PEERING_CONNECTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVpcPeeringConnectionsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.describe_vpc_peering_connections(
    XAmzTargetDescribeVpcPeeringConnections.GAME_LIFT_DESCRIBE_VPC_PEERING_CONNECTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeVpcPeeringConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeVpcPeeringConnectionsOrStr](amazon_gamelift/models/enums/x_amz_target_describe_vpc_peering_connections.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeVpcPeeringConnectionsErrorBody](amazon_gamelift/errors/describe_vpc_peering_connections_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeVpcPeeringConnectionsErrorBody](amazon_gamelift/errors/describe_vpc_peering_connections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_compute_access(x_amz_target: XAmzTargetGetComputeAccessOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetComputeAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Container Requests authorization to remotely connect to a hosting resource in a Amazon GameLift Servers managed fleet. This operation is not used with Amazon GameLift Servers Anywhere fleets. Request options Provide the fleet ID and compute name. The compute name varies depending on the type of fleet. For a compute in a managed EC2 fleet, provide an instance ID. Each instance in the fleet is a compute. For a compute in a managed container fleet, provide a compute name. In a container fleet, each game server container group on a fleet instance is assigned a compute name. Results If successful, this operation returns a set of temporary Amazon Web Services credentials, including a two-part access key and a session token. With a managed EC2 fleet (where compute type is EC2), use these credentials with Amazon EC2 Systems Manager (SSM) to start a session with the compute. For more details, see Starting a session (CLI) in the Amazon EC2 Systems Manager User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.get_compute_access(
    XAmzTargetGetComputeAccess.GAME_LIFT_GET_COMPUTE_ACCESS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComputeAccessErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.get_compute_access(
    XAmzTargetGetComputeAccess.GAME_LIFT_GET_COMPUTE_ACCESS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComputeAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetComputeAccessOrStr](amazon_gamelift/models/enums/x_amz_target_get_compute_access.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [GetComputeAccessErrorBody](amazon_gamelift/errors/get_compute_access_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetComputeAccessErrorBody](amazon_gamelift/errors/get_compute_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_compute_auth_token(x_amz_target: XAmzTargetGetComputeAuthTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetComputeAuthTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Requests an authentication token from Amazon GameLift Servers for a compute resource in an Amazon GameLift Servers fleet. Game servers that are running on the compute use this token to communicate with the Amazon GameLift Servers service, such as when calling the Amazon GameLift Servers server SDK action InitSDK(). Authentication tokens are valid for a limited time span, so you need to request a fresh token before the current token expires. Request options For managed EC2 fleets (compute type EC2), auth token retrieval and refresh is handled automatically. All game servers that are running on all fleet instances have access to a valid auth token. For Anywhere fleets (compute type ANYWHERE), if you're using the Amazon GameLift Servers Agent, auth token retrieval and refresh is handled automatically for any compute where the Agent is running. If you're not using the Agent, create a mechanism to retrieve and refresh auth tokens for computes that are running game server processes. Learn more Create an Anywhere fleet Test your integration Server SDK reference guides (for version 5.x)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.get_compute_auth_token(
    XAmzTargetGetComputeAuthToken.GAME_LIFT_GET_COMPUTE_AUTH_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComputeAuthTokenErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.get_compute_auth_token(
    XAmzTargetGetComputeAuthToken.GAME_LIFT_GET_COMPUTE_AUTH_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComputeAuthTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetComputeAuthTokenOrStr](amazon_gamelift/models/enums/x_amz_target_get_compute_auth_token.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [GetComputeAuthTokenErrorBody](amazon_gamelift/errors/get_compute_auth_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetComputeAuthTokenErrorBody](amazon_gamelift/errors/get_compute_auth_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_game_session_log_url(x_amz_target: XAmzTargetGetGameSessionLogUrlOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetGameSessionLogUrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Retrieves the location of stored game session logs for a specified game session on Amazon GameLift Servers managed fleets. When a game session is terminated, Amazon GameLift Servers automatically stores the logs in Amazon S3 and retains them for 14 days. Use this URL to download the logs. See the Amazon Web Services Service Limits page for maximum log file sizes. Log files that exceed this limit are not saved. All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.get_game_session_log_url(
    XAmzTargetGetGameSessionLogUrl.GAME_LIFT_GET_GAME_SESSION_LOG_URL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGameSessionLogUrlErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.get_game_session_log_url(
    XAmzTargetGetGameSessionLogUrl.GAME_LIFT_GET_GAME_SESSION_LOG_URL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGameSessionLogUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetGameSessionLogUrlOrStr](amazon_gamelift/models/enums/x_amz_target_get_game_session_log_url.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [GetGameSessionLogUrlErrorBody](amazon_gamelift/errors/get_game_session_log_url_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetGameSessionLogUrlErrorBody](amazon_gamelift/errors/get_game_session_log_url_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instance_access(x_amz_target: XAmzTargetGetInstanceAccessOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInstanceAccessErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Requests authorization to remotely connect to an instance in an Amazon GameLift Servers managed fleet. Use this operation to connect to instances with game servers that use Amazon GameLift Servers server SDK 4.x or earlier. To connect to instances with game servers that use server SDK 5.x or later, call https://docs.aws.amazon.com/gamelift/latest/apireference/API_GetComputeAccess. To request access to an instance, specify IDs for the instance and the fleet it belongs to. You can retrieve instance IDs for a fleet by calling DescribeInstances with the fleet ID. If successful, this operation returns an IP address and credentials. The returned credentials match the operating system of the instance, as follows: For a Windows instance: returns a user name and secret (password) for use with a Windows Remote Desktop client. For a Linux instance: returns a user name and secret (RSA private key) for use with an SSH client. You must save the secret to a .pem file. If you're using the CLI, see the example Get credentials for a Linux instance for tips on automatically saving the secret to a .pem file. Learn more Remotely connect to fleet instan

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.get_instance_access(
    XAmzTargetGetInstanceAccess.GAME_LIFT_GET_INSTANCE_ACCESS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceAccessErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.get_instance_access(
    XAmzTargetGetInstanceAccess.GAME_LIFT_GET_INSTANCE_ACCESS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInstanceAccessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInstanceAccessOrStr](amazon_gamelift/models/enums/x_amz_target_get_instance_access.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [GetInstanceAccessErrorBody](amazon_gamelift/errors/get_instance_access_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInstanceAccessErrorBody](amazon_gamelift/errors/get_instance_access_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_aliases(x_amz_target: XAmzTargetListAliasesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAliasesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves all aliases for this Amazon Web Services account. You can filter the result set by alias name and/or routing strategy type. Use the pagination parameters to retrieve results in sequential pages. Returned aliases are not listed in any particular order. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.list_aliases(XAmzTargetListAliases.GAME_LIFT_LIST_ALIASES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAliasesErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.list_aliases(XAmzTargetListAliases.GAME_LIFT_LIST_ALIASES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAliasesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAliasesOrStr](amazon_gamelift/models/enums/x_amz_target_list_aliases.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ListAliasesErrorBody](amazon_gamelift/errors/list_aliases_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAliasesErrorBody](amazon_gamelift/errors/list_aliases_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_builds(x_amz_target: XAmzTargetListBuildsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBuildsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Retrieves build resources for all builds associated with the Amazon Web Services account in use. You can limit results to builds that are in a specific status by using the Status parameter. Use the pagination parameters to retrieve results in Build resources are not listed in any particular order. Learn more Upload a Custom Server Build All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.list_builds(XAmzTargetListBuilds.GAME_LIFT_LIST_BUILDS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBuildsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.list_builds(XAmzTargetListBuilds.GAME_LIFT_LIST_BUILDS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBuildsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBuildsOrStr](amazon_gamelift/models/enums/x_amz_target_list_builds.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ListBuildsErrorBody](amazon_gamelift/errors/list_builds_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBuildsErrorBody](amazon_gamelift/errors/list_builds_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_compute(x_amz_target: XAmzTargetListComputeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListComputeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves information on the compute resources in an Amazon GameLift Servers fleet. Use the pagination parameters to retrieve results in a set of sequential pages. Request options Retrieve a list of all computes in a fleet. Specify a fleet ID. Retrieve a list of all computes in a specific fleet location. Specify a fleet ID and location. Results If successful, this operation returns information on a set of computes. Depending on the type of fleet, the result includes the following information: For a managed EC2 fleet (compute type EC2), this operation returns information about the EC2 instance. Compute names are EC2 instance IDs. For an Anywhere fleet (compute type ANYWHERE), this operation returns compute names and details from when the compute was registered with RegisterCompute. This includes GameLiftServiceSdkEndpoint or GameLiftAgentEndpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.list_compute(XAmzTargetListCompute.GAME_LIFT_LIST_COMPUTE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComputeErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.list_compute(XAmzTargetListCompute.GAME_LIFT_LIST_COMPUTE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComputeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListComputeOrStr](amazon_gamelift/models/enums/x_amz_target_list_compute.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ListComputeErrorBody](amazon_gamelift/errors/list_compute_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListComputeErrorBody](amazon_gamelift/errors/list_compute_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_fleets(x_amz_target: XAmzTargetListFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListFleetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves a collection of fleet resources in an Amazon Web Services Region. You can filter the result set to find only those fleets that are deployed with a specific build or script. For fleets that have multiple locations, this operation retrieves fleets based on their home Region only. You can use this operation in the following ways: To get a list of all fleets in a Region, don't provide a build or script identifier. To get a list of all fleets where a specific game build is deployed, provide the build ID. To get a list of all Amazon GameLift Servers Realtime fleets with a specific configuration script, provide the script ID. Use the pagination parameters to retrieve results as a set of sequential pages. If successful, this operation returns a list of fleet IDs that match the request parameters. A NextToken value is also returned if there are more result pages to retrieve. Fleet IDs are returned in no particular order.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.list_fleets(XAmzTargetListFleets.GAME_LIFT_LIST_FLEETS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFleetsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.list_fleets(XAmzTargetListFleets.GAME_LIFT_LIST_FLEETS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFleetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFleetsOrStr](amazon_gamelift/models/enums/x_amz_target_list_fleets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ListFleetsErrorBody](amazon_gamelift/errors/list_fleets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListFleetsErrorBody](amazon_gamelift/errors/list_fleets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_game_server_groups(x_amz_target: XAmzTargetListGameServerGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListGameServerGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Lists game server groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.list_game_server_groups(
    XAmzTargetListGameServerGroups.GAME_LIFT_LIST_GAME_SERVER_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGameServerGroupsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.list_game_server_groups(
    XAmzTargetListGameServerGroups.GAME_LIFT_LIST_GAME_SERVER_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGameServerGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListGameServerGroupsOrStr](amazon_gamelift/models/enums/x_amz_target_list_game_server_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ListGameServerGroupsErrorBody](amazon_gamelift/errors/list_game_server_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListGameServerGroupsErrorBody](amazon_gamelift/errors/list_game_server_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_game_servers(x_amz_target: XAmzTargetListGameServersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListGameServersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Retrieves information on all game servers that are currently active in a specified game server group. You can opt to sort the list by game server age. Use the pagination parameters to retrieve results in a set of sequential segments. Learn more Amazon GameLift Servers FleetIQ Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.list_game_servers(
    XAmzTargetListGameServers.GAME_LIFT_LIST_GAME_SERVERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGameServersErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.list_game_servers(
    XAmzTargetListGameServers.GAME_LIFT_LIST_GAME_SERVERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGameServersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListGameServersOrStr](amazon_gamelift/models/enums/x_amz_target_list_game_servers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ListGameServersErrorBody](amazon_gamelift/errors/list_game_servers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListGameServersErrorBody](amazon_gamelift/errors/list_game_servers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_locations(x_amz_target: XAmzTargetListLocationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListLocationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Lists all custom and Amazon Web Services locations where Amazon GameLift Servers can host game servers. This operation also returns UDP ping beacon information for locations, which you can use to measure network latency between player devices and potential hosting locations. Learn more Service locations

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.list_locations(XAmzTargetListLocations.GAME_LIFT_LIST_LOCATIONS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLocationsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.list_locations(
    XAmzTargetListLocations.GAME_LIFT_LIST_LOCATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLocationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListLocationsOrStr](amazon_gamelift/models/enums/x_amz_target_list_locations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ListLocationsErrorBody](amazon_gamelift/errors/list_locations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListLocationsErrorBody](amazon_gamelift/errors/list_locations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_scripts(x_amz_target: XAmzTargetListScriptsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListScriptsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Retrieves script records for all Realtime scripts that are associated with the Amazon Web Services account in use. Learn more Amazon GameLift Servers Amazon GameLift Servers Realtime Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.list_scripts(XAmzTargetListScripts.GAME_LIFT_LIST_SCRIPTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListScriptsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.list_scripts(XAmzTargetListScripts.GAME_LIFT_LIST_SCRIPTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListScriptsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListScriptsOrStr](amazon_gamelift/models/enums/x_amz_target_list_scripts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ListScriptsErrorBody](amazon_gamelift/errors/list_scripts_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListScriptsErrorBody](amazon_gamelift/errors/list_scripts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves all tags assigned to a Amazon GameLift Servers resource. Use resource tags to organize Amazon Web Services resources for a range of purposes. This operation handles the permissions necessary to manage tags for Amazon GameLift Servers resources that support tagging. To list tags for a resource, specify the unique ARN value for the resource. Learn more Tagging Amazon Web Services Resources in the Amazon Web Services General Reference Amazon Web Services Tagging Strategies Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.GAME_LIFT_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.GAME_LIFT_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_gamelift/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_gamelift/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_gamelift/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource2(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GameliftstreamsListTagsForResourceResponse, ListTagsForResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves all tags assigned to a Amazon GameLift Streams resource. To list tags for a resource, specify the ARN value for the resource. Learn more Tagging Amazon Web Services Resources in the Amazon Web Services General Reference Amazon Web Services Tagging Strategies

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.list_tags_for_resource2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GameliftstreamsListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource2ErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.list_tags_for_resource2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GameliftstreamsListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) that you want to retrieve tags for. To get an Amazon GameLift Streams resource ARN, call a List or Get operation for the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[GameliftstreamsListTagsForResourceResponse](amazon_gamelift/models/gameliftstreams_list_tags_for_resource_response.py), [ListTagsForResource2ErrorBody](amazon_gamelift/errors/list_tags_for_resource2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GameliftstreamsListTagsForResourceResponse](amazon_gamelift/models/gameliftstreams_list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResource2ErrorBody](amazon_gamelift/errors/list_tags_for_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_scaling_policy(x_amz_target: XAmzTargetPutScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutScalingPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Container Creates or updates a scaling policy for a fleet. Scaling policies are used to automatically scale a fleet's hosting capacity to meet player demand. An active scaling policy instructs Amazon GameLift Servers to track a fleet metric and automatically change the fleet's capacity when a certain threshold is reached. There are two types of scaling policies: target-based and rule-based. Use a target-based policy to quickly and efficiently manage fleet scaling; this option is the most commonly used. Use rule-based policies when you need to exert fine-grained control over auto-scaling. Fleets can have multiple scaling policies of each type in force at the same time; you can have one target-based policy, one or multiple rule-based scaling policies, or both. We recommend caution, however, because multiple auto-scaling policies can have unintended consequences. Learn more about how to work with auto-scaling in Set Up Fleet Automatic Scaling. Target-based policy A target-based policy tracks a single metric: PercentAvailableGameSessions. This metric tells us how much of a fleet's hosting capacity is ready to host game sessions but is

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.put_scaling_policy(
    XAmzTargetPutScalingPolicy.GAME_LIFT_PUT_SCALING_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutScalingPolicyErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.put_scaling_policy(
    XAmzTargetPutScalingPolicy.GAME_LIFT_PUT_SCALING_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutScalingPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutScalingPolicyOrStr](amazon_gamelift/models/enums/x_amz_target_put_scaling_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [PutScalingPolicyErrorBody](amazon_gamelift/errors/put_scaling_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutScalingPolicyErrorBody](amazon_gamelift/errors/put_scaling_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_compute(x_amz_target: XAmzTargetRegisterComputeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterComputeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Anywhere Registers a compute resource in an Amazon GameLift Servers Anywhere fleet. For an Anywhere fleet that's running the Amazon GameLift Servers Agent, the Agent handles all compute registry tasks for you. For an Anywhere fleet that doesn't use the Agent, call this operation to register fleet computes. To register a compute, give the compute a name (must be unique within the fleet) and specify the compute resource's DNS name or IP address. Provide a fleet ID and a fleet location to associate with the compute being registered. You can optionally include the path to a TLS certificate on the compute resource. If successful, this operation returns compute details, including an Amazon GameLift Servers SDK endpoint or Agent endpoint. Game server processes running on the compute can use this endpoint to communicate with the Amazon GameLift Servers service. Each server process includes the SDK endpoint in its call to the Amazon GameLift Servers server SDK action InitSDK(). To view compute details, call DescribeCompute with the compute name. Learn more Create an Anywhere fleet Test your integration Server SDK reference guides (for version 5

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.register_compute(XAmzTargetRegisterCompute.GAME_LIFT_REGISTER_COMPUTE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterComputeErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.register_compute(
    XAmzTargetRegisterCompute.GAME_LIFT_REGISTER_COMPUTE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterComputeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterComputeOrStr](amazon_gamelift/models/enums/x_amz_target_register_compute.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [RegisterComputeErrorBody](amazon_gamelift/errors/register_compute_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterComputeErrorBody](amazon_gamelift/errors/register_compute_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_game_server(x_amz_target: XAmzTargetRegisterGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterGameServerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Creates a new game server resource and notifies Amazon GameLift Servers FleetIQ that the game server is ready to host gameplay and players. This operation is called by a game server process that is running on an instance in a game server group. Registering game servers enables Amazon GameLift Servers FleetIQ to track available game servers and enables game clients and services to claim a game server for a new game session. To register a game server, identify the game server group and instance where the game server is running, and provide a unique identifier for the game server. You can also include connection and game server data. Once a game server is successfully registered, it is put in status AVAILABLE. A request to register a game server may fail if the instance it is running on is in the process of shutting down as part of instance balancing or scale-down activity. Learn more Amazon GameLift Servers FleetIQ Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.register_game_server(
    XAmzTargetRegisterGameServer.GAME_LIFT_REGISTER_GAME_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterGameServerErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.register_game_server(
    XAmzTargetRegisterGameServer.GAME_LIFT_REGISTER_GAME_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterGameServerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterGameServerOrStr](amazon_gamelift/models/enums/x_amz_target_register_game_server.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [RegisterGameServerErrorBody](amazon_gamelift/errors/register_game_server_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterGameServerErrorBody](amazon_gamelift/errors/register_game_server_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def request_upload_credentials(x_amz_target: XAmzTargetRequestUploadCredentialsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RequestUploadCredentialsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Retrieves a fresh set of credentials for use when uploading a new set of game build files to Amazon GameLift Servers's Amazon S3. This is done as part of the build creation process; see CreateBuild. To request new credentials, specify the build ID as returned with an initial CreateBuild request. If successful, a new set of credentials are returned, along with the S3 storage location associated with the build ID. Learn more Create a Build with Files in S3 All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.request_upload_credentials(
    XAmzTargetRequestUploadCredentials.GAME_LIFT_REQUEST_UPLOAD_CREDENTIALS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RequestUploadCredentialsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.request_upload_credentials(
    XAmzTargetRequestUploadCredentials.GAME_LIFT_REQUEST_UPLOAD_CREDENTIALS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RequestUploadCredentialsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRequestUploadCredentialsOrStr](amazon_gamelift/models/enums/x_amz_target_request_upload_credentials.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [RequestUploadCredentialsErrorBody](amazon_gamelift/errors/request_upload_credentials_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RequestUploadCredentialsErrorBody](amazon_gamelift/errors/request_upload_credentials_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resolve_alias(x_amz_target: XAmzTargetResolveAliasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResolveAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Attempts to retrieve a fleet ID that is associated with an alias. Specify a unique alias identifier. If the alias has a SIMPLE routing strategy, Amazon GameLift Servers returns a fleet ID. If the alias has a TERMINAL routing strategy, the result is a TerminalRoutingStrategyException. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.resolve_alias(XAmzTargetResolveAlias.GAME_LIFT_RESOLVE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResolveAliasErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.resolve_alias(
    XAmzTargetResolveAlias.GAME_LIFT_RESOLVE_ALIAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResolveAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetResolveAliasOrStr](amazon_gamelift/models/enums/x_amz_target_resolve_alias.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ResolveAliasErrorBody](amazon_gamelift/errors/resolve_alias_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResolveAliasErrorBody](amazon_gamelift/errors/resolve_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resume_game_server_group(x_amz_target: XAmzTargetResumeGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResumeGameServerGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Reinstates activity on a game server group after it has been suspended. A game server group might be suspended by the SuspendGameServerGroup operation, or it might be suspended involuntarily due to a configuration problem. In the second case, you can manually resume activity on the group once the configuration problem has been resolved. Refer to the game server group status and status reason for more information on why group activity is suspended. To resume activity, specify a game server group ARN and the type of activity to be resumed. If successful, a GameServerGroup object is returned showing that the resumed activity is no longer listed in SuspendedActions. Learn more Amazon GameLift Servers FleetIQ Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.resume_game_server_group(
    XAmzTargetResumeGameServerGroup.GAME_LIFT_RESUME_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResumeGameServerGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.resume_game_server_group(
    XAmzTargetResumeGameServerGroup.GAME_LIFT_RESUME_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResumeGameServerGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetResumeGameServerGroupOrStr](amazon_gamelift/models/enums/x_amz_target_resume_game_server_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ResumeGameServerGroupErrorBody](amazon_gamelift/errors/resume_game_server_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResumeGameServerGroupErrorBody](amazon_gamelift/errors/resume_game_server_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_game_sessions(x_amz_target: XAmzTargetSearchGameSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SearchGameSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Retrieves all active game sessions that match a set of search criteria and sorts them into a specified order. This operation is not designed to continually track game session status because that practice can cause you to exceed your API limit and generate errors. Instead, configure an Amazon Simple Notification Service (Amazon SNS) topic to receive notifications from a matchmaker or a game session placement queue. When searching for game sessions, you specify exactly where you want to search and provide a search filter expression, a sort expression, or both. A search request can search only one fleet, but it can search all of a fleet's locations. This operation can be used in the following ways: To search all game sessions that are currently running on all locations in a fleet, provide a fleet or alias ID. This approach returns game sessions in the fleet's home Region and all remote locations that fit the search criteria. To search all game sessions that are currently running on a specific fleet location, provide a fleet or alias ID and a location name. For location, you can specify a fleet's home Region or any

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.search_game_sessions(
    XAmzTargetSearchGameSessions.GAME_LIFT_SEARCH_GAME_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchGameSessionsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.search_game_sessions(
    XAmzTargetSearchGameSessions.GAME_LIFT_SEARCH_GAME_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchGameSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSearchGameSessionsOrStr](amazon_gamelift/models/enums/x_amz_target_search_game_sessions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [SearchGameSessionsErrorBody](amazon_gamelift/errors/search_game_sessions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SearchGameSessionsErrorBody](amazon_gamelift/errors/search_game_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_fleet_actions(x_amz_target: XAmzTargetStartFleetActionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartFleetActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Container Resumes certain types of activity on fleet instances that were suspended with StopFleetActions. For multi-location fleets, fleet actions are managed separately for each location. Currently, this operation is used to restart a fleet's auto-scaling activity. This operation can be used in the following ways: To restart actions on instances in the fleet's home Region, provide a fleet ID and the type of actions to resume. To restart actions on instances in one of the fleet's remote locations, provide a fleet ID, a location name, and the type of actions to resume. If successful, Amazon GameLift Servers once again initiates scaling events as triggered by the fleet's scaling policies. If actions on the fleet location were never stopped, this operation will have no effect. Learn more Setting up Amazon GameLift Servers fleets

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.start_fleet_actions(
    XAmzTargetStartFleetActions.GAME_LIFT_START_FLEET_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartFleetActionsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.start_fleet_actions(
    XAmzTargetStartFleetActions.GAME_LIFT_START_FLEET_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartFleetActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartFleetActionsOrStr](amazon_gamelift/models/enums/x_amz_target_start_fleet_actions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [StartFleetActionsErrorBody](amazon_gamelift/errors/start_fleet_actions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartFleetActionsErrorBody](amazon_gamelift/errors/start_fleet_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_game_session_placement(x_amz_target: XAmzTargetStartGameSessionPlacementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartGameSessionPlacementErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Makes a request to start a new game session using a game session queue. When processing a placement request, Amazon GameLift Servers looks for the best possible available resource to host the game session, based on how the queue is configured to prioritize factors such as resource cost, latency, and location. After selecting an available resource, Amazon GameLift Servers prompts the resource to start a game session. A placement request can include a list of players to create a set of player sessions. The request can also include information to pass to the new game session, such as to specify a game map or other options. Request options Use this operation to make the following types of requests. Request a placement using the queue's default prioritization process (see the default prioritization described in PriorityConfiguration). Include these required parameters: GameSessionQueueName MaximumPlayerSessionCount PlacementID Request a placement and prioritize based on latency. Include these parameters: Required parameters GameSessionQueueName, MaximumPlayerSessionCount, PlacementID. PlayerLatencies. Include a set

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.start_game_session_placement(
    XAmzTargetStartGameSessionPlacement.GAME_LIFT_START_GAME_SESSION_PLACEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartGameSessionPlacementErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.start_game_session_placement(
    XAmzTargetStartGameSessionPlacement.GAME_LIFT_START_GAME_SESSION_PLACEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartGameSessionPlacementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartGameSessionPlacementOrStr](amazon_gamelift/models/enums/x_amz_target_start_game_session_placement.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [StartGameSessionPlacementErrorBody](amazon_gamelift/errors/start_game_session_placement_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartGameSessionPlacementErrorBody](amazon_gamelift/errors/start_game_session_placement_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_match_backfill(x_amz_target: XAmzTargetStartMatchBackfillOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartMatchBackfillErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Finds new players to fill open slots in currently running game sessions. The backfill match process is essentially identical to the process of forming new matches. Backfill requests use the same matchmaker that was used to make the original match, and they provide matchmaking data for all players currently in the game session. FlexMatch uses this information to select new players so that the backfilled match continues to meet the original match requirements. When using FlexMatch with Amazon GameLift Servers managed hosting, you can request a backfill match from a client service by calling this operation with a GameSessions ID. You also have the option of making backfill requests directly from your game server. In response to a request, FlexMatch creates player sessions for the new players, updates the GameSession resource, and sends updated matchmaking data to the game server. You can request a backfill match at any point after a game session is started. Each game session can have only one active backfill request at a time; a subsequent request automatically replaces the earlier request. When using FlexMatch as

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.start_match_backfill(
    XAmzTargetStartMatchBackfill.GAME_LIFT_START_MATCH_BACKFILL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMatchBackfillErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.start_match_backfill(
    XAmzTargetStartMatchBackfill.GAME_LIFT_START_MATCH_BACKFILL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMatchBackfillErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartMatchBackfillOrStr](amazon_gamelift/models/enums/x_amz_target_start_match_backfill.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [StartMatchBackfillErrorBody](amazon_gamelift/errors/start_match_backfill_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartMatchBackfillErrorBody](amazon_gamelift/errors/start_match_backfill_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_matchmaking(x_amz_target: XAmzTargetStartMatchmakingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartMatchmakingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Uses FlexMatch to create a game match for a group of players based on custom matchmaking rules. With games that use Amazon GameLift Servers managed hosting, this operation also triggers Amazon GameLift Servers to find hosting resources and start a new game session for the new match. Each matchmaking request includes information on one or more players and specifies the FlexMatch matchmaker to use. When a request is for multiple players, FlexMatch attempts to build a match that includes all players in the request, placing them in the same team and finding additional players as needed to fill the match. To start matchmaking, provide a unique ticket ID, specify a matchmaking configuration, and include the players to be matched. You must also include any player attributes that are required by the matchmaking configuration's rule set. If successful, a matchmaking ticket is returned with status set to QUEUED. Track matchmaking events to respond as needed and acquire game session connection information for successfully completed matches. Ticket status updates are tracked using event notification through Amazon Simple N

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.start_matchmaking(
    XAmzTargetStartMatchmaking.GAME_LIFT_START_MATCHMAKING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMatchmakingErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.start_matchmaking(
    XAmzTargetStartMatchmaking.GAME_LIFT_START_MATCHMAKING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMatchmakingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartMatchmakingOrStr](amazon_gamelift/models/enums/x_amz_target_start_matchmaking.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [StartMatchmakingErrorBody](amazon_gamelift/errors/start_matchmaking_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartMatchmakingErrorBody](amazon_gamelift/errors/start_matchmaking_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_fleet_actions(x_amz_target: XAmzTargetStopFleetActionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopFleetActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Container Suspends certain types of activity in a fleet location. Currently, this operation is used to stop auto-scaling activity. For multi-location fleets, fleet actions are managed separately for each location. Stopping fleet actions has several potential purposes. It allows you to temporarily stop auto-scaling activity but retain your scaling policies for use in the future. For multi-location fleets, you can set up fleet-wide auto-scaling, and then opt out of it for certain locations. This operation can be used in the following ways: To stop actions on instances in the fleet's home Region, provide a fleet ID and the type of actions to suspend. To stop actions on instances in one of the fleet's remote locations, provide a fleet ID, a location name, and the type of actions to suspend. If successful, Amazon GameLift Servers no longer initiates scaling events except in response to manual changes using UpdateFleetCapacity. To restart fleet actions again, call StartFleetActions. Learn more Setting up Amazon GameLift Servers Fleets

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.stop_fleet_actions(
    XAmzTargetStopFleetActions.GAME_LIFT_STOP_FLEET_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopFleetActionsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.stop_fleet_actions(
    XAmzTargetStopFleetActions.GAME_LIFT_STOP_FLEET_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopFleetActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopFleetActionsOrStr](amazon_gamelift/models/enums/x_amz_target_stop_fleet_actions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [StopFleetActionsErrorBody](amazon_gamelift/errors/stop_fleet_actions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopFleetActionsErrorBody](amazon_gamelift/errors/stop_fleet_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_game_session_placement(x_amz_target: XAmzTargetStopGameSessionPlacementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopGameSessionPlacementErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Cancels a game session placement that's in PENDING status. To stop a placement, provide the placement ID value. Results If successful, this operation removes the placement request from the queue and moves the GameSessionPlacement to CANCELLED status. This operation results in an InvalidRequestException (400) error if a game session has already been created for this placement. You can clean up an unneeded game session by calling TerminateGameSession.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.stop_game_session_placement(
    XAmzTargetStopGameSessionPlacement.GAME_LIFT_STOP_GAME_SESSION_PLACEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopGameSessionPlacementErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.stop_game_session_placement(
    XAmzTargetStopGameSessionPlacement.GAME_LIFT_STOP_GAME_SESSION_PLACEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopGameSessionPlacementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopGameSessionPlacementOrStr](amazon_gamelift/models/enums/x_amz_target_stop_game_session_placement.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [StopGameSessionPlacementErrorBody](amazon_gamelift/errors/stop_game_session_placement_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopGameSessionPlacementErrorBody](amazon_gamelift/errors/stop_game_session_placement_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_matchmaking(x_amz_target: XAmzTargetStopMatchmakingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopMatchmakingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Cancels a matchmaking ticket or match backfill ticket that is currently being processed. To stop the matchmaking operation, specify the ticket ID. If successful, work on the ticket is stopped, and the ticket status is changed to CANCELLED. This call is also used to turn off automatic backfill for an individual game session. This is for game sessions that are created with a matchmaking configuration that has automatic backfill enabled. The ticket ID is included in the MatchmakerData of an updated game session object, which is provided to the game server. If the operation is successful, the service sends back an empty JSON struct with the HTTP 200 response (not an empty HTTP body). Learn more Add FlexMatch to a game client

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.stop_matchmaking(XAmzTargetStopMatchmaking.GAME_LIFT_STOP_MATCHMAKING)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopMatchmakingErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.stop_matchmaking(
    XAmzTargetStopMatchmaking.GAME_LIFT_STOP_MATCHMAKING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopMatchmakingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopMatchmakingOrStr](amazon_gamelift/models/enums/x_amz_target_stop_matchmaking.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [StopMatchmakingErrorBody](amazon_gamelift/errors/stop_matchmaking_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopMatchmakingErrorBody](amazon_gamelift/errors/stop_matchmaking_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def suspend_game_server_group(x_amz_target: XAmzTargetSuspendGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SuspendGameServerGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Temporarily stops activity on a game server group without terminating instances or the game server group. You can restart activity by calling ResumeGameServerGroup. You can suspend the following activity: Instance type replacement - This activity evaluates the current game hosting viability of all Spot instance types that are defined for the game server group. It updates the Auto Scaling group to remove nonviable Spot Instance types, which have a higher chance of game server interruptions. It then balances capacity across the remaining viable Spot Instance types. When this activity is suspended, the Auto Scaling group continues with its current balance, regardless of viability. Instance protection, utilization metrics, and capacity scaling activities continue to be active. To suspend activity, specify a game server group ARN and the type of activity to be suspended. If successful, a GameServerGroup object is returned showing that the activity is listed in SuspendedActions. Learn more Amazon GameLift Servers FleetIQ Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.suspend_game_server_group(
    XAmzTargetSuspendGameServerGroup.GAME_LIFT_SUSPEND_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuspendGameServerGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.suspend_game_server_group(
    XAmzTargetSuspendGameServerGroup.GAME_LIFT_SUSPEND_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuspendGameServerGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSuspendGameServerGroupOrStr](amazon_gamelift/models/enums/x_amz_target_suspend_game_server_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [SuspendGameServerGroupErrorBody](amazon_gamelift/errors/suspend_game_server_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SuspendGameServerGroupErrorBody](amazon_gamelift/errors/suspend_game_server_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Assigns a tag to an Amazon GameLift Servers resource. You can use tags to organize resources, create IAM permissions policies to manage access to groups of resources, customize Amazon Web Services cost breakdowns, and more. This operation handles the permissions necessary to manage tags for Amazon GameLift Servers resources that support tagging. To add a tag to a resource, specify the unique ARN value for the resource and provide a tag list containing one or more tags. The operation succeeds even if the list includes tags that are already assigned to the resource. Learn more Tagging Amazon Web Services Resources in the Amazon Web Services General Reference Amazon Web Services Tagging Strategies Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.tag_resource(XAmzTargetTagResource.GAME_LIFT_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.tag_resource(XAmzTargetTagResource.GAME_LIFT_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_gamelift/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [TagResourceErrorBody](amazon_gamelift/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_gamelift/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource2(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns one or more tags to a Amazon GameLift Streams resource. Use tags to organize Amazon Web Services resources for a range of purposes. You can assign tags to the following Amazon GameLift Streams resource types: Application StreamGroup Learn more Tagging Amazon Web Services Resources in the Amazon Web Services General Reference Amazon Web Services Tagging Strategies

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.tag_resource2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.tag_resource2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the Amazon GameLift Streams resource that you want to apply tags to. |
| <code>body</code> | <code>[TagsRequest](amazon_gamelift/models/tags_request.py) \| [TagsRequestDict](amazon_gamelift/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResource2ErrorBody](amazon_gamelift/errors/tag_resource2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResource2ErrorBody](amazon_gamelift/errors/tag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Removes a tag assigned to a Amazon GameLift Servers resource. You can use resource tags to organize Amazon Web Services resources for a range of purposes. This operation handles the permissions necessary to manage tags for Amazon GameLift Servers resources that support tagging. To remove a tag from a resource, specify the unique ARN value for the resource and provide a string list containing one or more tags to remove. This operation succeeds even if the list includes tags that aren't assigned to the resource. Learn more Tagging Amazon Web Services Resources in the Amazon Web Services General Reference Amazon Web Services Tagging Strategies Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.untag_resource(XAmzTargetUntagResource.GAME_LIFT_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.untag_resource(
    XAmzTargetUntagResource.GAME_LIFT_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_gamelift/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_gamelift/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_gamelift/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource2(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from a Amazon GameLift Streams resource. To remove tags, specify the Amazon GameLift Streams resource and a list of one or more tags to remove.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.untag_resource2("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource2ErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.untag_resource2(
    "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the Amazon GameLift Streams resource that you want to remove tags from. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | A list of tag keys to remove from the specified Amazon GameLift Streams resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResource2ErrorBody](amazon_gamelift/errors/untag_resource2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResource2ErrorBody](amazon_gamelift/errors/untag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_alias(x_amz_target: XAmzTargetUpdateAliasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Updates properties for an alias. Specify the unique identifier of the alias to be updated and the new property values. When reassigning an alias to a new fleet, provide an updated routing strategy. If successful, the updated alias record is returned. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.update_alias(XAmzTargetUpdateAlias.GAME_LIFT_UPDATE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAliasErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.update_alias(XAmzTargetUpdateAlias.GAME_LIFT_UPDATE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateAliasOrStr](amazon_gamelift/models/enums/x_amz_target_update_alias.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateAliasErrorBody](amazon_gamelift/errors/update_alias_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAliasErrorBody](amazon_gamelift/errors/update_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_build(x_amz_target: XAmzTargetUpdateBuildOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateBuildErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Updates metadata in a build resource, including the build name and version. To update the metadata, specify the build ID to update and provide the new values. If successful, a build object containing the updated metadata is returned. Learn more Upload a Custom Server Build All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.update_build(XAmzTargetUpdateBuild.GAME_LIFT_UPDATE_BUILD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBuildErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.update_build(XAmzTargetUpdateBuild.GAME_LIFT_UPDATE_BUILD)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBuildErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateBuildOrStr](amazon_gamelift/models/enums/x_amz_target_update_build.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateBuildErrorBody](amazon_gamelift/errors/update_build_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateBuildErrorBody](amazon_gamelift/errors/update_build_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_fleet_attributes(x_amz_target: XAmzTargetUpdateFleetAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateFleetAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere Updates a fleet's mutable attributes, such as game session protection and resource creation limits. To update fleet attributes, specify the fleet ID and the property values that you want to change. If successful, Amazon GameLift Servers returns the identifiers for the updated fleet. A managed fleet's runtime environment, which depends on the fleet's Amazon Machine Image (AMI) version, can't be updated. You must create a new fleet. As a best practice, we recommend replacing your managed fleets every 30 days to maintain a secure and up-to-date runtime environment for your hosted game servers. For guidance, see Security best practices for Amazon GameLift Servers. Learn more Setting up Amazon GameLift Servers fleets

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.update_fleet_attributes(
    XAmzTargetUpdateFleetAttributes.GAME_LIFT_UPDATE_FLEET_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFleetAttributesErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.update_fleet_attributes(
    XAmzTargetUpdateFleetAttributes.GAME_LIFT_UPDATE_FLEET_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFleetAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateFleetAttributesOrStr](amazon_gamelift/models/enums/x_amz_target_update_fleet_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateFleetAttributesErrorBody](amazon_gamelift/errors/update_fleet_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateFleetAttributesErrorBody](amazon_gamelift/errors/update_fleet_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_fleet_capacity(x_amz_target: XAmzTargetUpdateFleetCapacityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateFleetCapacityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Container Updates capacity settings for a managed EC2 fleet or managed container fleet. For these fleets, you adjust capacity by changing the number of instances in the fleet. Fleet capacity determines the number of game sessions and players that the fleet can host based on its configuration. For fleets with multiple locations, use this operation to manage capacity settings in each location individually. Minimum/maximum size: Set hard limits on the number of Amazon EC2 instances allowed. If Amazon GameLift Servers receives a request--either through manual update or automatic scaling--it won't change the capacity to a value outside of this range. Desired capacity: As an alternative to automatic scaling, manually set the number of Amazon EC2 instances to be maintained. Before changing a fleet's desired capacity, check the maximum capacity of the fleet's Amazon EC2 instance type by calling DescribeEC2InstanceLimits. To update capacity for a fleet's home Region, or if the fleet has no remote locations, omit the Location parameter. The fleet must be in ACTIVE status. To update capacity for a fleet's remote location, set the Location pa

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.update_fleet_capacity(
    XAmzTargetUpdateFleetCapacity.GAME_LIFT_UPDATE_FLEET_CAPACITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFleetCapacityErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.update_fleet_capacity(
    XAmzTargetUpdateFleetCapacity.GAME_LIFT_UPDATE_FLEET_CAPACITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFleetCapacityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateFleetCapacityOrStr](amazon_gamelift/models/enums/x_amz_target_update_fleet_capacity.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateFleetCapacityErrorBody](amazon_gamelift/errors/update_fleet_capacity_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateFleetCapacityErrorBody](amazon_gamelift/errors/update_fleet_capacity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_fleet_port_settings(x_amz_target: XAmzTargetUpdateFleetPortSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateFleetPortSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Updates permissions that allow inbound traffic to connect to game sessions in the fleet. To update settings, specify the fleet ID to be updated and specify the changes to be made. List the permissions you want to add in InboundPermissionAuthorizations, and permissions you want to remove in InboundPermissionRevocations. Permissions to be removed must match existing fleet permissions. If successful, the fleet identifiers for the updated fleet are returned. For fleets with remote locations, port setting updates can take time to propagate across all locations. You can check the status of updates in each location by calling DescribeFleetPortSettings with a location name. Learn more Setting up Amazon GameLift Servers fleets

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.update_fleet_port_settings(
    XAmzTargetUpdateFleetPortSettings.GAME_LIFT_UPDATE_FLEET_PORT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFleetPortSettingsErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.update_fleet_port_settings(
    XAmzTargetUpdateFleetPortSettings.GAME_LIFT_UPDATE_FLEET_PORT_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFleetPortSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateFleetPortSettingsOrStr](amazon_gamelift/models/enums/x_amz_target_update_fleet_port_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateFleetPortSettingsErrorBody](amazon_gamelift/errors/update_fleet_port_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateFleetPortSettingsErrorBody](amazon_gamelift/errors/update_fleet_port_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_game_server(x_amz_target: XAmzTargetUpdateGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateGameServerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Updates information about a registered game server to help Amazon GameLift Servers FleetIQ track game server availability. This operation is called by a game server process that is running on an instance in a game server group. Use this operation to update the following types of game server information. You can make all three types of updates in the same request: To update the game server's utilization status from AVAILABLE (when the game server is available to be claimed) to UTILIZED (when the game server is currently hosting games). Identify the game server and game server group and specify the new utilization status. You can't change the status from UTILIZED to AVAILABLE . To report health status, identify the game server and game server group and set health check to HEALTHY. If a game server does not report health status for a certain length of time, the game server is no longer considered healthy. As a result, it will be eventually deregistered from the game server group to avoid affecting utilization metrics. The best practice is to report health every 60 seconds. To change game server metadata, provide updated game

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.update_game_server(
    XAmzTargetUpdateGameServer.GAME_LIFT_UPDATE_GAME_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGameServerErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.update_game_server(
    XAmzTargetUpdateGameServer.GAME_LIFT_UPDATE_GAME_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGameServerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateGameServerOrStr](amazon_gamelift/models/enums/x_amz_target_update_game_server.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateGameServerErrorBody](amazon_gamelift/errors/update_game_server_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateGameServerErrorBody](amazon_gamelift/errors/update_game_server_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_game_server_group(x_amz_target: XAmzTargetUpdateGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateGameServerGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Updates Amazon GameLift Servers FleetIQ-specific properties for a game server group. Many Auto Scaling group properties are updated on the Auto Scaling group directly, including the launch template, Auto Scaling policies, and maximum/minimum/desired instance counts. To update the game server group, specify the game server group ID and provide the updated values. Before applying the updates, the new values are validated to ensure that Amazon GameLift Servers FleetIQ can continue to perform instance balancing activity. If successful, a GameServerGroup object is returned. Target tracking Auto Scaling policies on the Auto Scaling group cannot be updated through the Amazon Web Services Management Console. Instead, use the Amazon Elastic Compute Cloud Auto Scaling PutScalingPolicy API action to update these policies. Learn more Amazon GameLift Servers FleetIQ Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.update_game_server_group(
    XAmzTargetUpdateGameServerGroup.GAME_LIFT_UPDATE_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGameServerGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.update_game_server_group(
    XAmzTargetUpdateGameServerGroup.GAME_LIFT_UPDATE_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGameServerGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateGameServerGroupOrStr](amazon_gamelift/models/enums/x_amz_target_update_game_server_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateGameServerGroupErrorBody](amazon_gamelift/errors/update_game_server_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateGameServerGroupErrorBody](amazon_gamelift/errors/update_game_server_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_game_session(x_amz_target: XAmzTargetUpdateGameSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateGameSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Updates the mutable properties of a game session. To update a game session, specify the game session ID and the values you want to change. If successful, the updated GameSession object is returned. All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.update_game_session(
    XAmzTargetUpdateGameSession.GAME_LIFT_UPDATE_GAME_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGameSessionErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.update_game_session(
    XAmzTargetUpdateGameSession.GAME_LIFT_UPDATE_GAME_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGameSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateGameSessionOrStr](amazon_gamelift/models/enums/x_amz_target_update_game_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateGameSessionErrorBody](amazon_gamelift/errors/update_game_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateGameSessionErrorBody](amazon_gamelift/errors/update_game_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_game_session_queue(x_amz_target: XAmzTargetUpdateGameSessionQueueOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateGameSessionQueueErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Updates the configuration of a game session queue, which determines how the queue processes new game session requests. To update settings, specify the queue name to be updated and provide the new settings. When updating destinations, provide a complete list of destinations. Learn more Using Multi-Region Queues

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.update_game_session_queue(
    XAmzTargetUpdateGameSessionQueue.GAME_LIFT_UPDATE_GAME_SESSION_QUEUE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGameSessionQueueErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.update_game_session_queue(
    XAmzTargetUpdateGameSessionQueue.GAME_LIFT_UPDATE_GAME_SESSION_QUEUE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGameSessionQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateGameSessionQueueOrStr](amazon_gamelift/models/enums/x_amz_target_update_game_session_queue.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateGameSessionQueueErrorBody](amazon_gamelift/errors/update_game_session_queue_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateGameSessionQueueErrorBody](amazon_gamelift/errors/update_game_session_queue_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_matchmaking_configuration(x_amz_target: XAmzTargetUpdateMatchmakingConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateMatchmakingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Updates settings for a FlexMatch matchmaking configuration. These changes affect all matches and game sessions that are created after the update. To update settings, specify the configuration name to be updated and provide the new settings. Learn more Design a FlexMatch matchmaker

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.update_matchmaking_configuration(
    XAmzTargetUpdateMatchmakingConfiguration.GAME_LIFT_UPDATE_MATCHMAKING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMatchmakingConfigurationErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.update_matchmaking_configuration(
    XAmzTargetUpdateMatchmakingConfiguration.GAME_LIFT_UPDATE_MATCHMAKING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMatchmakingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateMatchmakingConfigurationOrStr](amazon_gamelift/models/enums/x_amz_target_update_matchmaking_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateMatchmakingConfigurationErrorBody](amazon_gamelift/errors/update_matchmaking_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateMatchmakingConfigurationErrorBody](amazon_gamelift/errors/update_matchmaking_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_runtime_configuration(x_amz_target: XAmzTargetUpdateRuntimeConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateRuntimeConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Updates the runtime configuration for the specified fleet. The runtime configuration tells Amazon GameLift Servers how to launch server processes on computes in managed EC2 and Anywhere fleets. You can update a fleet's runtime configuration at any time after the fleet is created; it does not need to be in ACTIVE status. To update runtime configuration, specify the fleet ID and provide a RuntimeConfiguration with an updated set of server process configurations. If successful, the fleet's runtime configuration settings are updated. Fleet computes that run game server processes regularly check for and receive updated runtime configurations. The computes immediately take action to comply with the new configuration by launching new server processes or by not replacing existing processes when they shut down. Updating a fleet's runtime configuration never affects existing server processes. Learn more Setting up Amazon GameLift Servers fleets

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.update_runtime_configuration(
    XAmzTargetUpdateRuntimeConfiguration.GAME_LIFT_UPDATE_RUNTIME_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRuntimeConfigurationErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.update_runtime_configuration(
    XAmzTargetUpdateRuntimeConfiguration.GAME_LIFT_UPDATE_RUNTIME_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRuntimeConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateRuntimeConfigurationOrStr](amazon_gamelift/models/enums/x_amz_target_update_runtime_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateRuntimeConfigurationErrorBody](amazon_gamelift/errors/update_runtime_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateRuntimeConfigurationErrorBody](amazon_gamelift/errors/update_runtime_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_script(x_amz_target: XAmzTargetUpdateScriptOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateScriptErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Updates Realtime script metadata and content. To update script metadata, specify the script ID and provide updated name and/or version values. To update script content, provide an updated zip file by pointing to either a local file or an Amazon S3 bucket location. You can use either method regardless of how the original script was uploaded. Use the Version parameter to track updates to the script. If the call is successful, the updated metadata is stored in the script record and a revised script is uploaded to the Amazon GameLift Servers service. Once the script is updated and acquired by a fleet instance, the new version is used for all new game sessions. Learn more Amazon GameLift Servers Amazon GameLift Servers Realtime Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.update_script(XAmzTargetUpdateScript.GAME_LIFT_UPDATE_SCRIPT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScriptErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.update_script(
    XAmzTargetUpdateScript.GAME_LIFT_UPDATE_SCRIPT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScriptErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateScriptOrStr](amazon_gamelift/models/enums/x_amz_target_update_script.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateScriptErrorBody](amazon_gamelift/errors/update_script_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateScriptErrorBody](amazon_gamelift/errors/update_script_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def validate_matchmaking_rule_set(x_amz_target: XAmzTargetValidateMatchmakingRuleSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ValidateMatchmakingRuleSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Validates the syntax of a matchmaking rule or rule set. This operation checks that the rule set is using syntactically correct JSON and that it conforms to allowed property expressions. To validate syntax, provide a rule set JSON string. Learn more Build a rule set

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_gamelift.with_raw_response.validate_matchmaking_rule_set(
    XAmzTargetValidateMatchmakingRuleSet.GAME_LIFT_VALIDATE_MATCHMAKING_RULE_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidateMatchmakingRuleSetErrorBody
```

**Async**

```python
result = await async_client.amazon_gamelift.with_raw_response.validate_matchmaking_rule_set(
    XAmzTargetValidateMatchmakingRuleSet.GAME_LIFT_VALIDATE_MATCHMAKING_RULE_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidateMatchmakingRuleSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetValidateMatchmakingRuleSetOrStr](amazon_gamelift/models/enums/x_amz_target_validate_matchmaking_rule_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ValidateMatchmakingRuleSetErrorBody](amazon_gamelift/errors/validate_matchmaking_rule_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ValidateMatchmakingRuleSetErrorBody](amazon_gamelift/errors/validate_matchmaking_rule_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Applications

> Source: [Applications](amazon_gamelift/apis/applications.py)

<details>
<summary><code>def create_application(*, body: ApplicationsRequest | ApplicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateApplicationOutput, CreateApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an application resource in Amazon GameLift Streams, which specifies the application content you want to stream, such as a game build or other software, and configures the settings to run it. Before you create an application, upload your application content files to an Amazon Simple Storage Service (Amazon S3) bucket. For more information, see Getting Started in the Amazon GameLift Streams Developer Guide. Make sure that your files in the Amazon S3 bucket are the correct version you want to use. If you change the files at a later time, you will need to create a new Amazon GameLift Streams application. Creating an application is the only time Amazon GameLift Streams accesses your Amazon S3 bucket. After the application reaches READY status, you can delete the original files from your Amazon S3 bucket without affecting the application. If the request is successful, Amazon GameLift Streams begins to create an application and sets the status to INITIALIZED. When an application reaches READY status, you can use the application to set up stream groups and start streams. To track application status, call GetApplication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.create_application()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateApplicationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApplicationErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.create_application()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateApplicationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApplicationsRequest](amazon_gamelift/models/applications_request.py) \| [ApplicationsRequestDict](amazon_gamelift/models/applications_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[CreateApplicationOutput](amazon_gamelift/models/create_application_output.py), [CreateApplicationErrorBody](amazon_gamelift/errors/create_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateApplicationOutput](amazon_gamelift/models/create_application_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateApplicationErrorBody](amazon_gamelift/errors/create_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_gamelift/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 409 | <code>[GameliftstreamsConflictException](amazon_gamelift/models/gameliftstreams_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_application(identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently deletes an Amazon GameLift Streams application resource. This also deletes the application content files stored with Amazon GameLift Streams. However, this does not delete the original files that you uploaded to your Amazon S3 bucket; you can delete these any time after Amazon GameLift Streams creates an application, which is the only time Amazon GameLift Streams accesses your Amazon S3 bucket. You can only delete an application that meets the following conditions: The application is in READY or ERROR status. You cannot delete an application that's in PROCESSING or INITIALIZED status. The application is not the default application of any stream groups. You must first delete the stream group by using DeleteStreamGroup. The application is not linked to any stream groups. You must first unlink the stream group by using DisassociateApplications. An application is not streaming in any ongoing stream session. You must wait until the client ends the stream session or call TerminateStreamSession to end the stream. If any active stream groups exist for this application, this request returns a ValidationException.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.delete_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApplicationErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.delete_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;str, [DeleteApplicationErrorBody](amazon_gamelift/errors/delete_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteApplicationErrorBody](amazon_gamelift/errors/delete_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 409 | <code>[GameliftstreamsConflictException](amazon_gamelift/models/gameliftstreams_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_application(identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetApplicationOutput, GetApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves properties for an Amazon GameLift Streams application resource. Specify the ID of the application that you want to retrieve. If the operation is successful, it returns properties for the requested application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.get_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApplicationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApplicationErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.get_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApplicationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[GetApplicationOutput](amazon_gamelift/models/get_application_output.py), [GetApplicationErrorBody](amazon_gamelift/errors/get_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetApplicationOutput](amazon_gamelift/models/get_application_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetApplicationErrorBody](amazon_gamelift/errors/get_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_applications(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListApplicationsOutput, ListApplicationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of all Amazon GameLift Streams applications that are associated with the Amazon Web Services account in use. This operation returns applications in all statuses, in no particular order. You can paginate the results as needed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.list_applications()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListApplicationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationsErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.list_applications()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListApplicationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token that marks the start of the next set of results. Use this token when you retrieve results as sequential pages. To get the first page of results, omit a token value. To get the remaining pages, provide the token returned with the previous result set.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The number of results to return. Use this parameter with NextToken to return results in sequential pages. Default value is 25.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[ListApplicationsOutput](amazon_gamelift/models/list_applications_output.py), [ListApplicationsErrorBody](amazon_gamelift/errors/list_applications_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListApplicationsOutput](amazon_gamelift/models/list_applications_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListApplicationsErrorBody](amazon_gamelift/errors/list_applications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_application(identifier: str, *, body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateApplicationOutput, UpdateApplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the mutable configuration settings for a Amazon GameLift Streams application resource. You can change the Description, ApplicationLogOutputUri, and ApplicationLogPaths. To update application settings, specify the application ID and provide the new values. If the operation is successful, it returns the complete updated set of settings for the application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.update_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateApplicationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApplicationErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.update_application("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateApplicationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6. |
| <code>body</code> | <code>[ApplicationsRequestUpdateApplication](amazon_gamelift/models/applications_request_update_application.py) \| [ApplicationsRequestUpdateApplicationDict](amazon_gamelift/models/applications_request_update_application.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[UpdateApplicationOutput](amazon_gamelift/models/update_application_output.py), [UpdateApplicationErrorBody](amazon_gamelift/errors/update_application_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateApplicationOutput](amazon_gamelift/models/update_application_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateApplicationErrorBody](amazon_gamelift/errors/update_application_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ContainerFleetApi

> Source: [ContainerFleetApi](amazon_gamelift/apis/container_fleet_api.py)

<details>
<summary><code>def create_container_fleet(x_amz_target: XAmzTargetAmazonGameLiftContainerFleetApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateContainerFleetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Creates a managed fleet of Amazon Elastic Compute Cloud (Amazon EC2) instances to host your containerized game servers. Use this operation to define how to deploy a container architecture onto each fleet instance and configure fleet settings. You can create a container fleet in any Amazon Web Services Regions that Amazon GameLift Servers supports for multi-location fleets. A container fleet can be deployed to a single location or multiple locations. Container fleets are deployed with Amazon Linux 2023 as the instance operating system. Define the fleet's container architecture using container group definitions. Each fleet can have one of the following container group types: The game server container group runs your game server build and dependent software. Amazon GameLift Servers deploys one or more replicas of this container group to each fleet instance. The number of replicas depends on the computing capabilities of the fleet instance in use. An optional per-instance container group might be used to run other software that only needs to run once per instance, such as background services, logging, or test processes. One per-i

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_fleet_api.with_raw_response.create_container_fleet(
    XAmzTargetAmazonGameLiftContainerFleetApi.GAME_LIFT_CREATE_CONTAINER_FLEET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerFleetErrorBody
```

**Async**

```python
result = await async_client.container_fleet_api.with_raw_response.create_container_fleet(
    XAmzTargetAmazonGameLiftContainerFleetApi.GAME_LIFT_CREATE_CONTAINER_FLEET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonGameLiftContainerFleetApiOrStr](amazon_gamelift/models/enums/x_amz_target_amazon_game_lift_container_fleet_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateContainerFleetErrorBody](amazon_gamelift/errors/create_container_fleet_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateContainerFleetErrorBody](amazon_gamelift/errors/create_container_fleet_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_container_fleet(x_amz_target: XAmzTargetDeleteContainerFleetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteContainerFleetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Deletes all resources and information related to a container fleet and shuts down currently running fleet instances, including those in remote locations. The container fleet must be in ACTIVE status to be deleted. To delete a fleet, specify the fleet ID to be terminated. During the deletion process, the fleet status is changed to DELETING. Learn more Setting up Amazon GameLift Servers Fleets

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_fleet_api.with_raw_response.delete_container_fleet(
    XAmzTargetDeleteContainerFleet.GAME_LIFT_DELETE_CONTAINER_FLEET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContainerFleetErrorBody
```

**Async**

```python
result = await async_client.container_fleet_api.with_raw_response.delete_container_fleet(
    XAmzTargetDeleteContainerFleet.GAME_LIFT_DELETE_CONTAINER_FLEET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContainerFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteContainerFleetOrStr](amazon_gamelift/models/enums/x_amz_target_delete_container_fleet.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteContainerFleetErrorBody](amazon_gamelift/errors/delete_container_fleet_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteContainerFleetErrorBody](amazon_gamelift/errors/delete_container_fleet_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_container_fleet(x_amz_target: XAmzTargetDescribeContainerFleetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeContainerFleetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Retrieves the properties for a container fleet. When requesting attributes for multiple fleets, use the pagination parameters to retrieve results as a set of sequential pages. Request options Get container fleet properties for a single fleet. Provide either the fleet ID or ARN value. Results If successful, a ContainerFleet object is returned. This object includes the fleet properties, including information about the most recent deployment. Some API operations limit the number of fleet IDs that are allowed in one request. If a request exceeds this limit, the request fails and the error message contains the maximum allowed number.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_fleet_api.with_raw_response.describe_container_fleet(
    XAmzTargetDescribeContainerFleet.GAME_LIFT_DESCRIBE_CONTAINER_FLEET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContainerFleetErrorBody
```

**Async**

```python
result = await async_client.container_fleet_api.with_raw_response.describe_container_fleet(
    XAmzTargetDescribeContainerFleet.GAME_LIFT_DESCRIBE_CONTAINER_FLEET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContainerFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeContainerFleetOrStr](amazon_gamelift/models/enums/x_amz_target_describe_container_fleet.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeContainerFleetErrorBody](amazon_gamelift/errors/describe_container_fleet_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeContainerFleetErrorBody](amazon_gamelift/errors/describe_container_fleet_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_container_fleets(x_amz_target: XAmzTargetListContainerFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListContainerFleetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Retrieves a collection of container fleet resources in an Amazon Web Services Region. For fleets that have multiple locations, this operation retrieves fleets based on their home Region only. Request options Get a list of all fleets. Call this operation without specifying a container group definition. Get a list of fleets filtered by container group definition. Provide the container group definition name or ARN value. To get a list of all Amazon GameLift Servers Realtime fleets with a specific configuration script, provide the script ID. Use the pagination parameters to retrieve results as a set of sequential pages. If successful, this operation returns a collection of container fleets that match the request parameters. A NextToken value is also returned if there are more result pages to retrieve. Fleet IDs are returned in no particular order.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_fleet_api.with_raw_response.list_container_fleets(
    XAmzTargetListContainerFleets.GAME_LIFT_LIST_CONTAINER_FLEETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContainerFleetsErrorBody
```

**Async**

```python
result = await async_client.container_fleet_api.with_raw_response.list_container_fleets(
    XAmzTargetListContainerFleets.GAME_LIFT_LIST_CONTAINER_FLEETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContainerFleetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListContainerFleetsOrStr](amazon_gamelift/models/enums/x_amz_target_list_container_fleets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ListContainerFleetsErrorBody](amazon_gamelift/errors/list_container_fleets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListContainerFleetsErrorBody](amazon_gamelift/errors/list_container_fleets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_container_fleet(x_amz_target: XAmzTargetUpdateContainerFleetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateContainerFleetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Updates the properties of a managed container fleet. Depending on the properties being updated, this operation might initiate a fleet deployment. You can track deployments for a fleet using https://docs.aws.amazon.com/gamelift/latest/apireference/API_DescribeFleetDeployment.html. A managed fleet's runtime environment, which depends on the fleet's Amazon Machine Image (AMI) version, can't be updated. You must create a new fleet. As a best practice, we recommend replacing your managed fleets every 30 days to maintain a secure and up-to-date runtime environment for your hosted game servers. For guidance, see Security best practices for Amazon GameLift Servers. Request options As with CreateContainerFleet, many fleet properties use common defaults or are calculated based on the fleet's container group definitions. Update fleet properties that result in a fleet deployment. Include only those properties that you want to change. Specify deployment configuration settings. Update fleet properties that don't result in a fleet deployment. Include only those properties that you want to change. Changes to the following properties initiate

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_fleet_api.with_raw_response.update_container_fleet(
    XAmzTargetUpdateContainerFleet.GAME_LIFT_UPDATE_CONTAINER_FLEET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContainerFleetErrorBody
```

**Async**

```python
result = await async_client.container_fleet_api.with_raw_response.update_container_fleet(
    XAmzTargetUpdateContainerFleet.GAME_LIFT_UPDATE_CONTAINER_FLEET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContainerFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateContainerFleetOrStr](amazon_gamelift/models/enums/x_amz_target_update_container_fleet.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateContainerFleetErrorBody](amazon_gamelift/errors/update_container_fleet_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateContainerFleetErrorBody](amazon_gamelift/errors/update_container_fleet_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ContainerGroupDefinitionApi

> Source: [ContainerGroupDefinitionApi](amazon_gamelift/apis/container_group_definition_api.py)

<details>
<summary><code>def create_container_group_definition(x_amz_target: XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateContainerGroupDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Creates a ContainerGroupDefinition that describes a set of containers for hosting your game server with Amazon GameLift Servers managed containers hosting. An Amazon GameLift Servers container group is similar to a container task or pod. Use container group definitions when you create a container fleet with CreateContainerFleet. A container group definition determines how Amazon GameLift Servers deploys your containers to each instance in a container fleet. You can maintain multiple versions of a container group definition. There are two types of container groups: A game server container group has the containers that run your game server application and supporting software. A game server container group can have these container types: Game server container. This container runs your game server. You can define one game server container in a game server container group. Support container. This container runs software in parallel with your game server. You can define up to 8 support containers in a game server group. When building a game server container group definition, you can choose to bundle your game server executable and

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_group_definition_api.with_raw_response.create_container_group_definition(
    XAmzTargetAmazonGameLiftContainerGroupDefinitionApi.GAME_LIFT_CREATE_CONTAINER_GROUP_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerGroupDefinitionErrorBody
```

**Async**

```python
result = await async_client.container_group_definition_api.with_raw_response.create_container_group_definition(
    XAmzTargetAmazonGameLiftContainerGroupDefinitionApi.GAME_LIFT_CREATE_CONTAINER_GROUP_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContainerGroupDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr](amazon_gamelift/models/enums/x_amz_target_amazon_game_lift_container_group_definition_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [CreateContainerGroupDefinitionErrorBody](amazon_gamelift/errors/create_container_group_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateContainerGroupDefinitionErrorBody](amazon_gamelift/errors/create_container_group_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_container_group_definition(x_amz_target: XAmzTargetDeleteContainerGroupDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteContainerGroupDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Request options: Deletes a container group definition. Delete an entire container group definition, including all versions. Specify the container group definition name, or use an ARN value without the version number. Delete a particular version. Specify the container group definition name and a version number, or use an ARN value that includes the version number. Keep the newest versions and delete all older versions. Specify the container group definition name and the number of versions to retain. For example, set VersionCountToRetain to 5 to delete all but the five most recent versions. Result If successful, Amazon GameLift Servers removes the container group definition versions that you request deletion for. This request will fail for any requested versions if the following is true: If the version is being used in an active fleet If the version is being deployed to a fleet in a deployment that's currently in progress. If the version is designated as a rollback definition in a fleet deployment that's currently in progress. Learn more Manage a container group definition

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_group_definition_api.with_raw_response.delete_container_group_definition(
    XAmzTargetDeleteContainerGroupDefinition.GAME_LIFT_DELETE_CONTAINER_GROUP_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContainerGroupDefinitionErrorBody
```

**Async**

```python
result = await async_client.container_group_definition_api.with_raw_response.delete_container_group_definition(
    XAmzTargetDeleteContainerGroupDefinition.GAME_LIFT_DELETE_CONTAINER_GROUP_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContainerGroupDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteContainerGroupDefinitionOrStr](amazon_gamelift/models/enums/x_amz_target_delete_container_group_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DeleteContainerGroupDefinitionErrorBody](amazon_gamelift/errors/delete_container_group_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteContainerGroupDefinitionErrorBody](amazon_gamelift/errors/delete_container_group_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_container_group_definition(x_amz_target: XAmzTargetDescribeContainerGroupDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeContainerGroupDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Retrieves the properties of a container group definition, including all container definitions in the group. Request options: Retrieve the latest version of a container group definition. Specify the container group definition name only, or use an ARN value without a version number. Retrieve a particular version. Specify the container group definition name and a version number, or use an ARN value that includes the version number. Results: If successful, this operation returns the complete properties of a container group definition version. Learn more Manage a container group definition

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_group_definition_api.with_raw_response.describe_container_group_definition(
    XAmzTargetDescribeContainerGroupDefinition.GAME_LIFT_DESCRIBE_CONTAINER_GROUP_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContainerGroupDefinitionErrorBody
```

**Async**

```python
result = await async_client.container_group_definition_api.with_raw_response.describe_container_group_definition(
    XAmzTargetDescribeContainerGroupDefinition.GAME_LIFT_DESCRIBE_CONTAINER_GROUP_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContainerGroupDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeContainerGroupDefinitionOrStr](amazon_gamelift/models/enums/x_amz_target_describe_container_group_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeContainerGroupDefinitionErrorBody](amazon_gamelift/errors/describe_container_group_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeContainerGroupDefinitionErrorBody](amazon_gamelift/errors/describe_container_group_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_container_group_definitions(x_amz_target: XAmzTargetListContainerGroupDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListContainerGroupDefinitionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Retrieves container group definitions for the Amazon Web Services account and Amazon Web Services Region. Use the pagination parameters to retrieve results in a set of sequential pages. This operation returns only the latest version of each definition. To retrieve all versions of a container group definition, use ListContainerGroupDefinitionVersions. Request options: Retrieve the most recent versions of all container group definitions. Retrieve the most recent versions of all container group definitions, filtered by type. Specify the container group type to filter on. Results: If successful, this operation returns the complete properties of a set of container group definition versions that match the request. This operation returns the list of container group definitions in no particular order.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_group_definition_api.with_raw_response.list_container_group_definitions(
    XAmzTargetListContainerGroupDefinitions.GAME_LIFT_LIST_CONTAINER_GROUP_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContainerGroupDefinitionsErrorBody
```

**Async**

```python
result = await async_client.container_group_definition_api.with_raw_response.list_container_group_definitions(
    XAmzTargetListContainerGroupDefinitions.GAME_LIFT_LIST_CONTAINER_GROUP_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContainerGroupDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListContainerGroupDefinitionsOrStr](amazon_gamelift/models/enums/x_amz_target_list_container_group_definitions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ListContainerGroupDefinitionsErrorBody](amazon_gamelift/errors/list_container_group_definitions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListContainerGroupDefinitionsErrorBody](amazon_gamelift/errors/list_container_group_definitions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_container_group_definition(x_amz_target: XAmzTargetUpdateContainerGroupDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateContainerGroupDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Updates properties in an existing container group definition. This operation doesn't replace the definition. Instead, it creates a new version of the definition and saves it separately. You can access all versions that you choose to retain. The only property you can't update is the container group type. Request options: Update based on the latest version of the container group definition. Specify the container group definition name only, or use an ARN value without a version number. Provide updated values for the properties that you want to change only. All other values remain the same as the latest version. Update based on a specific version of the container group definition. Specify the container group definition name and a source version number, or use an ARN value with a version number. Provide updated values for the properties that you want to change only. All other values remain the same as the source version. Change a game server container definition. Provide a complete set of container definitions, including the updated definition. Add or change a support container definition. Provide a complete set of container defin

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.container_group_definition_api.with_raw_response.update_container_group_definition(
    XAmzTargetUpdateContainerGroupDefinition.GAME_LIFT_UPDATE_CONTAINER_GROUP_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContainerGroupDefinitionErrorBody
```

**Async**

```python
result = await async_client.container_group_definition_api.with_raw_response.update_container_group_definition(
    XAmzTargetUpdateContainerGroupDefinition.GAME_LIFT_UPDATE_CONTAINER_GROUP_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContainerGroupDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateContainerGroupDefinitionOrStr](amazon_gamelift/models/enums/x_amz_target_update_container_group_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [UpdateContainerGroupDefinitionErrorBody](amazon_gamelift/errors/update_container_group_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateContainerGroupDefinitionErrorBody](amazon_gamelift/errors/update_container_group_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_gamelift/apis/operations.py)

<details>
<summary><code>def add_stream_group_locations(identifier: str, *, body: StreamgroupsLocationsRequest | StreamgroupsLocationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AddStreamGroupLocationsOutput, AddStreamGroupLocationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add locations that can host stream sessions. To add a location, the stream group must be in ACTIVE status. You configure locations and their corresponding capacity for each stream group. Creating a stream group in a location that's nearest to your end users can help minimize latency and improve quality. This operation provisions stream capacity at the specified locations. By default, all locations have 1 or 2 capacity, depending on the stream class option: 2 for 'High' and 1 for 'Ultra' and 'Win2022'. This operation also copies the content files of all associated applications to an internal S3 bucket at each location. This allows Amazon GameLift Streams to host performant stream sessions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.add_stream_group_locations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AddStreamGroupLocationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddStreamGroupLocationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.add_stream_group_locations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AddStreamGroupLocationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddStreamGroupLocationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | A stream group to add the specified locations to. This value is an Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. |
| <code>body</code> | <code>[StreamgroupsLocationsRequest](amazon_gamelift/models/streamgroups_locations_request.py) \| [StreamgroupsLocationsRequestDict](amazon_gamelift/models/streamgroups_locations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[AddStreamGroupLocationsOutput](amazon_gamelift/models/add_stream_group_locations_output.py), [AddStreamGroupLocationsErrorBody](amazon_gamelift/errors/add_stream_group_locations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AddStreamGroupLocationsOutput](amazon_gamelift/models/add_stream_group_locations_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[AddStreamGroupLocationsErrorBody](amazon_gamelift/errors/add_stream_group_locations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_gamelift/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_applications(identifier: str, *, body: StreamgroupsAssociationsRequest | StreamgroupsAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateApplicationsOutput, AssociateApplicationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

When you associate, or link, an application with a stream group, then Amazon GameLift Streams can launch the application using the stream group's allocated compute resources. The stream group must be in ACTIVE status. You can reverse this action by using DisassociateApplications. If a stream group does not already have a linked application, Amazon GameLift Streams will automatically assign the first application provided in ApplicationIdentifiers as the default.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_applications("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateApplicationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateApplicationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_applications("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateApplicationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | A stream group to associate to the applications. This value is an Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. |
| <code>body</code> | <code>[StreamgroupsAssociationsRequest](amazon_gamelift/models/streamgroups_associations_request.py) \| [StreamgroupsAssociationsRequestDict](amazon_gamelift/models/streamgroups_associations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[AssociateApplicationsOutput](amazon_gamelift/models/associate_applications_output.py), [AssociateApplicationsErrorBody](amazon_gamelift/errors/associate_applications_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateApplicationsOutput](amazon_gamelift/models/associate_applications_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateApplicationsErrorBody](amazon_gamelift/errors/associate_applications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_gamelift/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def claim_game_server2(x_amz_target: XAmzTargetClaimGameServerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ClaimGameServer2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Locates an available game server and temporarily reserves it to host gameplay and players. This operation is called from a game client or client service (such as a matchmaker) to request hosting resources for a new game session. In response, Amazon GameLift Servers FleetIQ locates an available game server, places it in CLAIMED status for 60 seconds, and returns connection information that players can use to connect to the game server. To claim a game server, identify a game server group. You can also specify a game server ID, although this approach bypasses Amazon GameLift Servers FleetIQ placement optimization. Optionally, include game data to pass to the game server at the start of a game session, such as a game map or player information. Add filter options to further restrict how a game server is chosen, such as only allowing game servers on ACTIVE instances to be claimed. When a game server is successfully claimed, connection information is returned. A claimed game server's utilization status remains AVAILABLE while the claim status is set to CLAIMED for up to 60 seconds. This time period gives the game server time to

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.claim_game_server2(XAmzTargetClaimGameServer.GAME_LIFT_CLAIM_GAME_SERVER)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClaimGameServer2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.claim_game_server2(
    XAmzTargetClaimGameServer.GAME_LIFT_CLAIM_GAME_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClaimGameServer2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetClaimGameServerOrStr](amazon_gamelift/models/enums/x_amz_target_claim_game_server.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ClaimGameServer2ErrorBody](amazon_gamelift/errors/claim_game_server2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ClaimGameServer2ErrorBody](amazon_gamelift/errors/claim_game_server2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_stream_session_admin_shell(identifier: str, stream_session_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateStreamSessionAdminShellOutput, CreateStreamSessionAdminShellErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an administrative terminal session with full access to the live runtime environment of the Amazon GameLift Streams stream session. Use the returned credentials (SessionId, StreamUrl and TokenValue) with the Amazon Web Services Systems Manager Session Manager plugin for the CLI to access the terminal session. The stream session must be in one of the following statuses: ACTIVE, CONNECTED, PENDING_CLIENT_RECONNECTION, or RECONNECTING. The StreamUrl is valid for 60 seconds. After it expires, call this operation again to get a new URL. The returned credentials grant full access to the live runtime environment of the Amazon GameLift Streams stream session. The operator who connects to the terminal session has the same level of access that your Amazon GameLift Streams applications have, including potentially user input, screen images, and application data files. Grant permissions to call this operation only to trusted IAM identities that require live runtime environment access.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_stream_session_admin_shell(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamSessionAdminShellOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamSessionAdminShellErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_stream_session_admin_shell(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamSessionAdminShellOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamSessionAdminShellErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | The stream group that runs this stream session. This value is an Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. |
| <code>stream_session_identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the stream session resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID: ABC123def4567. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[CreateStreamSessionAdminShellOutput](amazon_gamelift/models/create_stream_session_admin_shell_output.py), [CreateStreamSessionAdminShellErrorBody](amazon_gamelift/errors/create_stream_session_admin_shell_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateStreamSessionAdminShellOutput](amazon_gamelift/models/create_stream_session_admin_shell_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateStreamSessionAdminShellErrorBody](amazon_gamelift/errors/create_stream_session_admin_shell_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 409 | <code>[StreamSessionAccessNotReadyException](amazon_gamelift/models/stream_session_access_not_ready_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_stream_session_connection(identifier: str, stream_session_identifier: str, *, body: StreamgroupsStreamsessionsConnectionsRequest | StreamgroupsStreamsessionsConnectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateStreamSessionConnectionOutput, CreateStreamSessionConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables clients to reconnect to a stream session while preserving all session state and data in the disconnected session. This reconnection process can be initiated when a stream session is in either PENDING_CLIENT_RECONNECTION or ACTIVE status. The process works as follows: Initial disconnect: When a client disconnects or loses connection, the stream session transitions from CONNECTED to PENDING_CLIENT_RECONNECTION Reconnection time window: Clients have ConnectionTimeoutSeconds (defined in StartStreamSession) to reconnect before session termination Your backend server must call CreateStreamSessionConnection to initiate reconnection Session transitions to RECONNECTING status Reconnection completion: On successful CreateStreamSessionConnection, session status changes to ACTIVE Provide the new connection information to the requesting client Client must establish connection within ConnectionTimeoutSeconds Session terminates automatically if client fails to connect in time For more information about the stream session lifecycle, see Stream sessions in the Amazon GameLift Streams Developer Guide. To begin re-connecting to an existing stream session, specify the stream group ID and strea

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_stream_session_connection(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamSessionConnectionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamSessionConnectionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_stream_session_connection(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamSessionConnectionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamSessionConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. The stream group that you want to run this stream session with. The stream group must be in ACTIVE status. |
| <code>stream_session_identifier</code> | <code>str</code> | Amazon Resource Name (ARN) or ID that uniquely identifies the stream session resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID: ABC123def4567. The stream session must be in PENDING_CLIENT_RECONNECTION or ACTIVE status. |
| <code>body</code> | <code>[StreamgroupsStreamsessionsConnectionsRequest](amazon_gamelift/models/streamgroups_streamsessions_connections_request.py) \| [StreamgroupsStreamsessionsConnectionsRequestDict](amazon_gamelift/models/streamgroups_streamsessions_connections_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[CreateStreamSessionConnectionOutput](amazon_gamelift/models/create_stream_session_connection_output.py), [CreateStreamSessionConnectionErrorBody](amazon_gamelift/errors/create_stream_session_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateStreamSessionConnectionOutput](amazon_gamelift/models/create_stream_session_connection_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateStreamSessionConnectionErrorBody](amazon_gamelift/errors/create_stream_session_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 409 | <code>[GameliftstreamsConflictException](amazon_gamelift/models/gameliftstreams_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_container_group_port_mappings(x_amz_target: XAmzTargetDescribeContainerGroupPortMappingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeContainerGroupPortMappingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Retrieves the port mappings for a container group running on a container fleet. Port mappings show how container ports are mapped to connection ports on the fleet instance. Use this operation to find the connection port for a specific container on a fleet instance. Request options Get port mappings for a game server container group. Provide the fleet ID, set ContainerGroupType to GAME_SERVER, and specify the ComputeName for the game server container group. Get port mappings for a per-instance container group. Provide the fleet ID, set ContainerGroupType to PER_INSTANCE, and specify the InstanceId for the instance. Optionally filter results to a single container by providing a ContainerName. Results This operation returns the fleet ID, fleet ARN, location, container group definition ARN, container group type, compute name (for game server container groups), instance ID, and a list of ContainerGroupPortMapping objects. Each object contains the container name, runtime ID, and a list of port mappings that show how container ports map to connection ports on the instance. Learn more Connect to containers Create a container group de

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_container_group_port_mappings(
    XAmzTargetDescribeContainerGroupPortMappings.GAME_LIFT_DESCRIBE_CONTAINER_GROUP_PORT_MAPPINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContainerGroupPortMappingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_container_group_port_mappings(
    XAmzTargetDescribeContainerGroupPortMappings.GAME_LIFT_DESCRIBE_CONTAINER_GROUP_PORT_MAPPINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContainerGroupPortMappingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeContainerGroupPortMappingsOrStr](amazon_gamelift/models/enums/x_amz_target_describe_container_group_port_mappings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeContainerGroupPortMappingsErrorBody](amazon_gamelift/errors/describe_container_group_port_mappings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeContainerGroupPortMappingsErrorBody](amazon_gamelift/errors/describe_container_group_port_mappings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_deployment(x_amz_target: XAmzTargetDescribeFleetDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFleetDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Retrieves information about a managed container fleet deployment. Request options Get information about the latest deployment for a specific fleet. Provide the fleet ID or ARN. Get information about a specific deployment. Provide the fleet ID or ARN and the deployment ID. Results If successful, a FleetDeployment object is returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_fleet_deployment(
    XAmzTargetDescribeFleetDeployment.GAME_LIFT_DESCRIBE_FLEET_DEPLOYMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetDeploymentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_fleet_deployment(
    XAmzTargetDescribeFleetDeployment.GAME_LIFT_DESCRIBE_FLEET_DEPLOYMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFleetDeploymentOrStr](amazon_gamelift/models/enums/x_amz_target_describe_fleet_deployment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [DescribeFleetDeploymentErrorBody](amazon_gamelift/errors/describe_fleet_deployment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFleetDeploymentErrorBody](amazon_gamelift/errors/describe_fleet_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_applications(identifier: str, *, body: StreamgroupsDisassociationsRequest | StreamgroupsDisassociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateApplicationsOutput, DisassociateApplicationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

When you disassociate, or unlink, an application from a stream group, you can no longer stream this application by using that stream group's allocated compute resources. Any streams in process will continue until they terminate, which helps avoid interrupting an end-user's stream. Amazon GameLift Streams will not initiate new streams in the stream group using the disassociated application. The disassociate action does not affect the stream capacity of a stream group. To disassociate an application, the stream group must be in ACTIVE status. If you disassociate the default application, Amazon GameLift Streams will automatically choose a new default application from the remaining associated applications. To change which application is the default application, call UpdateStreamGroup and specify a new DefaultApplicationIdentifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_applications("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateApplicationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateApplicationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_applications("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateApplicationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | A stream group to disassociate these applications from. This value is an Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. |
| <code>body</code> | <code>[StreamgroupsDisassociationsRequest](amazon_gamelift/models/streamgroups_disassociations_request.py) \| [StreamgroupsDisassociationsRequestDict](amazon_gamelift/models/streamgroups_disassociations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[DisassociateApplicationsOutput](amazon_gamelift/models/disassociate_applications_output.py), [DisassociateApplicationsErrorBody](amazon_gamelift/errors/disassociate_applications_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateApplicationsOutput](amazon_gamelift/models/disassociate_applications_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateApplicationsErrorBody](amazon_gamelift/errors/disassociate_applications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_stream_session_files(identifier: str, stream_session_identifier: str, *, body: StreamgroupsStreamsessionsExportfilesRequest | StreamgroupsStreamsessionsExportfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], ExportStreamSessionFilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Export the files that your application modifies or generates in a stream session, which can help you debug or verify your application. When your application runs, it generates output files such as logs, diagnostic information, crash dumps, save files, user data, screenshots, and so on. The files can be defined by the engine or frameworks that your application uses, or information that you've programmed your application to output. You can only call this action on a stream session that is in progress, specifically in one of the following statuses ACTIVE, CONNECTED, PENDING_CLIENT_RECONNECTION, and RECONNECTING. You must provide an Amazon Simple Storage Service (Amazon S3) bucket to store the files in. When the session ends, Amazon GameLift Streams produces a compressed folder that contains all of the files and directories that were modified or created by the application during the stream session. AWS uses your security credentials to authenticate and authorize access to your Amazon S3 bucket. Amazon GameLift Streams collects the following generated and modified files. Find them in the corresponding folders in the .zip archive. application/: The folder where your application or game i

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.export_stream_session_files("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportStreamSessionFilesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.export_stream_session_files(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportStreamSessionFilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. |
| <code>stream_session_identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the stream session resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID: ABC123def4567. |
| <code>body</code> | <code>[StreamgroupsStreamsessionsExportfilesRequest](amazon_gamelift/models/streamgroups_streamsessions_exportfiles_request.py) \| [StreamgroupsStreamsessionsExportfilesRequestDict](amazon_gamelift/models/streamgroups_streamsessions_exportfiles_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;dict&#91;str, Any&#93;, [ExportStreamSessionFilesErrorBody](amazon_gamelift/errors/export_stream_session_files_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[ExportStreamSessionFilesErrorBody](amazon_gamelift/errors/export_stream_session_files_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_player_connection_details(x_amz_target: XAmzTargetGetPlayerConnectionDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetPlayerConnectionDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (server SDK 5.x or later), Container Retrieves connection details for game clients to connect to game sessions. Player gateway benefits: DDoS protection with negligible impact to latency. To enable player gateway on your fleet, set PlayerGatewayMode to ENABLED or REQUIRED when calling CreateFleet or CreateContainerFleet. How to use: After creating a game session and adding players, call this operation with the game session ID and player IDs. When player gateway is enabled, the response includes connection endpoints and player gateway tokens that your game clients can use to connect to the game session through player gateway. To learn more about player gateway integration, see DDoS protection with Amazon GameLift Servers player gateway. When player gateway is disabled or in locations where player gateway is not supported, this operation returns game server connection information without player gateway tokens, so that your game clients directly connect to the game server endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_player_connection_details(
    XAmzTargetGetPlayerConnectionDetails.GAME_LIFT_GET_PLAYER_CONNECTION_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPlayerConnectionDetailsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_player_connection_details(
    XAmzTargetGetPlayerConnectionDetails.GAME_LIFT_GET_PLAYER_CONNECTION_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPlayerConnectionDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPlayerConnectionDetailsOrStr](amazon_gamelift/models/enums/x_amz_target_get_player_connection_details.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [GetPlayerConnectionDetailsErrorBody](amazon_gamelift/errors/get_player_connection_details_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetPlayerConnectionDetailsErrorBody](amazon_gamelift/errors/get_player_connection_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_application_shader_caches(identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListApplicationShaderCachesOutput, ListApplicationShaderCachesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the shader caches associated with an Amazon GameLift Streams application. Each shader cache entry includes its status, associated stream groups, and size in bytes. Returns shader caches associated with the specified Amazon GameLift Streams application in all statuses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_application_shader_caches("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListApplicationShaderCachesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationShaderCachesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_application_shader_caches("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListApplicationShaderCachesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListApplicationShaderCachesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[ListApplicationShaderCachesOutput](amazon_gamelift/models/list_application_shader_caches_output.py), [ListApplicationShaderCachesErrorBody](amazon_gamelift/errors/list_application_shader_caches_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListApplicationShaderCachesOutput](amazon_gamelift/models/list_application_shader_caches_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListApplicationShaderCachesErrorBody](amazon_gamelift/errors/list_application_shader_caches_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_container_group_definition_versions(x_amz_target: XAmzTargetListContainerGroupDefinitionVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListContainerGroupDefinitionVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Retrieves all versions of a container group definition. Use the pagination parameters to retrieve results in a set of sequential pages. Request options: Get all versions of a specified container group definition. Specify the container group definition name or ARN value. (If the ARN value has a version number, it's ignored.) Results: If successful, this operation returns the complete properties of a set of container group definition versions that match the request. This operation returns the list of container group definitions in descending version order (latest first). Learn more Manage a container group definition

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_container_group_definition_versions(
    XAmzTargetListContainerGroupDefinitionVersions.GAME_LIFT_LIST_CONTAINER_GROUP_DEFINITION_VERSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContainerGroupDefinitionVersionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_container_group_definition_versions(
    XAmzTargetListContainerGroupDefinitionVersions.GAME_LIFT_LIST_CONTAINER_GROUP_DEFINITION_VERSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContainerGroupDefinitionVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListContainerGroupDefinitionVersionsOrStr](amazon_gamelift/models/enums/x_amz_target_list_container_group_definition_versions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ListContainerGroupDefinitionVersionsErrorBody](amazon_gamelift/errors/list_container_group_definition_versions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListContainerGroupDefinitionVersionsErrorBody](amazon_gamelift/errors/list_container_group_definition_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_fleet_deployments(x_amz_target: XAmzTargetListFleetDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListFleetDeploymentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: Container Retrieves a collection of container fleet deployments in an Amazon Web Services Region. Use the pagination parameters to retrieve results as a set of sequential pages. Request options Get a list of all deployments. Call this operation without specifying a fleet ID. Get a list of all deployments for a fleet. Specify the container fleet ID or ARN value. Results If successful, this operation returns a list of deployments that match the request parameters. A NextToken value is also returned if there are more result pages to retrieve. Deployments are returned starting with the latest.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_fleet_deployments(
    XAmzTargetListFleetDeployments.GAME_LIFT_LIST_FLEET_DEPLOYMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFleetDeploymentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_fleet_deployments(
    XAmzTargetListFleetDeployments.GAME_LIFT_LIST_FLEET_DEPLOYMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFleetDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFleetDeploymentsOrStr](amazon_gamelift/models/enums/x_amz_target_list_fleet_deployments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ListFleetDeploymentsErrorBody](amazon_gamelift/errors/list_fleet_deployments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListFleetDeploymentsErrorBody](amazon_gamelift/errors/list_fleet_deployments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_stream_group_locations(identifier: str, locations: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, RemoveStreamGroupLocationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a set of remote locations from this stream group. To remove a location, the stream group must be in ACTIVE status. When you remove a location, Amazon GameLift Streams releases allocated compute resources in that location. Stream sessions can no longer start from removed locations in a stream group. Amazon GameLift Streams also deletes the content files of all associated applications that were in Amazon GameLift Streams's internal Amazon S3 bucket at this location. You cannot remove the Amazon Web Services Region location where you initially created this stream group, known as the primary location. However, you can set the stream capacity to zero to avoid incurring costs for allocated compute resources in that location.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.remove_stream_group_locations(
    "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveStreamGroupLocationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.remove_stream_group_locations(
    "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveStreamGroupLocationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | A stream group to remove the specified locations from. This value is an Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. |
| <code>locations</code> | <code>list&#91;str&#93;</code> | A set of locations to remove this stream group. For example, us-east-1. For a complete list of locations that Amazon GameLift Streams supports, refer to Regions, quotas, and limitations in the Amazon GameLift Streams Developer Guide. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;str, [RemoveStreamGroupLocationsErrorBody](amazon_gamelift/errors/remove_stream_group_locations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[RemoveStreamGroupLocationsErrorBody](amazon_gamelift/errors/remove_stream_group_locations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def request_upload_credentials2(x_amz_target: XAmzTargetRequestUploadCredentialsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RequestUploadCredentials2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 Retrieves a fresh set of credentials for use when uploading a new set of game build files to Amazon GameLift Servers's Amazon S3. This is done as part of the build creation process; see CreateBuild. To request new credentials, specify the build ID as returned with an initial CreateBuild request. If successful, a new set of credentials are returned, along with the S3 storage location associated with the build ID. Learn more Create a Build with Files in S3 All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.request_upload_credentials2(
    XAmzTargetRequestUploadCredentials.GAME_LIFT_REQUEST_UPLOAD_CREDENTIALS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RequestUploadCredentials2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.request_upload_credentials2(
    XAmzTargetRequestUploadCredentials.GAME_LIFT_REQUEST_UPLOAD_CREDENTIALS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RequestUploadCredentials2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRequestUploadCredentialsOrStr](amazon_gamelift/models/enums/x_amz_target_request_upload_credentials.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [RequestUploadCredentials2ErrorBody](amazon_gamelift/errors/request_upload_credentials2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RequestUploadCredentials2ErrorBody](amazon_gamelift/errors/request_upload_credentials2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resolve_alias2(x_amz_target: XAmzTargetResolveAliasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResolveAlias2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Attempts to retrieve a fleet ID that is associated with an alias. Specify a unique alias identifier. If the alias has a SIMPLE routing strategy, Amazon GameLift Servers returns a fleet ID. If the alias has a TERMINAL routing strategy, the result is a TerminalRoutingStrategyException. Related actions All APIs by task

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.resolve_alias2(XAmzTargetResolveAlias.GAME_LIFT_RESOLVE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResolveAlias2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.resolve_alias2(XAmzTargetResolveAlias.GAME_LIFT_RESOLVE_ALIAS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResolveAlias2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetResolveAliasOrStr](amazon_gamelift/models/enums/x_amz_target_resolve_alias.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ResolveAlias2ErrorBody](amazon_gamelift/errors/resolve_alias2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResolveAlias2ErrorBody](amazon_gamelift/errors/resolve_alias2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resume_game_server_group2(x_amz_target: XAmzTargetResumeGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResumeGameServerGroup2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Reinstates activity on a game server group after it has been suspended. A game server group might be suspended by the SuspendGameServerGroup operation, or it might be suspended involuntarily due to a configuration problem. In the second case, you can manually resume activity on the group once the configuration problem has been resolved. Refer to the game server group status and status reason for more information on why group activity is suspended. To resume activity, specify a game server group ARN and the type of activity to be resumed. If successful, a GameServerGroup object is returned showing that the resumed activity is no longer listed in SuspendedActions. Learn more Amazon GameLift Servers FleetIQ Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.resume_game_server_group2(
    XAmzTargetResumeGameServerGroup.GAME_LIFT_RESUME_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResumeGameServerGroup2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.resume_game_server_group2(
    XAmzTargetResumeGameServerGroup.GAME_LIFT_RESUME_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResumeGameServerGroup2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetResumeGameServerGroupOrStr](amazon_gamelift/models/enums/x_amz_target_resume_game_server_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [ResumeGameServerGroup2ErrorBody](amazon_gamelift/errors/resume_game_server_group2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResumeGameServerGroup2ErrorBody](amazon_gamelift/errors/resume_game_server_group2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def revoke_stream_url(identifier: str, stream_url_identifier: str, *, body: StreamgroupsStreamurlsRevokeRequest | StreamgroupsStreamurlsRevokeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, RevokeStreamUrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revokes a stream URL so that it can no longer start new stream sessions. By default, stream sessions that are already running continue until they end on their own. To also end running sessions, set RevocationMode to REVOKE_AND_TERMINATE_SESSIONS. Revoking a stream URL is permanent. The status of the stream URL changes to REVOKED.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.revoke_stream_url("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeStreamUrlErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.revoke_stream_url("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeStreamUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. This is the stream group that owns the stream URL. |
| <code>stream_url_identifier</code> | <code>str</code> | The unique identifier of the stream URL to revoke. Specify a stream URL ID or Amazon Resource Name (ARN). Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamurl/sg-1AB2C3De4/su-1AB2C3De4. Example ID: su-1AB2C3De4. |
| <code>body</code> | <code>[StreamgroupsStreamurlsRevokeRequest](amazon_gamelift/models/streamgroups_streamurls_revoke_request.py) \| [StreamgroupsStreamurlsRevokeRequestDict](amazon_gamelift/models/streamgroups_streamurls_revoke_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;str, [RevokeStreamUrlErrorBody](amazon_gamelift/errors/revoke_stream_url_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[RevokeStreamUrlErrorBody](amazon_gamelift/errors/revoke_stream_url_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def suspend_game_server_group2(x_amz_target: XAmzTargetSuspendGameServerGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SuspendGameServerGroup2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2 (FleetIQ) Temporarily stops activity on a game server group without terminating instances or the game server group. You can restart activity by calling ResumeGameServerGroup. You can suspend the following activity: Instance type replacement - This activity evaluates the current game hosting viability of all Spot instance types that are defined for the game server group. It updates the Auto Scaling group to remove nonviable Spot Instance types, which have a higher chance of game server interruptions. It then balances capacity across the remaining viable Spot Instance types. When this activity is suspended, the Auto Scaling group continues with its current balance, regardless of viability. Instance protection, utilization metrics, and capacity scaling activities continue to be active. To suspend activity, specify a game server group ARN and the type of activity to be suspended. If successful, a GameServerGroup object is returned showing that the activity is listed in SuspendedActions. Learn more Amazon GameLift Servers FleetIQ Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.suspend_game_server_group2(
    XAmzTargetSuspendGameServerGroup.GAME_LIFT_SUSPEND_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuspendGameServerGroup2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.suspend_game_server_group2(
    XAmzTargetSuspendGameServerGroup.GAME_LIFT_SUSPEND_GAME_SERVER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuspendGameServerGroup2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSuspendGameServerGroupOrStr](amazon_gamelift/models/enums/x_amz_target_suspend_game_server_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [SuspendGameServerGroup2ErrorBody](amazon_gamelift/errors/suspend_game_server_group2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SuspendGameServerGroup2ErrorBody](amazon_gamelift/errors/suspend_game_server_group2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def terminate_game_session(x_amz_target: XAmzTargetTerminateGameSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TerminateGameSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API works with the following fleet types: EC2, Anywhere, Container Ends a game session that's currently in progress. Use this action to terminate any game session that isn't in ERROR status. Terminating a game session is the most efficient way to free up a server process when it's hosting a game session that's in a bad state or not ending properly. You can use this action to terminate a game session that's being hosted on any type of Amazon GameLift Servers fleet compute, including computes for managed EC2, managed container, and Anywhere fleets. The game server must be integrated with Amazon GameLift Servers server SDK 5.x or greater. Request options Request termination for a single game session. Provide the game session ID and the termination mode. There are two potential methods for terminating a game session: Initiate a graceful termination using the normal game session shutdown sequence. With this mode, the Amazon GameLift Servers service prompts the server process that's hosting the game session by calling the server SDK callback method OnProcessTerminate(). The callback implementation is part of the custom game server code. It might involve a variety of actions to grace

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.terminate_game_session(
    XAmzTargetTerminateGameSession.GAME_LIFT_TERMINATE_GAME_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TerminateGameSessionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.terminate_game_session(
    XAmzTargetTerminateGameSession.GAME_LIFT_TERMINATE_GAME_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TerminateGameSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTerminateGameSessionOrStr](amazon_gamelift/models/enums/x_amz_target_terminate_game_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;None, [TerminateGameSessionErrorBody](amazon_gamelift/errors/terminate_game_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TerminateGameSessionErrorBody](amazon_gamelift/errors/terminate_game_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_gamelift/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Streamgroups

> Source: [Streamgroups](amazon_gamelift/apis/streamgroups.py)

<details>
<summary><code>def create_stream_group(*, body: StreamgroupsRequest | StreamgroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateStreamGroupOutput, CreateStreamGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stream groups manage how Amazon GameLift Streams allocates resources and handles concurrent streams, allowing you to effectively manage capacity and costs. Within a stream group, you specify an application to stream, streaming locations and their capacity, and the stream class you want to use when streaming applications to your end-users. A stream class defines the hardware configuration of the compute resources that Amazon GameLift Streams will use when streaming, such as the CPU, GPU, and memory. Stream capacity represents the number of concurrent streams that can be active at a time. You set stream capacity per location, per stream group. The following capacity settings are available: Always-on capacity: This setting, if non-zero, indicates minimum streaming capacity which is allocated to you and is never released back to the service. You pay for this base level of capacity at all times, whether used or idle. Maximum capacity: This indicates the maximum capacity that the service can allocate for you. Newly created streams may take a few minutes to start. Capacity is released back to the service when idle. You pay for capacity that is allocated to you until it is released. Target

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streamgroups.with_raw_response.create_stream_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamGroupErrorBody
```

**Async**

```python
result = await async_client.streamgroups.with_raw_response.create_stream_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StreamgroupsRequest](amazon_gamelift/models/streamgroups_request.py) \| [StreamgroupsRequestDict](amazon_gamelift/models/streamgroups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[CreateStreamGroupOutput](amazon_gamelift/models/create_stream_group_output.py), [CreateStreamGroupErrorBody](amazon_gamelift/errors/create_stream_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateStreamGroupOutput](amazon_gamelift/models/create_stream_group_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateStreamGroupErrorBody](amazon_gamelift/errors/create_stream_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_gamelift/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 409 | <code>[GameliftstreamsConflictException](amazon_gamelift/models/gameliftstreams_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_stream_group(identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteStreamGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently deletes all compute resources and information related to a stream group. To delete a stream group, specify the unique stream group identifier. During the deletion process, the stream group's status is DELETING. This operation stops streams in progress and prevents new streams from starting. As a best practice, before deleting the stream group, call ListStreamSessions to check for streams in progress and take action to stop them. When you delete a stream group, any application associations referring to that stream group are automatically removed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streamgroups.with_raw_response.delete_stream_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStreamGroupErrorBody
```

**Async**

```python
result = await async_client.streamgroups.with_raw_response.delete_stream_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStreamGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;str, [DeleteStreamGroupErrorBody](amazon_gamelift/errors/delete_stream_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteStreamGroupErrorBody](amazon_gamelift/errors/delete_stream_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 409 | <code>[GameliftstreamsConflictException](amazon_gamelift/models/gameliftstreams_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stream_group(identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStreamGroupOutput, GetStreamGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves properties for a Amazon GameLift Streams stream group resource. Specify the ID of the stream group that you want to retrieve. If the operation is successful, it returns properties for the requested stream group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streamgroups.with_raw_response.get_stream_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStreamGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamGroupErrorBody
```

**Async**

```python
result = await async_client.streamgroups.with_raw_response.get_stream_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStreamGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[GetStreamGroupOutput](amazon_gamelift/models/get_stream_group_output.py), [GetStreamGroupErrorBody](amazon_gamelift/errors/get_stream_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStreamGroupOutput](amazon_gamelift/models/get_stream_group_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStreamGroupErrorBody](amazon_gamelift/errors/get_stream_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stream_groups(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListStreamGroupsOutput, ListStreamGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of all Amazon GameLift Streams stream groups that are associated with the Amazon Web Services account in use. This operation returns stream groups in all statuses, in no particular order. You can paginate the results as needed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streamgroups.with_raw_response.list_stream_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamGroupsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamGroupsErrorBody
```

**Async**

```python
result = await async_client.streamgroups.with_raw_response.list_stream_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamGroupsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A token that marks the start of the next set of results. Use this token when you retrieve results as sequential pages. To get the first page of results, omit a token value. To get the remaining pages, provide the token returned with the previous result set.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The number of results to return. Use this parameter with NextToken to return results in sequential pages. Default value is 25.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[ListStreamGroupsOutput](amazon_gamelift/models/list_stream_groups_output.py), [ListStreamGroupsErrorBody](amazon_gamelift/errors/list_stream_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListStreamGroupsOutput](amazon_gamelift/models/list_stream_groups_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListStreamGroupsErrorBody](amazon_gamelift/errors/list_stream_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_stream_group(identifier: str, *, body: StreamgroupsRequestUpdateStreamGroup | StreamgroupsRequestUpdateStreamGroupDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateStreamGroupOutput, UpdateStreamGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration settings for an Amazon GameLift Streams stream group resource. To update a stream group, it must be in ACTIVE status. You can change the description, the set of locations, and the requested capacity of a stream group per location. If you want to change the stream class, create a new stream group. Stream capacity represents the number of concurrent streams that can be active at a time. You set stream capacity per location, per stream group. The following capacity settings are available: Always-on capacity: This setting, if non-zero, indicates minimum streaming capacity which is allocated to you and is never released back to the service. You pay for this base level of capacity at all times, whether used or idle. Maximum capacity: This indicates the maximum capacity that the service can allocate for you. Newly created streams may take a few minutes to start. Capacity is released back to the service when idle. You pay for capacity that is allocated to you until it is released. Target-idle capacity: This indicates idle capacity which the service pre-allocates and holds for you in anticipation of future activity. This helps to insulate your users from capacity-a

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streamgroups.with_raw_response.update_stream_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateStreamGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStreamGroupErrorBody
```

**Async**

```python
result = await async_client.streamgroups.with_raw_response.update_stream_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateStreamGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStreamGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. |
| <code>body</code> | <code>[StreamgroupsRequestUpdateStreamGroup](amazon_gamelift/models/streamgroups_request_update_stream_group.py) \| [StreamgroupsRequestUpdateStreamGroupDict](amazon_gamelift/models/streamgroups_request_update_stream_group.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[UpdateStreamGroupOutput](amazon_gamelift/models/update_stream_group_output.py), [UpdateStreamGroupErrorBody](amazon_gamelift/errors/update_stream_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateStreamGroupOutput](amazon_gamelift/models/update_stream_group_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateStreamGroupErrorBody](amazon_gamelift/errors/update_stream_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_gamelift/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 409 | <code>[GameliftstreamsConflictException](amazon_gamelift/models/gameliftstreams_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Streamsessions

> Source: [Streamsessions](amazon_gamelift/apis/streamsessions.py)

<details>
<summary><code>def get_stream_session(identifier: str, stream_session_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStreamSessionOutput, GetStreamSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves properties for a Amazon GameLift Streams stream session resource. Specify the Amazon Resource Name (ARN) of the stream session that you want to retrieve and its stream group ARN. If the operation is successful, it returns properties for the requested resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streamsessions.with_raw_response.get_stream_session("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStreamSessionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamSessionErrorBody
```

**Async**

```python
result = await async_client.streamsessions.with_raw_response.get_stream_session(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStreamSessionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | The stream group that runs this stream session. This value is an Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. |
| <code>stream_session_identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the stream session resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID: ABC123def4567. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[GetStreamSessionOutput](amazon_gamelift/models/get_stream_session_output.py), [GetStreamSessionErrorBody](amazon_gamelift/errors/get_stream_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStreamSessionOutput](amazon_gamelift/models/get_stream_session_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStreamSessionErrorBody](amazon_gamelift/errors/get_stream_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stream_sessions(identifier: str, *, status: StatusActiveOrStr | None = None, export_files_status: ExportFilesStatusOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListStreamSessionsOutput, ListStreamSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of Amazon GameLift Streams stream sessions that a stream group is hosting. To retrieve stream sessions, specify the stream group, and optionally filter by stream session status. You can paginate the results as needed. This operation returns the requested stream sessions in no particular order.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streamsessions.with_raw_response.list_stream_sessions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamSessionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamSessionsErrorBody
```

**Async**

```python
result = await async_client.streamsessions.with_raw_response.list_stream_sessions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamSessionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | The unique identifier of a Amazon GameLift Streams stream group to retrieve the stream session for. You can use either the stream group ID or the Amazon Resource Name (ARN). |
| <code>status</code> | <code>[StatusActiveOrStr](amazon_gamelift/models/enums/status_active.py) \| None</code> | Filter by the stream session status. You can specify one status in each request to retrieve only sessions that are currently in that status.<br>**Default**: <code>None</code> |
| <code>export_files_status</code> | <code>[ExportFilesStatusOrStr](amazon_gamelift/models/enums/export_files_status.py) \| None</code> | Filter by the exported files status. You can specify one status in each request to retrieve only sessions that currently have that exported files status. Exported files can be in one of the following states: SUCCEEDED: The exported files are successfully stored in an S3 bucket. FAILED: The session ended but Amazon GameLift Streams couldn't collect and upload the files to S3. PENDING: Either the stream session is still in progress, or uploading the exported files to the S3 bucket is in progress.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token that marks the start of the next set of results. Use this token when you retrieve results as sequential pages. To get the first page of results, omit a token value. To get the remaining pages, provide the token returned with the previous result set.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The number of results to return. Use this parameter with NextToken to return results in sequential pages. Default value is 25.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[ListStreamSessionsOutput](amazon_gamelift/models/list_stream_sessions_output.py), [ListStreamSessionsErrorBody](amazon_gamelift/errors/list_stream_sessions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListStreamSessionsOutput](amazon_gamelift/models/list_stream_sessions_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListStreamSessionsErrorBody](amazon_gamelift/errors/list_stream_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stream_sessions_by_account(*, status: StatusActiveOrStr | None = None, export_files_status: ExportFilesStatusOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListStreamSessionsByAccountOutput, ListStreamSessionsByAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of Amazon GameLift Streams stream sessions that this user account has access to. In the returned list of stream sessions, the ExportFilesMetadata property only shows the Status value. To get the OutpurUri and StatusReason values, use GetStreamSession. We don't recommend using this operation to regularly check stream session statuses because it's costly. Instead, to check status updates for a specific stream session, use GetStreamSession.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streamsessions.with_raw_response.list_stream_sessions_by_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamSessionsByAccountOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamSessionsByAccountErrorBody
```

**Async**

```python
result = await async_client.streamsessions.with_raw_response.list_stream_sessions_by_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamSessionsByAccountOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamSessionsByAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>[StatusActiveOrStr](amazon_gamelift/models/enums/status_active.py) \| None</code> | Filter by the stream session status. You can specify one status in each request to retrieve only sessions that are currently in that status.<br>**Default**: <code>None</code> |
| <code>export_files_status</code> | <code>[ExportFilesStatusOrStr](amazon_gamelift/models/enums/export_files_status.py) \| None</code> | Filter by the exported files status. You can specify one status in each request to retrieve only sessions that currently have that exported files status.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token that marks the start of the next set of results. Use this token when you retrieve results as sequential pages. To get the first page of results, omit a token value. To get the remaining pages, provide the token returned with the previous result set.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The number of results to return. Use this parameter with NextToken to return results in sequential pages. Default value is 25.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[ListStreamSessionsByAccountOutput](amazon_gamelift/models/list_stream_sessions_by_account_output.py), [ListStreamSessionsByAccountErrorBody](amazon_gamelift/errors/list_stream_sessions_by_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListStreamSessionsByAccountOutput](amazon_gamelift/models/list_stream_sessions_by_account_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListStreamSessionsByAccountErrorBody](amazon_gamelift/errors/list_stream_sessions_by_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_stream_session(identifier: str, *, body: StreamgroupsStreamsessionsRequest | StreamgroupsStreamsessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartStreamSessionOutput, StartStreamSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This action initiates a new stream session and outputs connection information that clients can use to access the stream. A stream session refers to an instance of a stream that Amazon GameLift Streams transmits from the server to the end-user. A stream session runs on a compute resource that a stream group has allocated. The start stream session process works as follows: Prerequisites: You must have a stream group in ACTIVE status You must have idle or on-demand capacity in a stream group in the location you want to stream from You must have at least one application associated to the stream group (use AssociateApplications if needed) Start stream request: Your backend server calls StartStreamSession to initiate connection Amazon GameLift Streams creates the stream session resource, assigns an Amazon Resource Name (ARN) value, and begins searching for available stream capacity to run the stream Session transitions to ACTIVATING status Placement completion: If Amazon GameLift Streams is successful in finding capacity for the stream, the stream session status changes to ACTIVE status and StartStreamSession returns stream connection information If Amazon GameLift Streams was not succes

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streamsessions.with_raw_response.start_stream_session("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartStreamSessionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartStreamSessionErrorBody
```

**Async**

```python
result = await async_client.streamsessions.with_raw_response.start_stream_session("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartStreamSessionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartStreamSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | The stream group to run this stream session with. This value is an Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. |
| <code>body</code> | <code>[StreamgroupsStreamsessionsRequest](amazon_gamelift/models/streamgroups_streamsessions_request.py) \| [StreamgroupsStreamsessionsRequestDict](amazon_gamelift/models/streamgroups_streamsessions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[StartStreamSessionOutput](amazon_gamelift/models/start_stream_session_output.py), [StartStreamSessionErrorBody](amazon_gamelift/errors/start_stream_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartStreamSessionOutput](amazon_gamelift/models/start_stream_session_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartStreamSessionErrorBody](amazon_gamelift/errors/start_stream_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 409 | <code>[GameliftstreamsConflictException](amazon_gamelift/models/gameliftstreams_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def terminate_stream_session(identifier: str, stream_session_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, TerminateStreamSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently terminates an active stream session. When called, the stream session status changes to TERMINATING. You can terminate a stream session in any status except ACTIVATING. If the stream session is in ACTIVATING status, an exception is thrown.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streamsessions.with_raw_response.terminate_stream_session("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TerminateStreamSessionErrorBody
```

**Async**

```python
result = await async_client.streamsessions.with_raw_response.terminate_stream_session(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TerminateStreamSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. The stream group that runs this stream session. |
| <code>stream_session_identifier</code> | <code>str</code> | Amazon Resource Name (ARN) or ID that uniquely identifies the stream session resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID: ABC123def4567. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;str, [TerminateStreamSessionErrorBody](amazon_gamelift/errors/terminate_stream_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[TerminateStreamSessionErrorBody](amazon_gamelift/errors/terminate_stream_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Streamurls

> Source: [Streamurls](amazon_gamelift/apis/streamurls.py)

<details>
<summary><code>def create_stream_url(identifier: str, *, body: StreamgroupsStreamurlsRequest | StreamgroupsStreamurlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateStreamUrlOutput, CreateStreamUrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a stream URL that grants temporary access to a stream session in a web browser without requiring an Amazon Web Services account or client integration. You can use the stream URL to start a stream session up to the number of times set by UsageLimit, until it expires after UrlExpiresAfterMinutes. Each successful use starts a new stream session. To make the request idempotent, provide a ClientToken.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streamurls.with_raw_response.create_stream_url("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamUrlOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamUrlErrorBody
```

**Async**

```python
result = await async_client.streamurls.with_raw_response.create_stream_url("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamUrlOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. The stream session runs in this stream group. |
| <code>body</code> | <code>[StreamgroupsStreamurlsRequest](amazon_gamelift/models/streamgroups_streamurls_request.py) \| [StreamgroupsStreamurlsRequestDict](amazon_gamelift/models/streamgroups_streamurls_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[CreateStreamUrlOutput](amazon_gamelift/models/create_stream_url_output.py), [CreateStreamUrlErrorBody](amazon_gamelift/errors/create_stream_url_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateStreamUrlOutput](amazon_gamelift/models/create_stream_url_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateStreamUrlErrorBody](amazon_gamelift/errors/create_stream_url_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_gamelift/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 409 | <code>[GameliftstreamsConflictException](amazon_gamelift/models/gameliftstreams_conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stream_url(identifier: str, stream_url_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStreamUrlOutput, GetStreamUrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves properties for a stream URL, including its current status, usage, and the stream sessions started through it. If you delete the stream group or application that backs the stream URL, this operation updates the status of the stream URL to REVOKED.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streamurls.with_raw_response.get_stream_url("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStreamUrlOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamUrlErrorBody
```

**Async**

```python
result = await async_client.streamurls.with_raw_response.get_stream_url("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStreamUrlOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4. This is the stream group that owns the stream URL. |
| <code>stream_url_identifier</code> | <code>str</code> | The unique identifier of the stream URL. Specify a stream URL ID or Amazon Resource Name (ARN). Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamurl/sg-1AB2C3De4/su-1AB2C3De4. Example ID: su-1AB2C3De4. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[GetStreamUrlOutput](amazon_gamelift/models/get_stream_url_output.py), [GetStreamUrlErrorBody](amazon_gamelift/errors/get_stream_url_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStreamUrlOutput](amazon_gamelift/models/get_stream_url_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStreamUrlErrorBody](amazon_gamelift/errors/get_stream_url_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_gamelift/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stream_urls(*, status: StatusListStreamUrlsOrStr | None = None, stream_group_identifier: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListStreamUrlsOutput, ListStreamUrlsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of the stream URLs in the current Amazon Web Services Region for your Amazon Web Services account. You can filter the results by status or by stream group. Use the pagination parameters to retrieve results as a set of sequential pages. If you delete the stream group or application that backs a stream URL, this operation updates that stream URL's status to REVOKED.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streamurls.with_raw_response.list_stream_urls()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamUrlsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamUrlsErrorBody
```

**Async**

```python
result = await async_client.streamurls.with_raw_response.list_stream_urls()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamUrlsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamUrlsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>[StatusListStreamUrlsOrStr](amazon_gamelift/models/enums/status_list_stream_urls.py) \| None</code> | Filters the list to stream URLs with the specified status. ACTIVE: The stream URL is valid and can start stream sessions. EXPIRED: The stream URL has passed its expiration time and can no longer start stream sessions. REVOKED: The stream URL was revoked and can no longer start stream sessions. LIMIT_REACHED: The stream URL has been used the maximum number of times and can no longer start stream sessions.<br>**Default**: <code>None</code> |
| <code>stream_group_identifier</code> | <code>str \| None</code> | Filters the list to stream URLs that belong to the specified stream group. This value is an Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token that marks the start of the next set of results. Use this token when you retrieve results as sequential pages. To get the first page of results, omit a token value. To get the remaining pages, provide the token returned with the previous result set.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per page. Valid values are 1-100. The default is 25.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_gamelift/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_gamelift/core/results.py)&#91;[ListStreamUrlsOutput](amazon_gamelift/models/list_stream_urls_output.py), [ListStreamUrlsErrorBody](amazon_gamelift/errors/list_stream_urls_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListStreamUrlsOutput](amazon_gamelift/models/list_stream_urls_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListStreamUrlsErrorBody](amazon_gamelift/errors/list_stream_urls_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_gamelift/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_gamelift/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_gamelift/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_gamelift/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_gamelift/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

