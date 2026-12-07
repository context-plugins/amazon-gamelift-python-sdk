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
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_container_group_definition_error import (
    CreateContainerGroupDefinitionErrorBody,
    create_container_group_definition_error_mapper,
)
from ..errors.delete_container_group_definition_error import (
    DeleteContainerGroupDefinitionErrorBody,
    delete_container_group_definition_error_mapper,
)
from ..errors.describe_container_group_definition_error import (
    DescribeContainerGroupDefinitionErrorBody,
    describe_container_group_definition_error_mapper,
)
from ..errors.list_container_group_definitions_error import (
    ListContainerGroupDefinitionsErrorBody,
    list_container_group_definitions_error_mapper,
)
from ..errors.update_container_group_definition_error import (
    UpdateContainerGroupDefinitionErrorBody,
    update_container_group_definition_error_mapper,
)
from ..models.enums.x_amz_target_amazon_game_lift_container_group_definition_api import (
    XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr,
)
from ..models.enums.x_amz_target_delete_container_group_definition import XAmzTargetDeleteContainerGroupDefinitionOrStr
from ..models.enums.x_amz_target_describe_container_group_definition import (
    XAmzTargetDescribeContainerGroupDefinitionOrStr,
)
from ..models.enums.x_amz_target_list_container_group_definitions import XAmzTargetListContainerGroupDefinitionsOrStr
from ..models.enums.x_amz_target_update_container_group_definition import XAmzTargetUpdateContainerGroupDefinitionOrStr
from ..server.server import Server


class ContainerGroupDefinitionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContainerGroupDefinitionApiWithRawResponse(client, server, auth)

    def create_container_group_definition(
        self,
        x_amz_target: XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Creates a ContainerGroupDefinition that describes a
        set of containers for hosting your game server with Amazon GameLift Servers managed containers hosting. An
        Amazon GameLift Servers container group is similar to a container task or pod. Use container group definitions
        when you create a container fleet with CreateContainerFleet. A container group definition determines how Amazon
        GameLift Servers deploys your containers to each instance in a container fleet. You can maintain multiple
        versions of a container group definition. There are two types of container groups: A game server container group
        has the containers that run your game server application and supporting software. A game server container group
        can have these container types: Game server container. This container runs your game server. You can define one
        game server container in a game server container group. Support container. This container runs software in
        parallel with your game server. You can define up to 8 support containers in a game server group. When building
        a game server container group definition, you can choose to bundle your game server executable and

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; InvalidRequestException; LimitExceededException; TaggingFailedException;
                UnauthorizedException; UnsupportedRegionException InternalServiceException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_container_group_definition(x_amz_target, request_options=request_options)
        )

    def delete_container_group_definition(
        self,
        x_amz_target: XAmzTargetDeleteContainerGroupDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Request options: Deletes a container group
        definition. Delete an entire container group definition, including all versions. Specify the container group
        definition name, or use an ARN value without the version number. Delete a particular version. Specify the
        container group definition name and a version number, or use an ARN value that includes the version number. Keep
        the newest versions and delete all older versions. Specify the container group definition name and the number of
        versions to retain. For example, set VersionCountToRetain to 5 to delete all but the five most recent versions.
        Result If successful, Amazon GameLift Servers removes the container group definition versions that you request
        deletion for. This request will fail for any requested versions if the following is true: If the version is
        being used in an active fleet If the version is being deployed to a fleet in a deployment that's currently in
        progress. If the version is designated as a rollback definition in a fleet deployment that's currently in
        progress. Learn more Manage a container group definition

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; TaggingFailedException;
                UnauthorizedException; UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_container_group_definition(x_amz_target, request_options=request_options)
        )

    def describe_container_group_definition(
        self,
        x_amz_target: XAmzTargetDescribeContainerGroupDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves the properties of a container group
        definition, including all container definitions in the group. Request options: Retrieve the latest version of a
        container group definition. Specify the container group definition name only, or use an ARN value without a
        version number. Retrieve a particular version. Specify the container group definition name and a version number,
        or use an ARN value that includes the version number. Results: If successful, this operation returns the
        complete properties of a container group definition version. Learn more Manage a container group definition

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException;
                UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_container_group_definition(x_amz_target, request_options=request_options)
        )

    def list_container_group_definitions(
        self,
        x_amz_target: XAmzTargetListContainerGroupDefinitionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves container group definitions for the Amazon
        Web Services account and Amazon Web Services Region. Use the pagination parameters to retrieve results in a set
        of sequential pages. This operation returns only the latest version of each definition. To retrieve all versions
        of a container group definition, use ListContainerGroupDefinitionVersions. Request options: Retrieve the most
        recent versions of all container group definitions. Retrieve the most recent versions of all container group
        definitions, filtered by type. Specify the container group type to filter on. Results: If successful, this
        operation returns the complete properties of a set of container group definition versions that match the
        request. This operation returns the list of container group definitions in no particular order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; UnauthorizedException;
                UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_container_group_definitions(x_amz_target, request_options=request_options)
        )

    def update_container_group_definition(
        self,
        x_amz_target: XAmzTargetUpdateContainerGroupDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Updates properties in an existing container group
        definition. This operation doesn't replace the definition. Instead, it creates a new version of the definition
        and saves it separately. You can access all versions that you choose to retain. The only property you can't
        update is the container group type. Request options: Update based on the latest version of the container group
        definition. Specify the container group definition name only, or use an ARN value without a version number.
        Provide updated values for the properties that you want to change only. All other values remain the same as the
        latest version. Update based on a specific version of the container group definition. Specify the container
        group definition name and a source version number, or use an ARN value with a version number. Provide updated
        values for the properties that you want to change only. All other values remain the same as the source version.
        Change a game server container definition. Provide a complete set of container definitions, including the
        updated definition. Add or change a support container definition. Provide a complete set of container defin

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; LimitExceededException; NotFoundException;
                UnauthorizedException; UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_container_group_definition(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ContainerGroupDefinitionApiWithRawResponse:
        return self._with_raw_response


class AsyncContainerGroupDefinitionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContainerGroupDefinitionApiWithRawResponse(client, server, auth)

    async def create_container_group_definition(
        self,
        x_amz_target: XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Creates a ContainerGroupDefinition that describes a
        set of containers for hosting your game server with Amazon GameLift Servers managed containers hosting. An
        Amazon GameLift Servers container group is similar to a container task or pod. Use container group definitions
        when you create a container fleet with CreateContainerFleet. A container group definition determines how Amazon
        GameLift Servers deploys your containers to each instance in a container fleet. You can maintain multiple
        versions of a container group definition. There are two types of container groups: A game server container group
        has the containers that run your game server application and supporting software. A game server container group
        can have these container types: Game server container. This container runs your game server. You can define one
        game server container in a game server container group. Support container. This container runs software in
        parallel with your game server. You can define up to 8 support containers in a game server group. When building
        a game server container group definition, you can choose to bundle your game server executable and

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; InvalidRequestException; LimitExceededException; TaggingFailedException;
                UnauthorizedException; UnsupportedRegionException InternalServiceException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_container_group_definition(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_container_group_definition(
        self,
        x_amz_target: XAmzTargetDeleteContainerGroupDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Request options: Deletes a container group
        definition. Delete an entire container group definition, including all versions. Specify the container group
        definition name, or use an ARN value without the version number. Delete a particular version. Specify the
        container group definition name and a version number, or use an ARN value that includes the version number. Keep
        the newest versions and delete all older versions. Specify the container group definition name and the number of
        versions to retain. For example, set VersionCountToRetain to 5 to delete all but the five most recent versions.
        Result If successful, Amazon GameLift Servers removes the container group definition versions that you request
        deletion for. This request will fail for any requested versions if the following is true: If the version is
        being used in an active fleet If the version is being deployed to a fleet in a deployment that's currently in
        progress. If the version is designated as a rollback definition in a fleet deployment that's currently in
        progress. Learn more Manage a container group definition

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; TaggingFailedException;
                UnauthorizedException; UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_container_group_definition(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_container_group_definition(
        self,
        x_amz_target: XAmzTargetDescribeContainerGroupDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves the properties of a container group
        definition, including all container definitions in the group. Request options: Retrieve the latest version of a
        container group definition. Specify the container group definition name only, or use an ARN value without a
        version number. Retrieve a particular version. Specify the container group definition name and a version number,
        or use an ARN value that includes the version number. Results: If successful, this operation returns the
        complete properties of a container group definition version. Learn more Manage a container group definition

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException;
                UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_container_group_definition(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_container_group_definitions(
        self,
        x_amz_target: XAmzTargetListContainerGroupDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves container group definitions for the Amazon
        Web Services account and Amazon Web Services Region. Use the pagination parameters to retrieve results in a set
        of sequential pages. This operation returns only the latest version of each definition. To retrieve all versions
        of a container group definition, use ListContainerGroupDefinitionVersions. Request options: Retrieve the most
        recent versions of all container group definitions. Retrieve the most recent versions of all container group
        definitions, filtered by type. Specify the container group type to filter on. Results: If successful, this
        operation returns the complete properties of a set of container group definition versions that match the
        request. This operation returns the list of container group definitions in no particular order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; UnauthorizedException;
                UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_container_group_definitions(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_container_group_definition(
        self,
        x_amz_target: XAmzTargetUpdateContainerGroupDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Updates properties in an existing container group
        definition. This operation doesn't replace the definition. Instead, it creates a new version of the definition
        and saves it separately. You can access all versions that you choose to retain. The only property you can't
        update is the container group type. Request options: Update based on the latest version of the container group
        definition. Specify the container group definition name only, or use an ARN value without a version number.
        Provide updated values for the properties that you want to change only. All other values remain the same as the
        latest version. Update based on a specific version of the container group definition. Specify the container
        group definition name and a source version number, or use an ARN value with a version number. Provide updated
        values for the properties that you want to change only. All other values remain the same as the source version.
        Change a game server container definition. Provide a complete set of container definitions, including the
        updated definition. Add or change a support container definition. Provide a complete set of container defin

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; LimitExceededException; NotFoundException;
                UnauthorizedException; UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_container_group_definition(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncContainerGroupDefinitionApiWithRawResponse:
        return self._with_raw_response


class ContainerGroupDefinitionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_container_group_definition(
        self,
        x_amz_target: XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContainerGroupDefinitionErrorBody]:
        """This API works with the following fleet types: Container Creates a ContainerGroupDefinition that describes a
        set of containers for hosting your game server with Amazon GameLift Servers managed containers hosting. An
        Amazon GameLift Servers container group is similar to a container task or pod. Use container group definitions
        when you create a container fleet with CreateContainerFleet. A container group definition determines how Amazon
        GameLift Servers deploys your containers to each instance in a container fleet. You can maintain multiple
        versions of a container group definition. There are two types of container groups: A game server container group
        has the containers that run your game server application and supporting software. A game server container group
        can have these container types: Game server container. This container runs your game server. You can define one
        game server container in a game server container group. Support container. This container runs software in
        parallel with your game server. You can define up to 8 support containers in a game server group. When building
        a game server container group definition, you can choose to bundle your game server executable and

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContainerGroupDefinition"),
            headers=[
                param[XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_container_group_definition_error_mapper,
            request_options=request_options,
        )

    def delete_container_group_definition(
        self,
        x_amz_target: XAmzTargetDeleteContainerGroupDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteContainerGroupDefinitionErrorBody]:
        """This API works with the following fleet types: Container Request options: Deletes a container group
        definition. Delete an entire container group definition, including all versions. Specify the container group
        definition name, or use an ARN value without the version number. Delete a particular version. Specify the
        container group definition name and a version number, or use an ARN value that includes the version number. Keep
        the newest versions and delete all older versions. Specify the container group definition name and the number of
        versions to retain. For example, set VersionCountToRetain to 5 to delete all but the five most recent versions.
        Result If successful, Amazon GameLift Servers removes the container group definition versions that you request
        deletion for. This request will fail for any requested versions if the following is true: If the version is
        being used in an active fleet If the version is being deployed to a fleet in a deployment that's currently in
        progress. If the version is designated as a rollback definition in a fleet deployment that's currently in
        progress. Learn more Manage a container group definition

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContainerGroupDefinition"),
            headers=[
                param[XAmzTargetDeleteContainerGroupDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_container_group_definition_error_mapper,
            request_options=request_options,
        )

    def describe_container_group_definition(
        self,
        x_amz_target: XAmzTargetDescribeContainerGroupDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContainerGroupDefinitionErrorBody]:
        """This API works with the following fleet types: Container Retrieves the properties of a container group
        definition, including all container definitions in the group. Request options: Retrieve the latest version of a
        container group definition. Specify the container group definition name only, or use an ARN value without a
        version number. Retrieve a particular version. Specify the container group definition name and a version number,
        or use an ARN value that includes the version number. Results: If successful, this operation returns the
        complete properties of a container group definition version. Learn more Manage a container group definition

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContainerGroupDefinition"),
            headers=[
                param[XAmzTargetDescribeContainerGroupDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_container_group_definition_error_mapper,
            request_options=request_options,
        )

    def list_container_group_definitions(
        self,
        x_amz_target: XAmzTargetListContainerGroupDefinitionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContainerGroupDefinitionsErrorBody]:
        """This API works with the following fleet types: Container Retrieves container group definitions for the Amazon
        Web Services account and Amazon Web Services Region. Use the pagination parameters to retrieve results in a set
        of sequential pages. This operation returns only the latest version of each definition. To retrieve all versions
        of a container group definition, use ListContainerGroupDefinitionVersions. Request options: Retrieve the most
        recent versions of all container group definitions. Retrieve the most recent versions of all container group
        definitions, filtered by type. Specify the container group type to filter on. Results: If successful, this
        operation returns the complete properties of a set of container group definition versions that match the
        request. This operation returns the list of container group definitions in no particular order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContainerGroupDefinitions"),
            headers=[
                param[XAmzTargetListContainerGroupDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_container_group_definitions_error_mapper,
            request_options=request_options,
        )

    def update_container_group_definition(
        self,
        x_amz_target: XAmzTargetUpdateContainerGroupDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContainerGroupDefinitionErrorBody]:
        """This API works with the following fleet types: Container Updates properties in an existing container group
        definition. This operation doesn't replace the definition. Instead, it creates a new version of the definition
        and saves it separately. You can access all versions that you choose to retain. The only property you can't
        update is the container group type. Request options: Update based on the latest version of the container group
        definition. Specify the container group definition name only, or use an ARN value without a version number.
        Provide updated values for the properties that you want to change only. All other values remain the same as the
        latest version. Update based on a specific version of the container group definition. Specify the container
        group definition name and a source version number, or use an ARN value with a version number. Provide updated
        values for the properties that you want to change only. All other values remain the same as the source version.
        Change a game server container definition. Provide a complete set of container definitions, including the
        updated definition. Add or change a support container definition. Provide a complete set of container defin

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContainerGroupDefinition"),
            headers=[
                param[XAmzTargetUpdateContainerGroupDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_container_group_definition_error_mapper,
            request_options=request_options,
        )


class AsyncContainerGroupDefinitionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_container_group_definition(
        self,
        x_amz_target: XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContainerGroupDefinitionErrorBody]:
        """This API works with the following fleet types: Container Creates a ContainerGroupDefinition that describes a
        set of containers for hosting your game server with Amazon GameLift Servers managed containers hosting. An
        Amazon GameLift Servers container group is similar to a container task or pod. Use container group definitions
        when you create a container fleet with CreateContainerFleet. A container group definition determines how Amazon
        GameLift Servers deploys your containers to each instance in a container fleet. You can maintain multiple
        versions of a container group definition. There are two types of container groups: A game server container group
        has the containers that run your game server application and supporting software. A game server container group
        can have these container types: Game server container. This container runs your game server. You can define one
        game server container in a game server container group. Support container. This container runs software in
        parallel with your game server. You can define up to 8 support containers in a game server group. When building
        a game server container group definition, you can choose to bundle your game server executable and

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContainerGroupDefinition"),
            headers=[
                param[XAmzTargetAmazonGameLiftContainerGroupDefinitionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_container_group_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_container_group_definition(
        self,
        x_amz_target: XAmzTargetDeleteContainerGroupDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteContainerGroupDefinitionErrorBody]:
        """This API works with the following fleet types: Container Request options: Deletes a container group
        definition. Delete an entire container group definition, including all versions. Specify the container group
        definition name, or use an ARN value without the version number. Delete a particular version. Specify the
        container group definition name and a version number, or use an ARN value that includes the version number. Keep
        the newest versions and delete all older versions. Specify the container group definition name and the number of
        versions to retain. For example, set VersionCountToRetain to 5 to delete all but the five most recent versions.
        Result If successful, Amazon GameLift Servers removes the container group definition versions that you request
        deletion for. This request will fail for any requested versions if the following is true: If the version is
        being used in an active fleet If the version is being deployed to a fleet in a deployment that's currently in
        progress. If the version is designated as a rollback definition in a fleet deployment that's currently in
        progress. Learn more Manage a container group definition

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContainerGroupDefinition"),
            headers=[
                param[XAmzTargetDeleteContainerGroupDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_container_group_definition_error_mapper,
            request_options=request_options,
        )

    async def describe_container_group_definition(
        self,
        x_amz_target: XAmzTargetDescribeContainerGroupDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContainerGroupDefinitionErrorBody]:
        """This API works with the following fleet types: Container Retrieves the properties of a container group
        definition, including all container definitions in the group. Request options: Retrieve the latest version of a
        container group definition. Specify the container group definition name only, or use an ARN value without a
        version number. Retrieve a particular version. Specify the container group definition name and a version number,
        or use an ARN value that includes the version number. Results: If successful, this operation returns the
        complete properties of a container group definition version. Learn more Manage a container group definition

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContainerGroupDefinition"),
            headers=[
                param[XAmzTargetDescribeContainerGroupDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_container_group_definition_error_mapper,
            request_options=request_options,
        )

    async def list_container_group_definitions(
        self,
        x_amz_target: XAmzTargetListContainerGroupDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContainerGroupDefinitionsErrorBody]:
        """This API works with the following fleet types: Container Retrieves container group definitions for the Amazon
        Web Services account and Amazon Web Services Region. Use the pagination parameters to retrieve results in a set
        of sequential pages. This operation returns only the latest version of each definition. To retrieve all versions
        of a container group definition, use ListContainerGroupDefinitionVersions. Request options: Retrieve the most
        recent versions of all container group definitions. Retrieve the most recent versions of all container group
        definitions, filtered by type. Specify the container group type to filter on. Results: If successful, this
        operation returns the complete properties of a set of container group definition versions that match the
        request. This operation returns the list of container group definitions in no particular order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContainerGroupDefinitions"),
            headers=[
                param[XAmzTargetListContainerGroupDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_container_group_definitions_error_mapper,
            request_options=request_options,
        )

    async def update_container_group_definition(
        self,
        x_amz_target: XAmzTargetUpdateContainerGroupDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContainerGroupDefinitionErrorBody]:
        """This API works with the following fleet types: Container Updates properties in an existing container group
        definition. This operation doesn't replace the definition. Instead, it creates a new version of the definition
        and saves it separately. You can access all versions that you choose to retain. The only property you can't
        update is the container group type. Request options: Update based on the latest version of the container group
        definition. Specify the container group definition name only, or use an ARN value without a version number.
        Provide updated values for the properties that you want to change only. All other values remain the same as the
        latest version. Update based on a specific version of the container group definition. Specify the container
        group definition name and a source version number, or use an ARN value with a version number. Provide updated
        values for the properties that you want to change only. All other values remain the same as the source version.
        Change a game server container definition. Provide a complete set of container definitions, including the
        updated definition. Add or change a support container definition. Provide a complete set of container defin

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContainerGroupDefinition"),
            headers=[
                param[XAmzTargetUpdateContainerGroupDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_container_group_definition_error_mapper,
            request_options=request_options,
        )
