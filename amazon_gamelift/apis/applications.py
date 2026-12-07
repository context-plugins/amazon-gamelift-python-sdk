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
from ..errors.create_application_error import CreateApplicationErrorBody, create_application_error_mapper
from ..errors.delete_application_error import DeleteApplicationErrorBody, delete_application_error_mapper
from ..errors.get_application_error import GetApplicationErrorBody, get_application_error_mapper
from ..errors.list_applications_error import ListApplicationsErrorBody, list_applications_error_mapper
from ..errors.update_application_error import UpdateApplicationErrorBody, update_application_error_mapper
from ..models.applications_request import ApplicationsRequest, ApplicationsRequestDict
from ..models.applications_request_update_application import (
    ApplicationsRequestUpdateApplication,
    ApplicationsRequestUpdateApplicationDict,
)
from ..models.create_application_output import CreateApplicationOutput
from ..models.get_application_output import GetApplicationOutput
from ..models.list_applications_output import ListApplicationsOutput
from ..models.update_application_output import UpdateApplicationOutput
from ..server.server import Server


class Applications:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationsWithRawResponse(client, server, auth)

    def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateApplicationOutput:
        """Creates an application resource in Amazon GameLift Streams, which specifies the application content you want
        to stream, such as a game build or other software, and configures the settings to run it. Before you create an
        application, upload your application content files to an Amazon Simple Storage Service (Amazon S3) bucket. For
        more information, see Getting Started in the Amazon GameLift Streams Developer Guide. Make sure that your files
        in the Amazon S3 bucket are the correct version you want to use. If you change the files at a later time, you
        will need to create a new Amazon GameLift Streams application. Creating an application is the only time Amazon
        GameLift Streams accesses your Amazon S3 bucket. After the application reaches READY status, you can delete the
        original files from your Amazon S3 bucket without affecting the application. If the request is successful,
        Amazon GameLift Streams begins to create an application and sets the status to INITIALIZED. When an application
        reaches READY status, you can use the application to set up stream groups and start streams. To track
        application status, call GetApplication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | GameliftstreamsConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_application(body=body, request_options=request_options))

    def delete_application(self, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Permanently deletes an Amazon GameLift Streams application resource. This also deletes the application
        content files stored with Amazon GameLift Streams. However, this does not delete the original files that you
        uploaded to your Amazon S3 bucket; you can delete these any time after Amazon GameLift Streams creates an
        application, which is the only time Amazon GameLift Streams accesses your Amazon S3 bucket. You can only delete
        an application that meets the following conditions: The application is in READY or ERROR status. You cannot
        delete an application that's in PROCESSING or INITIALIZED status. The application is not the default application
        of any stream groups. You must first delete the stream group by using DeleteStreamGroup. The application is not
        linked to any stream groups. You must first unlink the stream group by using DisassociateApplications. An
        application is not streaming in any ongoing stream session. You must wait until the client ends the stream
        session or call TerminateStreamSession to end the stream. If any active stream groups exist for this
        application, this request returns a ValidationException.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | GameliftstreamsConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_application(identifier, request_options=request_options))

    def get_application(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetApplicationOutput:
        """Retrieves properties for an Amazon GameLift Streams application resource. Specify the ID of the application
        that you want to retrieve. If the operation is successful, it returns properties for the requested application.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_application(identifier, request_options=request_options))

    def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListApplicationsOutput:
        """Retrieves a list of all Amazon GameLift Streams applications that are associated with the Amazon Web Services
        account in use. This operation returns applications in all statuses, in no particular order. You can paginate
        the results as needed.

        Args:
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
            self._with_raw_response.list_applications(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_application(
        self,
        identifier: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateApplicationOutput:
        """Updates the mutable configuration settings for a Amazon GameLift Streams application resource. You can change
        the Description, ApplicationLogOutputUri, and ApplicationLogPaths. To update application settings, specify the
        application ID and provide the new values. If the operation is successful, it returns the complete updated set
        of settings for the application.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_application(identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ApplicationsWithRawResponse:
        return self._with_raw_response


class AsyncApplications:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationsWithRawResponse(client, server, auth)

    async def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateApplicationOutput:
        """Creates an application resource in Amazon GameLift Streams, which specifies the application content you want
        to stream, such as a game build or other software, and configures the settings to run it. Before you create an
        application, upload your application content files to an Amazon Simple Storage Service (Amazon S3) bucket. For
        more information, see Getting Started in the Amazon GameLift Streams Developer Guide. Make sure that your files
        in the Amazon S3 bucket are the correct version you want to use. If you change the files at a later time, you
        will need to create a new Amazon GameLift Streams application. Creating an application is the only time Amazon
        GameLift Streams accesses your Amazon S3 bucket. After the application reaches READY status, you can delete the
        original files from your Amazon S3 bucket without affecting the application. If the request is successful,
        Amazon GameLift Streams begins to create an application and sets the status to INITIALIZED. When an application
        reaches READY status, you can use the application to set up stream groups and start streams. To track
        application status, call GetApplication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | GameliftstreamsConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_application(body=body, request_options=request_options))

    async def delete_application(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Permanently deletes an Amazon GameLift Streams application resource. This also deletes the application
        content files stored with Amazon GameLift Streams. However, this does not delete the original files that you
        uploaded to your Amazon S3 bucket; you can delete these any time after Amazon GameLift Streams creates an
        application, which is the only time Amazon GameLift Streams accesses your Amazon S3 bucket. You can only delete
        an application that meets the following conditions: The application is in READY or ERROR status. You cannot
        delete an application that's in PROCESSING or INITIALIZED status. The application is not the default application
        of any stream groups. You must first delete the stream group by using DeleteStreamGroup. The application is not
        linked to any stream groups. You must first unlink the stream group by using DisassociateApplications. An
        application is not streaming in any ongoing stream session. You must wait until the client ends the stream
        session or call TerminateStreamSession to end the stream. If any active stream groups exist for this
        application, this request returns a ValidationException.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | GameliftstreamsConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_application(identifier, request_options=request_options))

    async def get_application(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetApplicationOutput:
        """Retrieves properties for an Amazon GameLift Streams application resource. Specify the ID of the application
        that you want to retrieve. If the operation is successful, it returns properties for the requested application.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_application(identifier, request_options=request_options))

    async def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListApplicationsOutput:
        """Retrieves a list of all Amazon GameLift Streams applications that are associated with the Amazon Web Services
        account in use. This operation returns applications in all statuses, in no particular order. You can paginate
        the results as needed.

        Args:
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
            await self._with_raw_response.list_applications(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_application(
        self,
        identifier: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateApplicationOutput:
        """Updates the mutable configuration settings for a Amazon GameLift Streams application resource. You can change
        the Description, ApplicationLogOutputUri, and ApplicationLogPaths. To update application settings, specify the
        application ID and provide the new values. If the operation is successful, it returns the complete updated set
        of settings for the application.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_application(identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncApplicationsWithRawResponse:
        return self._with_raw_response


class ApplicationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApplicationOutput, CreateApplicationErrorBody]:
        """Creates an application resource in Amazon GameLift Streams, which specifies the application content you want
        to stream, such as a game build or other software, and configures the settings to run it. Before you create an
        application, upload your application content files to an Amazon Simple Storage Service (Amazon S3) bucket. For
        more information, see Getting Started in the Amazon GameLift Streams Developer Guide. Make sure that your files
        in the Amazon S3 bucket are the correct version you want to use. If you change the files at a later time, you
        will need to create a new Amazon GameLift Streams application. Creating an application is the only time Amazon
        GameLift Streams accesses your Amazon S3 bucket. After the application reaches READY status, you can delete the
        original files from your Amazon S3 bucket without affecting the application. If the request is successful,
        Amazon GameLift Streams begins to create an application and sets the status to INITIALIZED. When an application
        reaches READY status, you can use the application to set up stream groups and start streams. To track
        application status, call GetApplication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/applications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequest | ApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateApplicationOutput],
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    def delete_application(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteApplicationErrorBody]:
        """Permanently deletes an Amazon GameLift Streams application resource. This also deletes the application
        content files stored with Amazon GameLift Streams. However, this does not delete the original files that you
        uploaded to your Amazon S3 bucket; you can delete these any time after Amazon GameLift Streams creates an
        application, which is the only time Amazon GameLift Streams accesses your Amazon S3 bucket. You can only delete
        an application that meets the following conditions: The application is in READY or ERROR status. You cannot
        delete an application that's in PROCESSING or INITIALIZED status. The application is not the default application
        of any stream groups. You must first delete the stream group by using DeleteStreamGroup. The application is not
        linked to any stream groups. You must first unlink the stream group by using DisassociateApplications. An
        application is not streaming in any ongoing stream session. You must wait until the client ends the stream
        session or call TerminateStreamSession to end the stream. If any active stream groups exist for this
        application, this request returns a ValidationException.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/applications/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    def get_application(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetApplicationOutput, GetApplicationErrorBody]:
        """Retrieves properties for an Amazon GameLift Streams application resource. Specify the ID of the application
        that you want to retrieve. If the operation is successful, it returns properties for the requested application.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/applications/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetApplicationOutput],
            error_mapper=get_application_error_mapper,
            request_options=request_options,
        )

    def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationsOutput, ListApplicationsErrorBody]:
        """Retrieves a list of all Amazon GameLift Streams applications that are associated with the Amazon Web Services
        account in use. This operation returns applications in all statuses, in no particular order. You can paginate
        the results as needed.

        Args:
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
            url_template=self._server.secondary("/applications"),
            query_params=[param[str | None]("NextToken", next_token), param[int | None]("MaxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListApplicationsOutput],
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    def update_application(
        self,
        identifier: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApplicationOutput, UpdateApplicationErrorBody]:
        """Updates the mutable configuration settings for a Amazon GameLift Streams application resource. You can change
        the Description, ApplicationLogOutputUri, and ApplicationLogPaths. To update application settings, specify the
        application ID and provide the new values. If the operation is successful, it returns the complete updated set
        of settings for the application.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/applications/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateApplicationOutput],
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApplicationOutput, CreateApplicationErrorBody]:
        """Creates an application resource in Amazon GameLift Streams, which specifies the application content you want
        to stream, such as a game build or other software, and configures the settings to run it. Before you create an
        application, upload your application content files to an Amazon Simple Storage Service (Amazon S3) bucket. For
        more information, see Getting Started in the Amazon GameLift Streams Developer Guide. Make sure that your files
        in the Amazon S3 bucket are the correct version you want to use. If you change the files at a later time, you
        will need to create a new Amazon GameLift Streams application. Creating an application is the only time Amazon
        GameLift Streams accesses your Amazon S3 bucket. After the application reaches READY status, you can delete the
        original files from your Amazon S3 bucket without affecting the application. If the request is successful,
        Amazon GameLift Streams begins to create an application and sets the status to INITIALIZED. When an application
        reaches READY status, you can use the application to set up stream groups and start streams. To track
        application status, call GetApplication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/applications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequest | ApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateApplicationOutput],
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    async def delete_application(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteApplicationErrorBody]:
        """Permanently deletes an Amazon GameLift Streams application resource. This also deletes the application
        content files stored with Amazon GameLift Streams. However, this does not delete the original files that you
        uploaded to your Amazon S3 bucket; you can delete these any time after Amazon GameLift Streams creates an
        application, which is the only time Amazon GameLift Streams accesses your Amazon S3 bucket. You can only delete
        an application that meets the following conditions: The application is in READY or ERROR status. You cannot
        delete an application that's in PROCESSING or INITIALIZED status. The application is not the default application
        of any stream groups. You must first delete the stream group by using DeleteStreamGroup. The application is not
        linked to any stream groups. You must first unlink the stream group by using DisassociateApplications. An
        application is not streaming in any ongoing stream session. You must wait until the client ends the stream
        session or call TerminateStreamSession to end the stream. If any active stream groups exist for this
        application, this request returns a ValidationException.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/applications/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    async def get_application(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetApplicationOutput, GetApplicationErrorBody]:
        """Retrieves properties for an Amazon GameLift Streams application resource. Specify the ID of the application
        that you want to retrieve. If the operation is successful, it returns properties for the requested application.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/applications/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetApplicationOutput],
            error_mapper=get_application_error_mapper,
            request_options=request_options,
        )

    async def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationsOutput, ListApplicationsErrorBody]:
        """Retrieves a list of all Amazon GameLift Streams applications that are associated with the Amazon Web Services
        account in use. This operation returns applications in all statuses, in no particular order. You can paginate
        the results as needed.

        Args:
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
            url_template=self._server.secondary("/applications"),
            query_params=[param[str | None]("NextToken", next_token), param[int | None]("MaxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListApplicationsOutput],
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    async def update_application(
        self,
        identifier: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApplicationOutput, UpdateApplicationErrorBody]:
        """Updates the mutable configuration settings for a Amazon GameLift Streams application resource. You can change
        the Description, ApplicationLogOutputUri, and ApplicationLogPaths. To update application settings, specify the
        application ID and provide the new values. If the operation is successful, it returns the complete updated set
        of settings for the application.

        Args:
            identifier: An Amazon Resource Name (ARN) or ID that uniquely identifies the application resource. Example
                ARN: arn:aws:gameliftstreams:us-west-2:111122223333:application/a-9ZY8X7Wv6. Example ID: a-9ZY8X7Wv6.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/applications/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateApplicationOutput],
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )
