<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContainerFleetApi — operations

Accessor: `client.container_fleet_api` · Source: `amazon_gamelift/apis/container_fleet_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.container_fleet_api.create_container_fleet

- **Route**: `POST /#CreateContainerFleet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_container_fleet(x_amz_target: XAmzTargetAmazonGameLiftContainerFleetApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateContainerFleetErrorBody]`
- **Error**: `CreateContainerFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonGameLiftContainerFleetApiOrStr` | `amazon_gamelift/models/enums/x_amz_target_amazon_game_lift_container_fleet_api.py` |
| `CreateContainerFleetErrorBody` | `amazon_gamelift/errors/create_container_fleet_error.py` |

### client.container_fleet_api.delete_container_fleet

- **Route**: `POST /#DeleteContainerFleet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_container_fleet(x_amz_target: XAmzTargetDeleteContainerFleetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteContainerFleetErrorBody]`
- **Error**: `DeleteContainerFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteContainerFleetOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_container_fleet.py` |
| `DeleteContainerFleetErrorBody` | `amazon_gamelift/errors/delete_container_fleet_error.py` |

### client.container_fleet_api.describe_container_fleet

- **Route**: `POST /#DescribeContainerFleet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_container_fleet(x_amz_target: XAmzTargetDescribeContainerFleetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeContainerFleetErrorBody]`
- **Error**: `DescribeContainerFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeContainerFleetOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_container_fleet.py` |
| `DescribeContainerFleetErrorBody` | `amazon_gamelift/errors/describe_container_fleet_error.py` |

### client.container_fleet_api.list_container_fleets

- **Route**: `POST /#ListContainerFleets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_container_fleets(x_amz_target: XAmzTargetListContainerFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListContainerFleetsErrorBody]`
- **Error**: `ListContainerFleetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListContainerFleetsOrStr` | `amazon_gamelift/models/enums/x_amz_target_list_container_fleets.py` |
| `ListContainerFleetsErrorBody` | `amazon_gamelift/errors/list_container_fleets_error.py` |

### client.container_fleet_api.update_container_fleet

- **Route**: `POST /#UpdateContainerFleet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_container_fleet(x_amz_target: XAmzTargetUpdateContainerFleetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateContainerFleetErrorBody]`
- **Error**: `UpdateContainerFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateContainerFleetOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_container_fleet.py` |
| `UpdateContainerFleetErrorBody` | `amazon_gamelift/errors/update_container_fleet_error.py` |

