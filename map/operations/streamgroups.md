<!-- Generated file — do not edit; regenerated with the SDK. -->

# Streamgroups — operations

Accessor: `client.streamgroups` · Source: `amazon_gamelift/apis/streamgroups.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.streamgroups.create_stream_group

- **Route**: `POST /streamgroups`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_stream_group(*, body: StreamgroupsRequest | StreamgroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateStreamGroupOutput`
- **Returns (raw)**: `ApiResult[CreateStreamGroupOutput, CreateStreamGroupErrorBody]`
- **Error**: `CreateStreamGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `GameliftstreamsConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamgroupsRequest` | `amazon_gamelift/models/streamgroups_request.py` |
| `StreamgroupsRequestDict` | `amazon_gamelift/models/streamgroups_request.py` |
| `CreateStreamGroupOutput` | `amazon_gamelift/models/create_stream_group_output.py` |
| `CreateStreamGroupErrorBody` | `amazon_gamelift/errors/create_stream_group_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_gamelift/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `GameliftstreamsConflictException` | `amazon_gamelift/models/gameliftstreams_conflict_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.streamgroups.delete_stream_group

- **Route**: `DELETE /streamgroups/{Identifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_stream_group(identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteStreamGroupErrorBody]`
- **Error**: `DeleteStreamGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `GameliftstreamsConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteStreamGroupErrorBody` | `amazon_gamelift/errors/delete_stream_group_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `GameliftstreamsConflictException` | `amazon_gamelift/models/gameliftstreams_conflict_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.streamgroups.get_stream_group

- **Route**: `GET /streamgroups/{Identifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_stream_group(identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier`
- **Returns (parsed)**: `GetStreamGroupOutput`
- **Returns (raw)**: `ApiResult[GetStreamGroupOutput, GetStreamGroupErrorBody]`
- **Error**: `GetStreamGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStreamGroupOutput` | `amazon_gamelift/models/get_stream_group_output.py` |
| `GetStreamGroupErrorBody` | `amazon_gamelift/errors/get_stream_group_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.streamgroups.list_stream_groups

- **Route**: `GET /streamgroups`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_stream_groups(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `NextToken` · `max_results` — query `MaxResults`
- **Returns (parsed)**: `ListStreamGroupsOutput`
- **Returns (raw)**: `ApiResult[ListStreamGroupsOutput, ListStreamGroupsErrorBody]`
- **Error**: `ListStreamGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStreamGroupsOutput` | `amazon_gamelift/models/list_stream_groups_output.py` |
| `ListStreamGroupsErrorBody` | `amazon_gamelift/errors/list_stream_groups_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.streamgroups.update_stream_group

- **Route**: `PATCH /streamgroups/{Identifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_stream_group(identifier: str, *, body: StreamgroupsRequestUpdateStreamGroup | StreamgroupsRequestUpdateStreamGroupDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateStreamGroupOutput`
- **Returns (raw)**: `ApiResult[UpdateStreamGroupOutput, UpdateStreamGroupErrorBody]`
- **Error**: `UpdateStreamGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `GameliftstreamsConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamgroupsRequestUpdateStreamGroup` | `amazon_gamelift/models/streamgroups_request_update_stream_group.py` |
| `StreamgroupsRequestUpdateStreamGroupDict` | `amazon_gamelift/models/streamgroups_request_update_stream_group.py` |
| `UpdateStreamGroupOutput` | `amazon_gamelift/models/update_stream_group_output.py` |
| `UpdateStreamGroupErrorBody` | `amazon_gamelift/errors/update_stream_group_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_gamelift/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `GameliftstreamsConflictException` | `amazon_gamelift/models/gameliftstreams_conflict_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

