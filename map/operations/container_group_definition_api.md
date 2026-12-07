<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContainerGroupDefinitionApi — operations

Accessor: `client.container_group_definition_api` · Source: `amazon_gamelift/apis/container_group_definition_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.container_group_definition_api.create_container_group_definition

- **Route**: `POST /#CreateContainerGroupDefinition`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_container_group_definition(x_amz_target: XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateContainerGroupDefinitionErrorBody]`
- **Error**: `CreateContainerGroupDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr` | `amazon_gamelift/models/enums/x_amz_target_amazon_game_lift_container_group_definition_api.py` |
| `CreateContainerGroupDefinitionErrorBody` | `amazon_gamelift/errors/create_container_group_definition_error.py` |

### client.container_group_definition_api.delete_container_group_definition

- **Route**: `POST /#DeleteContainerGroupDefinition`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_container_group_definition(x_amz_target: XAmzTargetDeleteContainerGroupDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteContainerGroupDefinitionErrorBody]`
- **Error**: `DeleteContainerGroupDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteContainerGroupDefinitionOrStr` | `amazon_gamelift/models/enums/x_amz_target_delete_container_group_definition.py` |
| `DeleteContainerGroupDefinitionErrorBody` | `amazon_gamelift/errors/delete_container_group_definition_error.py` |

### client.container_group_definition_api.describe_container_group_definition

- **Route**: `POST /#DescribeContainerGroupDefinition`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_container_group_definition(x_amz_target: XAmzTargetDescribeContainerGroupDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeContainerGroupDefinitionErrorBody]`
- **Error**: `DescribeContainerGroupDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeContainerGroupDefinitionOrStr` | `amazon_gamelift/models/enums/x_amz_target_describe_container_group_definition.py` |
| `DescribeContainerGroupDefinitionErrorBody` | `amazon_gamelift/errors/describe_container_group_definition_error.py` |

### client.container_group_definition_api.list_container_group_definitions

- **Route**: `POST /#ListContainerGroupDefinitions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_container_group_definitions(x_amz_target: XAmzTargetListContainerGroupDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListContainerGroupDefinitionsErrorBody]`
- **Error**: `ListContainerGroupDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListContainerGroupDefinitionsOrStr` | `amazon_gamelift/models/enums/x_amz_target_list_container_group_definitions.py` |
| `ListContainerGroupDefinitionsErrorBody` | `amazon_gamelift/errors/list_container_group_definitions_error.py` |

### client.container_group_definition_api.update_container_group_definition

- **Route**: `POST /#UpdateContainerGroupDefinition`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_container_group_definition(x_amz_target: XAmzTargetUpdateContainerGroupDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateContainerGroupDefinitionErrorBody]`
- **Error**: `UpdateContainerGroupDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateContainerGroupDefinitionOrStr` | `amazon_gamelift/models/enums/x_amz_target_update_container_group_definition.py` |
| `UpdateContainerGroupDefinitionErrorBody` | `amazon_gamelift/errors/update_container_group_definition_error.py` |

