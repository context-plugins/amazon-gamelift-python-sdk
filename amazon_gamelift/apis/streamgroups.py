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
from ..errors.create_stream_group_error import CreateStreamGroupErrorBody, create_stream_group_error_mapper
from ..errors.delete_stream_group_error import DeleteStreamGroupErrorBody, delete_stream_group_error_mapper
from ..errors.get_stream_group_error import GetStreamGroupErrorBody, get_stream_group_error_mapper
from ..errors.list_stream_groups_error import ListStreamGroupsErrorBody, list_stream_groups_error_mapper
from ..errors.update_stream_group_error import UpdateStreamGroupErrorBody, update_stream_group_error_mapper
from ..models.create_stream_group_output import CreateStreamGroupOutput
from ..models.get_stream_group_output import GetStreamGroupOutput
from ..models.list_stream_groups_output import ListStreamGroupsOutput
from ..models.streamgroups_request import StreamgroupsRequest, StreamgroupsRequestDict
from ..models.streamgroups_request_update_stream_group import (
    StreamgroupsRequestUpdateStreamGroup,
    StreamgroupsRequestUpdateStreamGroupDict,
)
from ..models.update_stream_group_output import UpdateStreamGroupOutput
from ..server.server import Server


class Streamgroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StreamgroupsWithRawResponse(client, server, auth)

    def create_stream_group(
        self,
        *,
        body: StreamgroupsRequest | StreamgroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateStreamGroupOutput:
        """Stream groups manage how Amazon GameLift Streams allocates resources and handles concurrent streams, allowing
        you to effectively manage capacity and costs. Within a stream group, you specify an application to stream,
        streaming locations and their capacity, and the stream class you want to use when streaming applications to your
        end-users. A stream class defines the hardware configuration of the compute resources that Amazon GameLift
        Streams will use when streaming, such as the CPU, GPU, and memory. Stream capacity represents the number of
        concurrent streams that can be active at a time. You set stream capacity per location, per stream group. The
        following capacity settings are available: Always-on capacity: This setting, if non-zero, indicates minimum
        streaming capacity which is allocated to you and is never released back to the service. You pay for this base
        level of capacity at all times, whether used or idle. Maximum capacity: This indicates the maximum capacity that
        the service can allocate for you. Newly created streams may take a few minutes to start. Capacity is released
        back to the service when idle. You pay for capacity that is allocated to you until it is released. Target

        Args:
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
        return unwrap(self._with_raw_response.create_stream_group(body=body, request_options=request_options))

    def delete_stream_group(self, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Permanently deletes all compute resources and information related to a stream group. To delete a stream
        group, specify the unique stream group identifier. During the deletion process, the stream group's status is
        DELETING. This operation stops streams in progress and prevents new streams from starting. As a best practice,
        before deleting the stream group, call ListStreamSessions to check for streams in progress and take action to
        stop them. When you delete a stream group, any application associations referring to that stream group are
        automatically removed.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | GameliftstreamsConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_stream_group(identifier, request_options=request_options))

    def get_stream_group(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetStreamGroupOutput:
        """Retrieves properties for a Amazon GameLift Streams stream group resource. Specify the ID of the stream group
        that you want to retrieve. If the operation is successful, it returns properties for the requested stream group.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_stream_group(identifier, request_options=request_options))

    def list_stream_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStreamGroupsOutput:
        """Retrieves a list of all Amazon GameLift Streams stream groups that are associated with the Amazon Web
        Services account in use. This operation returns stream groups in all statuses, in no particular order. You can
        paginate the results as needed.

        Args:
            next_token: A token that marks the start of the next set of results. Use this token when you retrieve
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
            self._with_raw_response.list_stream_groups(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_stream_group(
        self,
        identifier: str,
        *,
        body: StreamgroupsRequestUpdateStreamGroup | StreamgroupsRequestUpdateStreamGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateStreamGroupOutput:
        """Updates the configuration settings for an Amazon GameLift Streams stream group resource. To update a stream
        group, it must be in ACTIVE status. You can change the description, the set of locations, and the requested
        capacity of a stream group per location. If you want to change the stream class, create a new stream group.
        Stream capacity represents the number of concurrent streams that can be active at a time. You set stream
        capacity per location, per stream group. The following capacity settings are available: Always-on capacity: This
        setting, if non-zero, indicates minimum streaming capacity which is allocated to you and is never released back
        to the service. You pay for this base level of capacity at all times, whether used or idle. Maximum capacity:
        This indicates the maximum capacity that the service can allocate for you. Newly created streams may take a few
        minutes to start. Capacity is released back to the service when idle. You pay for capacity that is allocated to
        you until it is released. Target-idle capacity: This indicates idle capacity which the service pre-allocates and
        holds for you in anticipation of future activity. This helps to insulate your users from capacity-a

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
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
            self._with_raw_response.update_stream_group(identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> StreamgroupsWithRawResponse:
        return self._with_raw_response


class AsyncStreamgroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStreamgroupsWithRawResponse(client, server, auth)

    async def create_stream_group(
        self,
        *,
        body: StreamgroupsRequest | StreamgroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateStreamGroupOutput:
        """Stream groups manage how Amazon GameLift Streams allocates resources and handles concurrent streams, allowing
        you to effectively manage capacity and costs. Within a stream group, you specify an application to stream,
        streaming locations and their capacity, and the stream class you want to use when streaming applications to your
        end-users. A stream class defines the hardware configuration of the compute resources that Amazon GameLift
        Streams will use when streaming, such as the CPU, GPU, and memory. Stream capacity represents the number of
        concurrent streams that can be active at a time. You set stream capacity per location, per stream group. The
        following capacity settings are available: Always-on capacity: This setting, if non-zero, indicates minimum
        streaming capacity which is allocated to you and is never released back to the service. You pay for this base
        level of capacity at all times, whether used or idle. Maximum capacity: This indicates the maximum capacity that
        the service can allocate for you. Newly created streams may take a few minutes to start. Capacity is released
        back to the service when idle. You pay for capacity that is allocated to you until it is released. Target

        Args:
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
        return unwrap(await self._with_raw_response.create_stream_group(body=body, request_options=request_options))

    async def delete_stream_group(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Permanently deletes all compute resources and information related to a stream group. To delete a stream
        group, specify the unique stream group identifier. During the deletion process, the stream group's status is
        DELETING. This operation stops streams in progress and prevents new streams from starting. As a best practice,
        before deleting the stream group, call ListStreamSessions to check for streams in progress and take action to
        stop them. When you delete a stream group, any application associations referring to that stream group are
        automatically removed.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | GameliftstreamsConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_stream_group(identifier, request_options=request_options))

    async def get_stream_group(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetStreamGroupOutput:
        """Retrieves properties for a Amazon GameLift Streams stream group resource. Specify the ID of the stream group
        that you want to retrieve. If the operation is successful, it returns properties for the requested stream group.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_stream_group(identifier, request_options=request_options))

    async def list_stream_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStreamGroupsOutput:
        """Retrieves a list of all Amazon GameLift Streams stream groups that are associated with the Amazon Web
        Services account in use. This operation returns stream groups in all statuses, in no particular order. You can
        paginate the results as needed.

        Args:
            next_token: A token that marks the start of the next set of results. Use this token when you retrieve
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
            await self._with_raw_response.list_stream_groups(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_stream_group(
        self,
        identifier: str,
        *,
        body: StreamgroupsRequestUpdateStreamGroup | StreamgroupsRequestUpdateStreamGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateStreamGroupOutput:
        """Updates the configuration settings for an Amazon GameLift Streams stream group resource. To update a stream
        group, it must be in ACTIVE status. You can change the description, the set of locations, and the requested
        capacity of a stream group per location. If you want to change the stream class, create a new stream group.
        Stream capacity represents the number of concurrent streams that can be active at a time. You set stream
        capacity per location, per stream group. The following capacity settings are available: Always-on capacity: This
        setting, if non-zero, indicates minimum streaming capacity which is allocated to you and is never released back
        to the service. You pay for this base level of capacity at all times, whether used or idle. Maximum capacity:
        This indicates the maximum capacity that the service can allocate for you. Newly created streams may take a few
        minutes to start. Capacity is released back to the service when idle. You pay for capacity that is allocated to
        you until it is released. Target-idle capacity: This indicates idle capacity which the service pre-allocates and
        holds for you in anticipation of future activity. This helps to insulate your users from capacity-a

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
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
            await self._with_raw_response.update_stream_group(identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncStreamgroupsWithRawResponse:
        return self._with_raw_response


class StreamgroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_stream_group(
        self,
        *,
        body: StreamgroupsRequest | StreamgroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamGroupOutput, CreateStreamGroupErrorBody]:
        """Stream groups manage how Amazon GameLift Streams allocates resources and handles concurrent streams, allowing
        you to effectively manage capacity and costs. Within a stream group, you specify an application to stream,
        streaming locations and their capacity, and the stream class you want to use when streaming applications to your
        end-users. A stream class defines the hardware configuration of the compute resources that Amazon GameLift
        Streams will use when streaming, such as the CPU, GPU, and memory. Stream capacity represents the number of
        concurrent streams that can be active at a time. You set stream capacity per location, per stream group. The
        following capacity settings are available: Always-on capacity: This setting, if non-zero, indicates minimum
        streaming capacity which is allocated to you and is never released back to the service. You pay for this base
        level of capacity at all times, whether used or idle. Maximum capacity: This indicates the maximum capacity that
        the service can allocate for you. Newly created streams may take a few minutes to start. Capacity is released
        back to the service when idle. You pay for capacity that is allocated to you until it is released. Target

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsRequest | StreamgroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateStreamGroupOutput],
            error_mapper=create_stream_group_error_mapper,
            request_options=request_options,
        )

    def delete_stream_group(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteStreamGroupErrorBody]:
        """Permanently deletes all compute resources and information related to a stream group. To delete a stream
        group, specify the unique stream group identifier. During the deletion process, the stream group's status is
        DELETING. This operation stops streams in progress and prevents new streams from starting. As a best practice,
        before deleting the stream group, call ListStreamSessions to check for streams in progress and take action to
        stop them. When you delete a stream group, any application associations referring to that stream group are
        automatically removed.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/streamgroups/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_stream_group_error_mapper,
            request_options=request_options,
        )

    def get_stream_group(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetStreamGroupOutput, GetStreamGroupErrorBody]:
        """Retrieves properties for a Amazon GameLift Streams stream group resource. Specify the ID of the stream group
        that you want to retrieve. If the operation is successful, it returns properties for the requested stream group.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/streamgroups/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStreamGroupOutput],
            error_mapper=get_stream_group_error_mapper,
            request_options=request_options,
        )

    def list_stream_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamGroupsOutput, ListStreamGroupsErrorBody]:
        """Retrieves a list of all Amazon GameLift Streams stream groups that are associated with the Amazon Web
        Services account in use. This operation returns stream groups in all statuses, in no particular order. You can
        paginate the results as needed.

        Args:
            next_token: A token that marks the start of the next set of results. Use this token when you retrieve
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
            url_template=self._server.secondary("/streamgroups"),
            query_params=[param[str | None]("NextToken", next_token), param[int | None]("MaxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStreamGroupsOutput],
            error_mapper=list_stream_groups_error_mapper,
            request_options=request_options,
        )

    def update_stream_group(
        self,
        identifier: str,
        *,
        body: StreamgroupsRequestUpdateStreamGroup | StreamgroupsRequestUpdateStreamGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateStreamGroupOutput, UpdateStreamGroupErrorBody]:
        """Updates the configuration settings for an Amazon GameLift Streams stream group resource. To update a stream
        group, it must be in ACTIVE status. You can change the description, the set of locations, and the requested
        capacity of a stream group per location. If you want to change the stream class, create a new stream group.
        Stream capacity represents the number of concurrent streams that can be active at a time. You set stream
        capacity per location, per stream group. The following capacity settings are available: Always-on capacity: This
        setting, if non-zero, indicates minimum streaming capacity which is allocated to you and is never released back
        to the service. You pay for this base level of capacity at all times, whether used or idle. Maximum capacity:
        This indicates the maximum capacity that the service can allocate for you. Newly created streams may take a few
        minutes to start. Capacity is released back to the service when idle. You pay for capacity that is allocated to
        you until it is released. Target-idle capacity: This indicates idle capacity which the service pre-allocates and
        holds for you in anticipation of future activity. This helps to insulate your users from capacity-a

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/streamgroups/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsRequestUpdateStreamGroup | StreamgroupsRequestUpdateStreamGroupDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateStreamGroupOutput],
            error_mapper=update_stream_group_error_mapper,
            request_options=request_options,
        )


class AsyncStreamgroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_stream_group(
        self,
        *,
        body: StreamgroupsRequest | StreamgroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamGroupOutput, CreateStreamGroupErrorBody]:
        """Stream groups manage how Amazon GameLift Streams allocates resources and handles concurrent streams, allowing
        you to effectively manage capacity and costs. Within a stream group, you specify an application to stream,
        streaming locations and their capacity, and the stream class you want to use when streaming applications to your
        end-users. A stream class defines the hardware configuration of the compute resources that Amazon GameLift
        Streams will use when streaming, such as the CPU, GPU, and memory. Stream capacity represents the number of
        concurrent streams that can be active at a time. You set stream capacity per location, per stream group. The
        following capacity settings are available: Always-on capacity: This setting, if non-zero, indicates minimum
        streaming capacity which is allocated to you and is never released back to the service. You pay for this base
        level of capacity at all times, whether used or idle. Maximum capacity: This indicates the maximum capacity that
        the service can allocate for you. Newly created streams may take a few minutes to start. Capacity is released
        back to the service when idle. You pay for capacity that is allocated to you until it is released. Target

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/streamgroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsRequest | StreamgroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateStreamGroupOutput],
            error_mapper=create_stream_group_error_mapper,
            request_options=request_options,
        )

    async def delete_stream_group(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteStreamGroupErrorBody]:
        """Permanently deletes all compute resources and information related to a stream group. To delete a stream
        group, specify the unique stream group identifier. During the deletion process, the stream group's status is
        DELETING. This operation stops streams in progress and prevents new streams from starting. As a best practice,
        before deleting the stream group, call ListStreamSessions to check for streams in progress and take action to
        stop them. When you delete a stream group, any application associations referring to that stream group are
        automatically removed.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/streamgroups/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_stream_group_error_mapper,
            request_options=request_options,
        )

    async def get_stream_group(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetStreamGroupOutput, GetStreamGroupErrorBody]:
        """Retrieves properties for a Amazon GameLift Streams stream group resource. Specify the ID of the stream group
        that you want to retrieve. If the operation is successful, it returns properties for the requested stream group.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/streamgroups/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStreamGroupOutput],
            error_mapper=get_stream_group_error_mapper,
            request_options=request_options,
        )

    async def list_stream_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamGroupsOutput, ListStreamGroupsErrorBody]:
        """Retrieves a list of all Amazon GameLift Streams stream groups that are associated with the Amazon Web
        Services account in use. This operation returns stream groups in all statuses, in no particular order. You can
        paginate the results as needed.

        Args:
            next_token: A token that marks the start of the next set of results. Use this token when you retrieve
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
            url_template=self._server.secondary("/streamgroups"),
            query_params=[param[str | None]("NextToken", next_token), param[int | None]("MaxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStreamGroupsOutput],
            error_mapper=list_stream_groups_error_mapper,
            request_options=request_options,
        )

    async def update_stream_group(
        self,
        identifier: str,
        *,
        body: StreamgroupsRequestUpdateStreamGroup | StreamgroupsRequestUpdateStreamGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateStreamGroupOutput, UpdateStreamGroupErrorBody]:
        """Updates the configuration settings for an Amazon GameLift Streams stream group resource. To update a stream
        group, it must be in ACTIVE status. You can change the description, the set of locations, and the requested
        capacity of a stream group per location. If you want to change the stream class, create a new stream group.
        Stream capacity represents the number of concurrent streams that can be active at a time. You set stream
        capacity per location, per stream group. The following capacity settings are available: Always-on capacity: This
        setting, if non-zero, indicates minimum streaming capacity which is allocated to you and is never released back
        to the service. You pay for this base level of capacity at all times, whether used or idle. Maximum capacity:
        This indicates the maximum capacity that the service can allocate for you. Newly created streams may take a few
        minutes to start. Capacity is released back to the service when idle. You pay for capacity that is allocated to
        you until it is released. Target-idle capacity: This indicates idle capacity which the service pre-allocates and
        holds for you in anticipation of future activity. This helps to insulate your users from capacity-a

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the stream group resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:streamgroup/sg-1AB2C3De4. Example ID: sg-1AB2C3De4.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/streamgroups/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamgroupsRequestUpdateStreamGroup | StreamgroupsRequestUpdateStreamGroupDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateStreamGroupOutput],
            error_mapper=update_stream_group_error_mapper,
            request_options=request_options,
        )
