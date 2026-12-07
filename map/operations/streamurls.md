<!-- Generated file — do not edit; regenerated with the SDK. -->

# Streamurls — operations

Accessor: `client.streamurls` · Source: `amazon_gamelift/apis/streamurls.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.streamurls.create_stream_url

- **Route**: `POST /streamgroups/{Identifier}/streamurls`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_stream_url(identifier: str, *, body: StreamgroupsStreamurlsRequest | StreamgroupsStreamurlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier` · `body` — JSON body
- **Returns (parsed)**: `CreateStreamUrlOutput`
- **Returns (raw)**: `ApiResult[CreateStreamUrlOutput, CreateStreamUrlErrorBody]`
- **Error**: `CreateStreamUrlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `GameliftstreamsConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamgroupsStreamurlsRequest` | `amazon_gamelift/models/streamgroups_streamurls_request.py` |
| `StreamgroupsStreamurlsRequestDict` | `amazon_gamelift/models/streamgroups_streamurls_request.py` |
| `CreateStreamUrlOutput` | `amazon_gamelift/models/create_stream_url_output.py` |
| `CreateStreamUrlErrorBody` | `amazon_gamelift/errors/create_stream_url_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_gamelift/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `GameliftstreamsConflictException` | `amazon_gamelift/models/gameliftstreams_conflict_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.streamurls.get_stream_url

- **Route**: `GET /streamgroups/{Identifier}/streamurls/{StreamUrlIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_stream_url(identifier: str, stream_url_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`, `stream_url_identifier`
- **Params**: `identifier` — path `Identifier` · `stream_url_identifier` — path `StreamUrlIdentifier`
- **Returns (parsed)**: `GetStreamUrlOutput`
- **Returns (raw)**: `ApiResult[GetStreamUrlOutput, GetStreamUrlErrorBody]`
- **Error**: `GetStreamUrlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStreamUrlOutput` | `amazon_gamelift/models/get_stream_url_output.py` |
| `GetStreamUrlErrorBody` | `amazon_gamelift/errors/get_stream_url_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.streamurls.list_stream_urls

- **Route**: `GET /streamurls`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_stream_urls(*, status: StatusListStreamUrlsOrStr | None = None, stream_group_identifier: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query `Status` · `stream_group_identifier` — query `StreamGroupIdentifier` · `next_token` — query `NextToken` · `max_results` — query `MaxResults`
- **Returns (parsed)**: `ListStreamUrlsOutput`
- **Returns (raw)**: `ApiResult[ListStreamUrlsOutput, ListStreamUrlsErrorBody]`
- **Error**: `ListStreamUrlsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListStreamUrlsOrStr` | `amazon_gamelift/models/enums/status_list_stream_urls.py` |
| `ListStreamUrlsOutput` | `amazon_gamelift/models/list_stream_urls_output.py` |
| `ListStreamUrlsErrorBody` | `amazon_gamelift/errors/list_stream_urls_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

