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
from ..errors.create_stream_url_error import CreateStreamUrlErrorBody, create_stream_url_error_mapper
from ..errors.get_stream_url_error import GetStreamUrlErrorBody, get_stream_url_error_mapper
from ..errors.list_stream_urls_error import ListStreamUrlsErrorBody, list_stream_urls_error_mapper
from ..models.create_stream_url_output import CreateStreamUrlOutput
from ..models.enums.status_list_stream_urls import StatusListStreamUrlsOrStr
from ..models.get_stream_url_output import GetStreamUrlOutput
from ..models.list_stream_urls_output import ListStreamUrlsOutput
from ..models.streamgroups_streamurls_request import StreamgroupsStreamurlsRequest, StreamgroupsStreamurlsRequestDict
from ..server.server import Server


class Streamurls:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StreamurlsWithRawResponse(client, server, auth)

    def create_stream_url(
        self,
        identifier: str,
        *,
        body: StreamgroupsStreamurlsRequest | StreamgroupsStreamurlsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateStreamUrlOutput:
        """Creates a stream URL that grants temporary access to a stream session in a web browser without requiring an
        Amazon Web Services account or client integration. You can use the stream URL to start a stream session up to
        the number of times set by UsageLimit, until it expires after UrlExpiresAfterMinutes. Each successful use starts
        a new stream session. To make the request idempotent, provide a ClientToken.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                The stream session runs in this stream group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                GameliftstreamsConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_stream_url(identifier, body=body, request_options=request_options))

    def get_stream_url(
        self, identifier: str, stream_url_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetStreamUrlOutput:
        """Retrieves properties for a stream URL, including its current status, usage, and the stream sessions started
        through it. If you delete the stream group or application that backs the stream URL, this operation updates the
        status of the stream URL to REVOKED.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                This is the stream group that owns the stream URL.
            stream_url_identifier: The unique identifier of the stream URL. Specify a stream URL ID or Amazon Resource
                Name (ARN). Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamurl/sg-1AB2C3De4/su-1AB2C3De4. Example ID:
                su-1AB2C3De4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_stream_url(identifier, stream_url_identifier, request_options=request_options)
        )

    def list_stream_urls(
        self,
        *,
        status: StatusListStreamUrlsOrStr | None = None,
        stream_group_identifier: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStreamUrlsOutput:
        """Retrieves a list of the stream URLs in the current Amazon Web Services Region for your Amazon Web Services
        account. You can filter the results by status or by stream group. Use the pagination parameters to retrieve
        results as a set of sequential pages. If you delete the stream group or application that backs a stream URL,
        this operation updates that stream URL's status to REVOKED.

        Args:
            status: Filters the list to stream URLs with the specified status. ACTIVE: The stream URL is valid and can
                start stream sessions. EXPIRED: The stream URL has passed its expiration time and can no longer start
                stream sessions. REVOKED: The stream URL was revoked and can no longer start stream sessions.
                LIMIT_REACHED: The stream URL has been used the maximum number of times and can no longer start stream
                sessions.
            stream_group_identifier: Filters the list to stream URLs that belong to the specified stream group. This
                value is an Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            next_token: The token that marks the start of the next set of results. Use this token when you retrieve
                results as sequential pages. To get the first page of results, omit a token value. To get the remaining
                pages, provide the token returned with the previous result set.
            max_results: The maximum number of results to return per page. Valid values are 1-100. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_stream_urls(
                status=status,
                stream_group_identifier=stream_group_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> StreamurlsWithRawResponse:
        return self._with_raw_response


class AsyncStreamurls:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStreamurlsWithRawResponse(client, server, auth)

    async def create_stream_url(
        self,
        identifier: str,
        *,
        body: StreamgroupsStreamurlsRequest | StreamgroupsStreamurlsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateStreamUrlOutput:
        """Creates a stream URL that grants temporary access to a stream session in a web browser without requiring an
        Amazon Web Services account or client integration. You can use the stream URL to start a stream session up to
        the number of times set by UsageLimit, until it expires after UrlExpiresAfterMinutes. Each successful use starts
        a new stream session. To make the request idempotent, provide a ClientToken.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                The stream session runs in this stream group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                GameliftstreamsConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_stream_url(identifier, body=body, request_options=request_options)
        )

    async def get_stream_url(
        self, identifier: str, stream_url_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetStreamUrlOutput:
        """Retrieves properties for a stream URL, including its current status, usage, and the stream sessions started
        through it. If you delete the stream group or application that backs the stream URL, this operation updates the
        status of the stream URL to REVOKED.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                This is the stream group that owns the stream URL.
            stream_url_identifier: The unique identifier of the stream URL. Specify a stream URL ID or Amazon Resource
                Name (ARN). Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamurl/sg-1AB2C3De4/su-1AB2C3De4. Example ID:
                su-1AB2C3De4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_stream_url(
                identifier, stream_url_identifier, request_options=request_options
            ),
        )

    async def list_stream_urls(
        self,
        *,
        status: StatusListStreamUrlsOrStr | None = None,
        stream_group_identifier: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStreamUrlsOutput:
        """Retrieves a list of the stream URLs in the current Amazon Web Services Region for your Amazon Web Services
        account. You can filter the results by status or by stream group. Use the pagination parameters to retrieve
        results as a set of sequential pages. If you delete the stream group or application that backs a stream URL,
        this operation updates that stream URL's status to REVOKED.

        Args:
            status: Filters the list to stream URLs with the specified status. ACTIVE: The stream URL is valid and can
                start stream sessions. EXPIRED: The stream URL has passed its expiration time and can no longer start
                stream sessions. REVOKED: The stream URL was revoked and can no longer start stream sessions.
                LIMIT_REACHED: The stream URL has been used the maximum number of times and can no longer start stream
                sessions.
            stream_group_identifier: Filters the list to stream URLs that belong to the specified stream group. This
                value is an Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            next_token: The token that marks the start of the next set of results. Use this token when you retrieve
                results as sequential pages. To get the first page of results, omit a token value. To get the remaining
                pages, provide the token returned with the previous result set.
            max_results: The maximum number of results to return per page. Valid values are 1-100. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_stream_urls(
                status=status,
                stream_group_identifier=stream_group_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStreamurlsWithRawResponse:
        return self._with_raw_response


class StreamurlsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_stream_url(
        self,
        identifier: str,
        *,
        body: StreamgroupsStreamurlsRequest | StreamgroupsStreamurlsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamUrlOutput, CreateStreamUrlErrorBody]:
        """Creates a stream URL that grants temporary access to a stream session in a web browser without requiring an
        Amazon Web Services account or client integration. You can use the stream URL to start a stream session up to
        the number of times set by UsageLimit, until it expires after UrlExpiresAfterMinutes. Each successful use starts
        a new stream session. To make the request idempotent, provide a ClientToken.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                The stream session runs in this stream group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamurls"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsStreamurlsRequest | StreamgroupsStreamurlsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateStreamUrlOutput],
            error_mapper=create_stream_url_error_mapper,
            request_options=request_options,
        )

    def get_stream_url(
        self, identifier: str, stream_url_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetStreamUrlOutput, GetStreamUrlErrorBody]:
        """Retrieves properties for a stream URL, including its current status, usage, and the stream sessions started
        through it. If you delete the stream group or application that backs the stream URL, this operation updates the
        status of the stream URL to REVOKED.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                This is the stream group that owns the stream URL.
            stream_url_identifier: The unique identifier of the stream URL. Specify a stream URL ID or Amazon Resource
                Name (ARN). Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamurl/sg-1AB2C3De4/su-1AB2C3De4. Example ID:
                su-1AB2C3De4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamurls/{StreamUrlIdentifier}"),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamUrlIdentifier", stream_url_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStreamUrlOutput],
            error_mapper=get_stream_url_error_mapper,
            request_options=request_options,
        )

    def list_stream_urls(
        self,
        *,
        status: StatusListStreamUrlsOrStr | None = None,
        stream_group_identifier: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamUrlsOutput, ListStreamUrlsErrorBody]:
        """Retrieves a list of the stream URLs in the current Amazon Web Services Region for your Amazon Web Services
        account. You can filter the results by status or by stream group. Use the pagination parameters to retrieve
        results as a set of sequential pages. If you delete the stream group or application that backs a stream URL,
        this operation updates that stream URL's status to REVOKED.

        Args:
            status: Filters the list to stream URLs with the specified status. ACTIVE: The stream URL is valid and can
                start stream sessions. EXPIRED: The stream URL has passed its expiration time and can no longer start
                stream sessions. REVOKED: The stream URL was revoked and can no longer start stream sessions.
                LIMIT_REACHED: The stream URL has been used the maximum number of times and can no longer start stream
                sessions.
            stream_group_identifier: Filters the list to stream URLs that belong to the specified stream group. This
                value is an Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            next_token: The token that marks the start of the next set of results. Use this token when you retrieve
                results as sequential pages. To get the first page of results, omit a token value. To get the remaining
                pages, provide the token returned with the previous result set.
            max_results: The maximum number of results to return per page. Valid values are 1-100. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/streamurls"),
            query_params=[
                param[StatusListStreamUrlsOrStr | None]("Status", status),
                param[str | None]("StreamGroupIdentifier", stream_group_identifier),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStreamUrlsOutput],
            error_mapper=list_stream_urls_error_mapper,
            request_options=request_options,
        )


class AsyncStreamurlsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_stream_url(
        self,
        identifier: str,
        *,
        body: StreamgroupsStreamurlsRequest | StreamgroupsStreamurlsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamUrlOutput, CreateStreamUrlErrorBody]:
        """Creates a stream URL that grants temporary access to a stream session in a web browser without requiring an
        Amazon Web Services account or client integration. You can use the stream URL to start a stream session up to
        the number of times set by UsageLimit, until it expires after UrlExpiresAfterMinutes. Each successful use starts
        a new stream session. To make the request idempotent, provide a ClientToken.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                The stream session runs in this stream group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamurls"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsStreamurlsRequest | StreamgroupsStreamurlsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateStreamUrlOutput],
            error_mapper=create_stream_url_error_mapper,
            request_options=request_options,
        )

    async def get_stream_url(
        self, identifier: str, stream_url_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetStreamUrlOutput, GetStreamUrlErrorBody]:
        """Retrieves properties for a stream URL, including its current status, usage, and the stream sessions started
        through it. If you delete the stream group or application that backs the stream URL, this operation updates the
        status of the stream URL to REVOKED.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
                This is the stream group that owns the stream URL.
            stream_url_identifier: The unique identifier of the stream URL. Specify a stream URL ID or Amazon Resource
                Name (ARN). Example ARN:
                arn:aws:gameliftstreams:us-west-2:111122223333:streamurl/sg-1AB2C3De4/su-1AB2C3De4. Example ID:
                su-1AB2C3De4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/streamgroups/{Identifier}/streamurls/{StreamUrlIdentifier}"),
            path_params=[
                param[str]("Identifier", identifier),
                param[str]("StreamUrlIdentifier", stream_url_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStreamUrlOutput],
            error_mapper=get_stream_url_error_mapper,
            request_options=request_options,
        )

    async def list_stream_urls(
        self,
        *,
        status: StatusListStreamUrlsOrStr | None = None,
        stream_group_identifier: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamUrlsOutput, ListStreamUrlsErrorBody]:
        """Retrieves a list of the stream URLs in the current Amazon Web Services Region for your Amazon Web Services
        account. You can filter the results by status or by stream group. Use the pagination parameters to retrieve
        results as a set of sequential pages. If you delete the stream group or application that backs a stream URL,
        this operation updates that stream URL's status to REVOKED.

        Args:
            status: Filters the list to stream URLs with the specified status. ACTIVE: The stream URL is valid and can
                start stream sessions. EXPIRED: The stream URL has passed its expiration time and can no longer start
                stream sessions. REVOKED: The stream URL was revoked and can no longer start stream sessions.
                LIMIT_REACHED: The stream URL has been used the maximum number of times and can no longer start stream
                sessions.
            stream_group_identifier: Filters the list to stream URLs that belong to the specified stream group. This
                value is an Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            next_token: The token that marks the start of the next set of results. Use this token when you retrieve
                results as sequential pages. To get the first page of results, omit a token value. To get the remaining
                pages, provide the token returned with the previous result set.
            max_results: The maximum number of results to return per page. Valid values are 1-100. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/streamurls"),
            query_params=[
                param[StatusListStreamUrlsOrStr | None]("Status", status),
                param[str | None]("StreamGroupIdentifier", stream_group_identifier),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStreamUrlsOutput],
            error_mapper=list_stream_urls_error_mapper,
            request_options=request_options,
        )
