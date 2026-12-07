from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_stream_session_error import GetStreamSessionErrorBody, get_stream_session_error_mapper
from ..errors.list_stream_sessions_by_account_error import (
    ListStreamSessionsByAccountErrorBody,
    list_stream_sessions_by_account_error_mapper,
)
from ..errors.list_stream_sessions_error import ListStreamSessionsErrorBody, list_stream_sessions_error_mapper
from ..errors.start_stream_session_error import StartStreamSessionErrorBody, start_stream_session_error_mapper
from ..errors.terminate_stream_session_error import (
    TerminateStreamSessionErrorBody,
    terminate_stream_session_error_mapper,
)
from ..models.enums.export_files_status import ExportFilesStatusOrStr
from ..models.enums.status_active import StatusActiveOrStr
from ..models.get_stream_session_output import GetStreamSessionOutput
from ..models.list_stream_sessions_by_account_output import ListStreamSessionsByAccountOutput
from ..models.list_stream_sessions_output import ListStreamSessionsOutput
from ..models.start_stream_session_output import StartStreamSessionOutput
from ..models.streamgroups_streamsessions_request import (
    StreamgroupsStreamsessionsRequest,
    StreamgroupsStreamsessionsRequestDict,
)
from ..server.server import Server


class Streamsessions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StreamsessionsWithRawResponse(client, server, auth)

    def get_stream_session(
        self, identifier: str, stream_session_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetStreamSessionOutput:
        """Retrieves properties for a Amazon GameLift Streams stream session resource. Specify the Amazon Resource Name
        (ARN) of the stream session that you want to retrieve and its stream group ARN. If the operation is successful,
        it returns properties for the requested resource.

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
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_stream_session(
                identifier, stream_session_identifier, request_options=request_options
            ),
        )

    def list_stream_sessions(
        self,
        identifier: str,
        *,
        status: StatusActiveOrStr | None = None,
        export_files_status: ExportFilesStatusOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStreamSessionsOutput:
        """Retrieves a list of Amazon GameLift Streams stream sessions that a stream group is hosting. To retrieve
        stream sessions, specify the stream group, and optionally filter by stream session status. You can paginate the
        results as needed. This operation returns the requested stream sessions in no particular order.

        Args:
            identifier: The unique identifier of a Amazon GameLift Streams stream group to retrieve the stream session
                for. You can use either the stream group ID or the Amazon Resource Name (ARN).
            status: Filter by the stream session status. You can specify one status in each request to retrieve only
                sessions that are currently in that status.
            export_files_status: Filter by the exported files status. You can specify one status in each request to
                retrieve only sessions that currently have that exported files status. Exported files can be in one of
                the following states: SUCCEEDED: The exported files are successfully stored in an S3 bucket. FAILED: The
                session ended but Amazon GameLift Streams couldn't collect and upload the files to S3. PENDING: Either
                the stream session is still in progress, or uploading the exported files to the S3 bucket is in
                progress.
            next_token: The token that marks the start of the next set of results. Use this token when you retrieve
                results as sequential pages. To get the first page of results, omit a token value. To get the remaining
                pages, provide the token returned with the previous result set.
            max_results: The number of results to return. Use this parameter with NextToken to return results in
                sequential pages. Default value is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_stream_sessions(
                identifier,
                status=status,
                export_files_status=export_files_status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_stream_sessions_by_account(
        self,
        *,
        status: StatusActiveOrStr | None = None,
        export_files_status: ExportFilesStatusOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStreamSessionsByAccountOutput:
        """Retrieves a list of Amazon GameLift Streams stream sessions that this user account has access to. In the
        returned list of stream sessions, the ExportFilesMetadata property only shows the Status value. To get the
        OutpurUri and StatusReason values, use GetStreamSession. We don't recommend using this operation to regularly
        check stream session statuses because it's costly. Instead, to check status updates for a specific stream
        session, use GetStreamSession.

        Args:
            status: Filter by the stream session status. You can specify one status in each request to retrieve only
                sessions that are currently in that status.
            export_files_status: Filter by the exported files status. You can specify one status in each request to
                retrieve only sessions that currently have that exported files status.
            next_token: The token that marks the start of the next set of results. Use this token when you retrieve
                results as sequential pages. To get the first page of results, omit a token value. To get the remaining
                pages, provide the token returned with the previous result set.
            max_results: The number of results to return. Use this parameter with NextToken to return results in
                sequential pages. Default value is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_stream_sessions_by_account(
                status=status,
                export_files_status=export_files_status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def start_stream_session(
        self,
        identifier: str,
        *,
        body: StreamgroupsStreamsessionsRequest | StreamgroupsStreamsessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartStreamSessionOutput:
        """This action initiates a new stream session and outputs connection information that clients can use to access
        the stream. A stream session refers to an instance of a stream that Amazon GameLift Streams transmits from the
        server to the end-user. A stream session runs on a compute resource that a stream group has allocated. The start
        stream session process works as follows: Prerequisites: You must have a stream group in ACTIVE status You must
        have idle or on-demand capacity in a stream group in the location you want to stream from You must have at least
        one application associated to the stream group (use AssociateApplications if needed) Start stream request: Your
        backend server calls StartStreamSession to initiate connection Amazon GameLift Streams creates the stream
        session resource, assigns an Amazon Resource Name (ARN) value, and begins searching for available stream
        capacity to run the stream Session transitions to ACTIVATING status Placement completion: If Amazon GameLift
        Streams is successful in finding capacity for the stream, the stream session status changes to ACTIVE status and
        StartStreamSession returns stream connection information If Amazon GameLift Streams was not succes

        Args:
            identifier: The stream group to run this stream session with. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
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
            self._with_raw_response.start_stream_session(identifier, body=body, request_options=request_options)
        )

    def terminate_stream_session(
        self, identifier: str, stream_session_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Permanently terminates an active stream session. When called, the stream session status changes to
        TERMINATING. You can terminate a stream session in any status except ACTIVATING. If the stream session is in
        ACTIVATING status, an exception is thrown.

        Args:
            identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                The stream group that runs this stream session.
            stream_session_identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.terminate_stream_session(
                identifier, stream_session_identifier, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> StreamsessionsWithRawResponse:
        return self._with_raw_response


class AsyncStreamsessions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStreamsessionsWithRawResponse(client, server, auth)

    async def get_stream_session(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStreamSessionOutput:
        """Retrieves properties for a Amazon GameLift Streams stream session resource. Specify the Amazon Resource Name
        (ARN) of the stream session that you want to retrieve and its stream group ARN. If the operation is successful,
        it returns properties for the requested resource.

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
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_stream_session(
                identifier, stream_session_identifier, request_options=request_options
            ),
        )

    async def list_stream_sessions(
        self,
        identifier: str,
        *,
        status: StatusActiveOrStr | None = None,
        export_files_status: ExportFilesStatusOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStreamSessionsOutput:
        """Retrieves a list of Amazon GameLift Streams stream sessions that a stream group is hosting. To retrieve
        stream sessions, specify the stream group, and optionally filter by stream session status. You can paginate the
        results as needed. This operation returns the requested stream sessions in no particular order.

        Args:
            identifier: The unique identifier of a Amazon GameLift Streams stream group to retrieve the stream session
                for. You can use either the stream group ID or the Amazon Resource Name (ARN).
            status: Filter by the stream session status. You can specify one status in each request to retrieve only
                sessions that are currently in that status.
            export_files_status: Filter by the exported files status. You can specify one status in each request to
                retrieve only sessions that currently have that exported files status. Exported files can be in one of
                the following states: SUCCEEDED: The exported files are successfully stored in an S3 bucket. FAILED: The
                session ended but Amazon GameLift Streams couldn't collect and upload the files to S3. PENDING: Either
                the stream session is still in progress, or uploading the exported files to the S3 bucket is in
                progress.
            next_token: The token that marks the start of the next set of results. Use this token when you retrieve
                results as sequential pages. To get the first page of results, omit a token value. To get the remaining
                pages, provide the token returned with the previous result set.
            max_results: The number of results to return. Use this parameter with NextToken to return results in
                sequential pages. Default value is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_stream_sessions(
                identifier,
                status=status,
                export_files_status=export_files_status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_stream_sessions_by_account(
        self,
        *,
        status: StatusActiveOrStr | None = None,
        export_files_status: ExportFilesStatusOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStreamSessionsByAccountOutput:
        """Retrieves a list of Amazon GameLift Streams stream sessions that this user account has access to. In the
        returned list of stream sessions, the ExportFilesMetadata property only shows the Status value. To get the
        OutpurUri and StatusReason values, use GetStreamSession. We don't recommend using this operation to regularly
        check stream session statuses because it's costly. Instead, to check status updates for a specific stream
        session, use GetStreamSession.

        Args:
            status: Filter by the stream session status. You can specify one status in each request to retrieve only
                sessions that are currently in that status.
            export_files_status: Filter by the exported files status. You can specify one status in each request to
                retrieve only sessions that currently have that exported files status.
            next_token: The token that marks the start of the next set of results. Use this token when you retrieve
                results as sequential pages. To get the first page of results, omit a token value. To get the remaining
                pages, provide the token returned with the previous result set.
            max_results: The number of results to return. Use this parameter with NextToken to return results in
                sequential pages. Default value is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_stream_sessions_by_account(
                status=status,
                export_files_status=export_files_status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def start_stream_session(
        self,
        identifier: str,
        *,
        body: StreamgroupsStreamsessionsRequest | StreamgroupsStreamsessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartStreamSessionOutput:
        """This action initiates a new stream session and outputs connection information that clients can use to access
        the stream. A stream session refers to an instance of a stream that Amazon GameLift Streams transmits from the
        server to the end-user. A stream session runs on a compute resource that a stream group has allocated. The start
        stream session process works as follows: Prerequisites: You must have a stream group in ACTIVE status You must
        have idle or on-demand capacity in a stream group in the location you want to stream from You must have at least
        one application associated to the stream group (use AssociateApplications if needed) Start stream request: Your
        backend server calls StartStreamSession to initiate connection Amazon GameLift Streams creates the stream
        session resource, assigns an Amazon Resource Name (ARN) value, and begins searching for available stream
        capacity to run the stream Session transitions to ACTIVATING status Placement completion: If Amazon GameLift
        Streams is successful in finding capacity for the stream, the stream session status changes to ACTIVE status and
        StartStreamSession returns stream connection information If Amazon GameLift Streams was not succes

        Args:
            identifier: The stream group to run this stream session with. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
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
            await self._with_raw_response.start_stream_session(identifier, body=body, request_options=request_options)
        )

    async def terminate_stream_session(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Permanently terminates an active stream session. When called, the stream session status changes to
        TERMINATING. You can terminate a stream session in any status except ACTIVATING. If the stream session is in
        ACTIVATING status, an exception is thrown.

        Args:
            identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                The stream group that runs this stream session.
            stream_session_identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.terminate_stream_session(
                identifier, stream_session_identifier, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStreamsessionsWithRawResponse:
        return self._with_raw_response


class StreamsessionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_stream_session(
        self, identifier: str, stream_session_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetStreamSessionOutput, GetStreamSessionErrorBody]:
        """Retrieves properties for a Amazon GameLift Streams stream session resource. Specify the Amazon Resource Name
        (ARN) of the stream session that you want to retrieve and its stream group ARN. If the operation is successful,
        it returns properties for the requested resource.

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
            http_method="GET",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}"),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamSessionIdentifier", stream_session_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStreamSessionOutput],
            error_mapper=get_stream_session_error_mapper,
            request_options=request_options,
        )

    def list_stream_sessions(
        self,
        identifier: str,
        *,
        status: StatusActiveOrStr | None = None,
        export_files_status: ExportFilesStatusOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamSessionsOutput, ListStreamSessionsErrorBody]:
        """Retrieves a list of Amazon GameLift Streams stream sessions that a stream group is hosting. To retrieve
        stream sessions, specify the stream group, and optionally filter by stream session status. You can paginate the
        results as needed. This operation returns the requested stream sessions in no particular order.

        Args:
            identifier: The unique identifier of a Amazon GameLift Streams stream group to retrieve the stream session
                for. You can use either the stream group ID or the Amazon Resource Name (ARN).
            status: Filter by the stream session status. You can specify one status in each request to retrieve only
                sessions that are currently in that status.
            export_files_status: Filter by the exported files status. You can specify one status in each request to
                retrieve only sessions that currently have that exported files status. Exported files can be in one of
                the following states: SUCCEEDED: The exported files are successfully stored in an S3 bucket. FAILED: The
                session ended but Amazon GameLift Streams couldn't collect and upload the files to S3. PENDING: Either
                the stream session is still in progress, or uploading the exported files to the S3 bucket is in
                progress.
            next_token: The token that marks the start of the next set of results. Use this token when you retrieve
                results as sequential pages. To get the first page of results, omit a token value. To get the remaining
                pages, provide the token returned with the previous result set.
            max_results: The number of results to return. Use this parameter with NextToken to return results in
                sequential pages. Default value is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamsessions"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[
                param[StatusActiveOrStr | None]("Status", status),
                param[ExportFilesStatusOrStr | None]("ExportFilesStatus", export_files_status),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStreamSessionsOutput],
            error_mapper=list_stream_sessions_error_mapper,
            request_options=request_options,
        )

    def list_stream_sessions_by_account(
        self,
        *,
        status: StatusActiveOrStr | None = None,
        export_files_status: ExportFilesStatusOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamSessionsByAccountOutput, ListStreamSessionsByAccountErrorBody]:
        """Retrieves a list of Amazon GameLift Streams stream sessions that this user account has access to. In the
        returned list of stream sessions, the ExportFilesMetadata property only shows the Status value. To get the
        OutpurUri and StatusReason values, use GetStreamSession. We don't recommend using this operation to regularly
        check stream session statuses because it's costly. Instead, to check status updates for a specific stream
        session, use GetStreamSession.

        Args:
            status: Filter by the stream session status. You can specify one status in each request to retrieve only
                sessions that are currently in that status.
            export_files_status: Filter by the exported files status. You can specify one status in each request to
                retrieve only sessions that currently have that exported files status.
            next_token: The token that marks the start of the next set of results. Use this token when you retrieve
                results as sequential pages. To get the first page of results, omit a token value. To get the remaining
                pages, provide the token returned with the previous result set.
            max_results: The number of results to return. Use this parameter with NextToken to return results in
                sequential pages. Default value is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/streamsessions"),
            query_params=[
                param[StatusActiveOrStr | None]("Status", status),
                param[ExportFilesStatusOrStr | None]("ExportFilesStatus", export_files_status),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStreamSessionsByAccountOutput],
            error_mapper=list_stream_sessions_by_account_error_mapper,
            request_options=request_options,
        )

    def start_stream_session(
        self,
        identifier: str,
        *,
        body: StreamgroupsStreamsessionsRequest | StreamgroupsStreamsessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartStreamSessionOutput, StartStreamSessionErrorBody]:
        """This action initiates a new stream session and outputs connection information that clients can use to access
        the stream. A stream session refers to an instance of a stream that Amazon GameLift Streams transmits from the
        server to the end-user. A stream session runs on a compute resource that a stream group has allocated. The start
        stream session process works as follows: Prerequisites: You must have a stream group in ACTIVE status You must
        have idle or on-demand capacity in a stream group in the location you want to stream from You must have at least
        one application associated to the stream group (use AssociateApplications if needed) Start stream request: Your
        backend server calls StartStreamSession to initiate connection Amazon GameLift Streams creates the stream
        session resource, assigns an Amazon Resource Name (ARN) value, and begins searching for available stream
        capacity to run the stream Session transitions to ACTIVATING status Placement completion: If Amazon GameLift
        Streams is successful in finding capacity for the stream, the stream session status changes to ACTIVE status and
        StartStreamSession returns stream connection information If Amazon GameLift Streams was not succes

        Args:
            identifier: The stream group to run this stream session with. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamsessions"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsStreamsessionsRequest | StreamgroupsStreamsessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartStreamSessionOutput],
            error_mapper=start_stream_session_error_mapper,
            request_options=request_options,
        )

    def terminate_stream_session(
        self, identifier: str, stream_session_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, TerminateStreamSessionErrorBody]:
        """Permanently terminates an active stream session. When called, the stream session status changes to
        TERMINATING. You can terminate a stream session in any status except ACTIVATING. If the stream session is in
        ACTIVATING status, an exception is thrown.

        Args:
            identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                The stream group that runs this stream session.
            stream_session_identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}"),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamSessionIdentifier", stream_session_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=terminate_stream_session_error_mapper,
            request_options=request_options,
        )


class AsyncStreamsessionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_stream_session(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStreamSessionOutput, GetStreamSessionErrorBody]:
        """Retrieves properties for a Amazon GameLift Streams stream session resource. Specify the Amazon Resource Name
        (ARN) of the stream session that you want to retrieve and its stream group ARN. If the operation is successful,
        it returns properties for the requested resource.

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
            http_method="GET",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}"),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamSessionIdentifier", stream_session_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStreamSessionOutput],
            error_mapper=get_stream_session_error_mapper,
            request_options=request_options,
        )

    async def list_stream_sessions(
        self,
        identifier: str,
        *,
        status: StatusActiveOrStr | None = None,
        export_files_status: ExportFilesStatusOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamSessionsOutput, ListStreamSessionsErrorBody]:
        """Retrieves a list of Amazon GameLift Streams stream sessions that a stream group is hosting. To retrieve
        stream sessions, specify the stream group, and optionally filter by stream session status. You can paginate the
        results as needed. This operation returns the requested stream sessions in no particular order.

        Args:
            identifier: The unique identifier of a Amazon GameLift Streams stream group to retrieve the stream session
                for. You can use either the stream group ID or the Amazon Resource Name (ARN).
            status: Filter by the stream session status. You can specify one status in each request to retrieve only
                sessions that are currently in that status.
            export_files_status: Filter by the exported files status. You can specify one status in each request to
                retrieve only sessions that currently have that exported files status. Exported files can be in one of
                the following states: SUCCEEDED: The exported files are successfully stored in an S3 bucket. FAILED: The
                session ended but Amazon GameLift Streams couldn't collect and upload the files to S3. PENDING: Either
                the stream session is still in progress, or uploading the exported files to the S3 bucket is in
                progress.
            next_token: The token that marks the start of the next set of results. Use this token when you retrieve
                results as sequential pages. To get the first page of results, omit a token value. To get the remaining
                pages, provide the token returned with the previous result set.
            max_results: The number of results to return. Use this parameter with NextToken to return results in
                sequential pages. Default value is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamsessions"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[
                param[StatusActiveOrStr | None]("Status", status),
                param[ExportFilesStatusOrStr | None]("ExportFilesStatus", export_files_status),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStreamSessionsOutput],
            error_mapper=list_stream_sessions_error_mapper,
            request_options=request_options,
        )

    async def list_stream_sessions_by_account(
        self,
        *,
        status: StatusActiveOrStr | None = None,
        export_files_status: ExportFilesStatusOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamSessionsByAccountOutput, ListStreamSessionsByAccountErrorBody]:
        """Retrieves a list of Amazon GameLift Streams stream sessions that this user account has access to. In the
        returned list of stream sessions, the ExportFilesMetadata property only shows the Status value. To get the
        OutpurUri and StatusReason values, use GetStreamSession. We don't recommend using this operation to regularly
        check stream session statuses because it's costly. Instead, to check status updates for a specific stream
        session, use GetStreamSession.

        Args:
            status: Filter by the stream session status. You can specify one status in each request to retrieve only
                sessions that are currently in that status.
            export_files_status: Filter by the exported files status. You can specify one status in each request to
                retrieve only sessions that currently have that exported files status.
            next_token: The token that marks the start of the next set of results. Use this token when you retrieve
                results as sequential pages. To get the first page of results, omit a token value. To get the remaining
                pages, provide the token returned with the previous result set.
            max_results: The number of results to return. Use this parameter with NextToken to return results in
                sequential pages. Default value is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/streamsessions"),
            query_params=[
                param[StatusActiveOrStr | None]("Status", status),
                param[ExportFilesStatusOrStr | None]("ExportFilesStatus", export_files_status),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStreamSessionsByAccountOutput],
            error_mapper=list_stream_sessions_by_account_error_mapper,
            request_options=request_options,
        )

    async def start_stream_session(
        self,
        identifier: str,
        *,
        body: StreamgroupsStreamsessionsRequest | StreamgroupsStreamsessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartStreamSessionOutput, StartStreamSessionErrorBody]:
        """This action initiates a new stream session and outputs connection information that clients can use to access
        the stream. A stream session refers to an instance of a stream that Amazon GameLift Streams transmits from the
        server to the end-user. A stream session runs on a compute resource that a stream group has allocated. The start
        stream session process works as follows: Prerequisites: You must have a stream group in ACTIVE status You must
        have idle or on-demand capacity in a stream group in the location you want to stream from You must have at least
        one application associated to the stream group (use AssociateApplications if needed) Start stream request: Your
        backend server calls StartStreamSession to initiate connection Amazon GameLift Streams creates the stream
        session resource, assigns an Amazon Resource Name (ARN) value, and begins searching for available stream
        capacity to run the stream Session transitions to ACTIVATING status Placement completion: If Amazon GameLift
        Streams is successful in finding capacity for the stream, the stream session status changes to ACTIVE status and
        StartStreamSession returns stream connection information If Amazon GameLift Streams was not succes

        Args:
            identifier: The stream group to run this stream session with. This value is an Amazon Resource Name (ARN) or
                ID that uniquely identifies the stream group resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamsessions"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsStreamsessionsRequest | StreamgroupsStreamsessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartStreamSessionOutput],
            error_mapper=start_stream_session_error_mapper,
            request_options=request_options,
        )

    async def terminate_stream_session(
        self,
        identifier: str,
        stream_session_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, TerminateStreamSessionErrorBody]:
        """Permanently terminates an active stream session. When called, the stream session status changes to
        TERMINATING. You can terminate a stream session in any status except ACTIVATING. If the stream session is in
        ACTIVATING status, an exception is thrown.

        Args:
            identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                The stream group that runs this stream session.
            stream_session_identifier: Amazon Resource Name (ARN) or ID that uniquely identifies the stream session
                resource. Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamsession/sg-1AB2C3De4/ABC123def4567. Example ID:
                ABC123def4567.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamsessions/{StreamSessionIdentifier}"),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamSessionIdentifier", stream_session_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=terminate_stream_session_error_mapper,
            request_options=request_options,
        )
