<!-- Generated file — do not edit; regenerated with the SDK. -->

# Streamsessions — operations

Accessor: `client.streamsessions` · Source: `amazon_gamelift/apis/streamsessions.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.streamsessions.get_stream_session

- **Route**: `GET /streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_stream_session(identifier: str, stream_session_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`, `stream_session_identifier`
- **Params**: `identifier` — path `Identifier` · `stream_session_identifier` — path `StreamSessionIdentifier`
- **Returns (parsed)**: `GetStreamSessionOutput`
- **Returns (raw)**: `ApiResult[GetStreamSessionOutput, GetStreamSessionErrorBody]`
- **Error**: `GetStreamSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStreamSessionOutput` | `amazon_gamelift/models/get_stream_session_output.py` |
| `GetStreamSessionErrorBody` | `amazon_gamelift/errors/get_stream_session_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.streamsessions.list_stream_sessions

- **Route**: `GET /streamgroups/{Identifier}/streamsessions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_stream_sessions(identifier: str, *, status: StatusActiveOrStr | None = None, export_files_status: ExportFilesStatusOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier` · `status` — query `Status` · `export_files_status` — query `ExportFilesStatus` · `next_token` — query `NextToken` · `max_results` — query `MaxResults`
- **Returns (parsed)**: `ListStreamSessionsOutput`
- **Returns (raw)**: `ApiResult[ListStreamSessionsOutput, ListStreamSessionsErrorBody]`
- **Error**: `ListStreamSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusActiveOrStr` | `amazon_gamelift/models/enums/status_active.py` |
| `ExportFilesStatusOrStr` | `amazon_gamelift/models/enums/export_files_status.py` |
| `ListStreamSessionsOutput` | `amazon_gamelift/models/list_stream_sessions_output.py` |
| `ListStreamSessionsErrorBody` | `amazon_gamelift/errors/list_stream_sessions_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.streamsessions.list_stream_sessions_by_account

- **Route**: `GET /streamsessions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_stream_sessions_by_account(*, status: StatusActiveOrStr | None = None, export_files_status: ExportFilesStatusOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query `Status` · `export_files_status` — query `ExportFilesStatus` · `next_token` — query `NextToken` · `max_results` — query `MaxResults`
- **Returns (parsed)**: `ListStreamSessionsByAccountOutput`
- **Returns (raw)**: `ApiResult[ListStreamSessionsByAccountOutput, ListStreamSessionsByAccountErrorBody]`
- **Error**: `ListStreamSessionsByAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusActiveOrStr` | `amazon_gamelift/models/enums/status_active.py` |
| `ExportFilesStatusOrStr` | `amazon_gamelift/models/enums/export_files_status.py` |
| `ListStreamSessionsByAccountOutput` | `amazon_gamelift/models/list_stream_sessions_by_account_output.py` |
| `ListStreamSessionsByAccountErrorBody` | `amazon_gamelift/errors/list_stream_sessions_by_account_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.streamsessions.start_stream_session

- **Route**: `POST /streamgroups/{Identifier}/streamsessions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def start_stream_session(identifier: str, *, body: StreamgroupsStreamsessionsRequest | StreamgroupsStreamsessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier` · `body` — JSON body
- **Returns (parsed)**: `StartStreamSessionOutput`
- **Returns (raw)**: `ApiResult[StartStreamSessionOutput, StartStreamSessionErrorBody]`
- **Error**: `StartStreamSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `GameliftstreamsConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamgroupsStreamsessionsRequest` | `amazon_gamelift/models/streamgroups_streamsessions_request.py` |
| `StreamgroupsStreamsessionsRequestDict` | `amazon_gamelift/models/streamgroups_streamsessions_request.py` |
| `StartStreamSessionOutput` | `amazon_gamelift/models/start_stream_session_output.py` |
| `StartStreamSessionErrorBody` | `amazon_gamelift/errors/start_stream_session_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `GameliftstreamsConflictException` | `amazon_gamelift/models/gameliftstreams_conflict_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

### client.streamsessions.terminate_stream_session

- **Route**: `DELETE /streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def terminate_stream_session(identifier: str, stream_session_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`, `stream_session_identifier`
- **Params**: `identifier` — path `Identifier` · `stream_session_identifier` — path `StreamSessionIdentifier`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, TerminateStreamSessionErrorBody]`
- **Error**: `TerminateStreamSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TerminateStreamSessionErrorBody` | `amazon_gamelift/errors/terminate_stream_session_error.py` |
| `ValidationException` | `amazon_gamelift/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_gamelift/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_gamelift/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_gamelift/models/throttling_exception.py` |
| `InternalServerException` | `amazon_gamelift/models/internal_server_exception.py` |

