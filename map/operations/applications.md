<!-- Generated file — do not edit; regenerated with the SDK. -->

# Applications — operations

Accessor: `client.applications` · Source: `amazon_gamelift/apis/applications.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.applications.create_application

- **Route**: `POST /applications`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_application(*, body: ApplicationsRequest | ApplicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateApplicationOutput`
- **Returns (raw)**: `ApiResult[CreateApplicationOutput, CreateApplicationErrorBody]`
- **Error**: `CreateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `GameliftstreamsConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsRequest` | `amazon_gamelift/models/applications_request.py` |
| `ApplicationsRequestDict` | `amazon_gamelift/models/applications_request.py` |
| `CreateApplicationOutput` | `amazon_gamelift/models/create_application_output.py` |
| `CreateApplicationErrorBody` | `amazon_gamelift/errors/create_application_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_gamelift/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `GameliftstreamsConflictException` | `amazon_gamelift/models/gameliftstreams_conflict_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.applications.delete_application

- **Route**: `DELETE /applications/{Identifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_application(identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteApplicationErrorBody]`
- **Error**: `DeleteApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `GameliftstreamsConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApplicationErrorBody` | `amazon_gamelift/errors/delete_application_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `GameliftstreamsConflictException` | `amazon_gamelift/models/gameliftstreams_conflict_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.applications.get_application

- **Route**: `GET /applications/{Identifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_application(identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier`
- **Returns (parsed)**: `GetApplicationOutput`
- **Returns (raw)**: `ApiResult[GetApplicationOutput, GetApplicationErrorBody]`
- **Error**: `GetApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetApplicationOutput` | `amazon_gamelift/models/get_application_output.py` |
| `GetApplicationErrorBody` | `amazon_gamelift/errors/get_application_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.applications.list_applications

- **Route**: `GET /applications`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_applications(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `NextToken` · `max_results` — query `MaxResults`
- **Returns (parsed)**: `ListApplicationsOutput`
- **Returns (raw)**: `ApiResult[ListApplicationsOutput, ListApplicationsErrorBody]`
- **Error**: `ListApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListApplicationsOutput` | `amazon_gamelift/models/list_applications_output.py` |
| `ListApplicationsErrorBody` | `amazon_gamelift/errors/list_applications_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.applications.update_application

- **Route**: `PATCH /applications/{Identifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_application(identifier: str, *, body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateApplicationOutput`
- **Returns (raw)**: `ApiResult[UpdateApplicationOutput, UpdateApplicationErrorBody]`
- **Error**: `UpdateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsRequestUpdateApplication` | `amazon_gamelift/models/applications_request_update_application.py` |
| `ApplicationsRequestUpdateApplicationDict` | `amazon_gamelift/models/applications_request_update_application.py` |
| `UpdateApplicationOutput` | `amazon_gamelift/models/update_application_output.py` |
| `UpdateApplicationErrorBody` | `amazon_gamelift/errors/update_application_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

