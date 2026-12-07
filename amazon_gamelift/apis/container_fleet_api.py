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
from ..errors.create_container_fleet_error import CreateContainerFleetErrorBody, create_container_fleet_error_mapper
from ..errors.delete_container_fleet_error import DeleteContainerFleetErrorBody, delete_container_fleet_error_mapper
from ..errors.describe_container_fleet_error import (
    DescribeContainerFleetErrorBody,
    describe_container_fleet_error_mapper,
)
from ..errors.list_container_fleets_error import ListContainerFleetsErrorBody, list_container_fleets_error_mapper
from ..errors.update_container_fleet_error import UpdateContainerFleetErrorBody, update_container_fleet_error_mapper
from ..models.enums.x_amz_target_amazon_game_lift_container_fleet_api import (
    XAmzTargetAmazonGameLiftContainerFleetApiOrStr,
)
from ..models.enums.x_amz_target_delete_container_fleet import XAmzTargetDeleteContainerFleetOrStr
from ..models.enums.x_amz_target_describe_container_fleet import XAmzTargetDescribeContainerFleetOrStr
from ..models.enums.x_amz_target_list_container_fleets import XAmzTargetListContainerFleetsOrStr
from ..models.enums.x_amz_target_update_container_fleet import XAmzTargetUpdateContainerFleetOrStr
from ..server.server import Server


class ContainerFleetApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContainerFleetApiWithRawResponse(client, server, auth)

    def create_container_fleet(
        self,
        x_amz_target: XAmzTargetAmazonGameLiftContainerFleetApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Creates a managed fleet of Amazon Elastic Compute
        Cloud (Amazon EC2) instances to host your containerized game servers. Use this operation to define how to deploy
        a container architecture onto each fleet instance and configure fleet settings. You can create a container fleet
        in any Amazon Web Services Regions that Amazon GameLift Servers supports for multi-location fleets. A container
        fleet can be deployed to a single location or multiple locations. Container fleets are deployed with Amazon
        Linux 2023 as the instance operating system. Define the fleet's container architecture using container group
        definitions. Each fleet can have one of the following container group types: The game server container group
        runs your game server build and dependent software. Amazon GameLift Servers deploys one or more replicas of this
        container group to each fleet instance. The number of replicas depends on the computing capabilities of the
        fleet instance in use. An optional per-instance container group might be used to run other software that only
        needs to run once per instance, such as background services, logging, or test processes. One per-i

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; InvalidRequestException; LimitExceededException; TaggingFailedException;
                UnauthorizedException; UnsupportedRegionException InternalServiceException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_container_fleet(x_amz_target, request_options=request_options))

    def delete_container_fleet(
        self, x_amz_target: XAmzTargetDeleteContainerFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This API works with the following fleet types: Container Deletes all resources and information related to a
        container fleet and shuts down currently running fleet instances, including those in remote locations. The
        container fleet must be in ACTIVE status to be deleted. To delete a fleet, specify the fleet ID to be
        terminated. During the deletion process, the fleet status is changed to DELETING. Learn more Setting up Amazon
        GameLift Servers Fleets

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; TaggingFailedException;
                UnauthorizedException; UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_container_fleet(x_amz_target, request_options=request_options))

    def describe_container_fleet(
        self,
        x_amz_target: XAmzTargetDescribeContainerFleetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves the properties for a container fleet. When
        requesting attributes for multiple fleets, use the pagination parameters to retrieve results as a set of
        sequential pages. Request options Get container fleet properties for a single fleet. Provide either the fleet ID
        or ARN value. Results If successful, a ContainerFleet object is returned. This object includes the fleet
        properties, including information about the most recent deployment. Some API operations limit the number of
        fleet IDs that are allowed in one request. If a request exceeds this limit, the request fails and the error
        message contains the maximum allowed number.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; NotFoundException; UnauthorizedException;
                UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_container_fleet(x_amz_target, request_options=request_options))

    def list_container_fleets(
        self, x_amz_target: XAmzTargetListContainerFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This API works with the following fleet types: Container Retrieves a collection of container fleet resources
        in an Amazon Web Services Region. For fleets that have multiple locations, this operation retrieves fleets based
        on their home Region only. Request options Get a list of all fleets. Call this operation without specifying a
        container group definition. Get a list of fleets filtered by container group definition. Provide the container
        group definition name or ARN value. To get a list of all Amazon GameLift Servers Realtime fleets with a specific
        configuration script, provide the script ID. Use the pagination parameters to retrieve results as a set of
        sequential pages. If successful, this operation returns a collection of container fleets that match the request
        parameters. A NextToken value is also returned if there are more result pages to retrieve. Fleet IDs are
        returned in no particular order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; UnauthorizedException;
                UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_container_fleets(x_amz_target, request_options=request_options))

    def update_container_fleet(
        self, x_amz_target: XAmzTargetUpdateContainerFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This API works with the following fleet types: Container Updates the properties of a managed container fleet.
        Depending on the properties being updated, this operation might initiate a fleet deployment. You can track
        deployments for a fleet using
        https://docs.aws.amazon.com/gamelift/latest/apireference/API_DescribeFleetDeployment.html. A managed fleet's
        runtime environment, which depends on the fleet's Amazon Machine Image (AMI) version, can't be updated. You must
        create a new fleet. As a best practice, we recommend replacing your managed fleets every 30 days to maintain a
        secure and up-to-date runtime environment for your hosted game servers. For guidance, see Security best
        practices for Amazon GameLift Servers. Request options As with CreateContainerFleet, many fleet properties use
        common defaults or are calculated based on the fleet's container group definitions. Update fleet properties that
        result in a fleet deployment. Include only those properties that you want to change. Specify deployment
        configuration settings. Update fleet properties that don't result in a fleet deployment. Include only those
        properties that you want to change. Changes to the following properties initiate

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; LimitExceededException; NotFoundException;
                NotReadyException; UnauthorizedException; UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_container_fleet(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ContainerFleetApiWithRawResponse:
        return self._with_raw_response


class AsyncContainerFleetApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContainerFleetApiWithRawResponse(client, server, auth)

    async def create_container_fleet(
        self,
        x_amz_target: XAmzTargetAmazonGameLiftContainerFleetApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Creates a managed fleet of Amazon Elastic Compute
        Cloud (Amazon EC2) instances to host your containerized game servers. Use this operation to define how to deploy
        a container architecture onto each fleet instance and configure fleet settings. You can create a container fleet
        in any Amazon Web Services Regions that Amazon GameLift Servers supports for multi-location fleets. A container
        fleet can be deployed to a single location or multiple locations. Container fleets are deployed with Amazon
        Linux 2023 as the instance operating system. Define the fleet's container architecture using container group
        definitions. Each fleet can have one of the following container group types: The game server container group
        runs your game server build and dependent software. Amazon GameLift Servers deploys one or more replicas of this
        container group to each fleet instance. The number of replicas depends on the computing capabilities of the
        fleet instance in use. An optional per-instance container group might be used to run other software that only
        needs to run once per instance, such as background services, logging, or test processes. One per-i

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
            await self._with_raw_response.create_container_fleet(x_amz_target, request_options=request_options)
        )

    async def delete_container_fleet(
        self,
        x_amz_target: XAmzTargetDeleteContainerFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Deletes all resources and information related to a
        container fleet and shuts down currently running fleet instances, including those in remote locations. The
        container fleet must be in ACTIVE status to be deleted. To delete a fleet, specify the fleet ID to be
        terminated. During the deletion process, the fleet status is changed to DELETING. Learn more Setting up Amazon
        GameLift Servers Fleets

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
            await self._with_raw_response.delete_container_fleet(x_amz_target, request_options=request_options)
        )

    async def describe_container_fleet(
        self,
        x_amz_target: XAmzTargetDescribeContainerFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves the properties for a container fleet. When
        requesting attributes for multiple fleets, use the pagination parameters to retrieve results as a set of
        sequential pages. Request options Get container fleet properties for a single fleet. Provide either the fleet ID
        or ARN value. Results If successful, a ContainerFleet object is returned. This object includes the fleet
        properties, including information about the most recent deployment. Some API operations limit the number of
        fleet IDs that are allowed in one request. If a request exceeds this limit, the request fails and the error
        message contains the maximum allowed number.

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
            await self._with_raw_response.describe_container_fleet(x_amz_target, request_options=request_options)
        )

    async def list_container_fleets(
        self,
        x_amz_target: XAmzTargetListContainerFleetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Retrieves a collection of container fleet resources
        in an Amazon Web Services Region. For fleets that have multiple locations, this operation retrieves fleets based
        on their home Region only. Request options Get a list of all fleets. Call this operation without specifying a
        container group definition. Get a list of fleets filtered by container group definition. Provide the container
        group definition name or ARN value. To get a list of all Amazon GameLift Servers Realtime fleets with a specific
        configuration script, provide the script ID. Use the pagination parameters to retrieve results as a set of
        sequential pages. If successful, this operation returns a collection of container fleets that match the request
        parameters. A NextToken value is also returned if there are more result pages to retrieve. Fleet IDs are
        returned in no particular order.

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
            await self._with_raw_response.list_container_fleets(x_amz_target, request_options=request_options)
        )

    async def update_container_fleet(
        self,
        x_amz_target: XAmzTargetUpdateContainerFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API works with the following fleet types: Container Updates the properties of a managed container fleet.
        Depending on the properties being updated, this operation might initiate a fleet deployment. You can track
        deployments for a fleet using
        https://docs.aws.amazon.com/gamelift/latest/apireference/API_DescribeFleetDeployment.html. A managed fleet's
        runtime environment, which depends on the fleet's Amazon Machine Image (AMI) version, can't be updated. You must
        create a new fleet. As a best practice, we recommend replacing your managed fleets every 30 days to maintain a
        secure and up-to-date runtime environment for your hosted game servers. For guidance, see Security best
        practices for Amazon GameLift Servers. Request options As with CreateContainerFleet, many fleet properties use
        common defaults or are calculated based on the fleet's container group definitions. Update fleet properties that
        result in a fleet deployment. Include only those properties that you want to change. Specify deployment
        configuration settings. Update fleet properties that don't result in a fleet deployment. Include only those
        properties that you want to change. Changes to the following properties initiate

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException; LimitExceededException; NotFoundException;
                NotReadyException; UnauthorizedException; UnsupportedRegionException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_container_fleet(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncContainerFleetApiWithRawResponse:
        return self._with_raw_response


class ContainerFleetApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_container_fleet(
        self,
        x_amz_target: XAmzTargetAmazonGameLiftContainerFleetApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContainerFleetErrorBody]:
        """This API works with the following fleet types: Container Creates a managed fleet of Amazon Elastic Compute
        Cloud (Amazon EC2) instances to host your containerized game servers. Use this operation to define how to deploy
        a container architecture onto each fleet instance and configure fleet settings. You can create a container fleet
        in any Amazon Web Services Regions that Amazon GameLift Servers supports for multi-location fleets. A container
        fleet can be deployed to a single location or multiple locations. Container fleets are deployed with Amazon
        Linux 2023 as the instance operating system. Define the fleet's container architecture using container group
        definitions. Each fleet can have one of the following container group types: The game server container group
        runs your game server build and dependent software. Amazon GameLift Servers deploys one or more replicas of this
        container group to each fleet instance. The number of replicas depends on the computing capabilities of the
        fleet instance in use. An optional per-instance container group might be used to run other software that only
        needs to run once per instance, such as background services, logging, or test processes. One per-i

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContainerFleet"),
            headers=[
                param[XAmzTargetAmazonGameLiftContainerFleetApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_container_fleet_error_mapper,
            request_options=request_options,
        )

    def delete_container_fleet(
        self, x_amz_target: XAmzTargetDeleteContainerFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteContainerFleetErrorBody]:
        """This API works with the following fleet types: Container Deletes all resources and information related to a
        container fleet and shuts down currently running fleet instances, including those in remote locations. The
        container fleet must be in ACTIVE status to be deleted. To delete a fleet, specify the fleet ID to be
        terminated. During the deletion process, the fleet status is changed to DELETING. Learn more Setting up Amazon
        GameLift Servers Fleets

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContainerFleet"),
            headers=[
                param[XAmzTargetDeleteContainerFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_container_fleet_error_mapper,
            request_options=request_options,
        )

    def describe_container_fleet(
        self,
        x_amz_target: XAmzTargetDescribeContainerFleetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContainerFleetErrorBody]:
        """This API works with the following fleet types: Container Retrieves the properties for a container fleet. When
        requesting attributes for multiple fleets, use the pagination parameters to retrieve results as a set of
        sequential pages. Request options Get container fleet properties for a single fleet. Provide either the fleet ID
        or ARN value. Results If successful, a ContainerFleet object is returned. This object includes the fleet
        properties, including information about the most recent deployment. Some API operations limit the number of
        fleet IDs that are allowed in one request. If a request exceeds this limit, the request fails and the error
        message contains the maximum allowed number.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContainerFleet"),
            headers=[
                param[XAmzTargetDescribeContainerFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_container_fleet_error_mapper,
            request_options=request_options,
        )

    def list_container_fleets(
        self, x_amz_target: XAmzTargetListContainerFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListContainerFleetsErrorBody]:
        """This API works with the following fleet types: Container Retrieves a collection of container fleet resources
        in an Amazon Web Services Region. For fleets that have multiple locations, this operation retrieves fleets based
        on their home Region only. Request options Get a list of all fleets. Call this operation without specifying a
        container group definition. Get a list of fleets filtered by container group definition. Provide the container
        group definition name or ARN value. To get a list of all Amazon GameLift Servers Realtime fleets with a specific
        configuration script, provide the script ID. Use the pagination parameters to retrieve results as a set of
        sequential pages. If successful, this operation returns a collection of container fleets that match the request
        parameters. A NextToken value is also returned if there are more result pages to retrieve. Fleet IDs are
        returned in no particular order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContainerFleets"),
            headers=[
                param[XAmzTargetListContainerFleetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_container_fleets_error_mapper,
            request_options=request_options,
        )

    def update_container_fleet(
        self, x_amz_target: XAmzTargetUpdateContainerFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateContainerFleetErrorBody]:
        """This API works with the following fleet types: Container Updates the properties of a managed container fleet.
        Depending on the properties being updated, this operation might initiate a fleet deployment. You can track
        deployments for a fleet using
        https://docs.aws.amazon.com/gamelift/latest/apireference/API_DescribeFleetDeployment.html. A managed fleet's
        runtime environment, which depends on the fleet's Amazon Machine Image (AMI) version, can't be updated. You must
        create a new fleet. As a best practice, we recommend replacing your managed fleets every 30 days to maintain a
        secure and up-to-date runtime environment for your hosted game servers. For guidance, see Security best
        practices for Amazon GameLift Servers. Request options As with CreateContainerFleet, many fleet properties use
        common defaults or are calculated based on the fleet's container group definitions. Update fleet properties that
        result in a fleet deployment. Include only those properties that you want to change. Specify deployment
        configuration settings. Update fleet properties that don't result in a fleet deployment. Include only those
        properties that you want to change. Changes to the following properties initiate

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContainerFleet"),
            headers=[
                param[XAmzTargetUpdateContainerFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_container_fleet_error_mapper,
            request_options=request_options,
        )


class AsyncContainerFleetApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_container_fleet(
        self,
        x_amz_target: XAmzTargetAmazonGameLiftContainerFleetApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContainerFleetErrorBody]:
        """This API works with the following fleet types: Container Creates a managed fleet of Amazon Elastic Compute
        Cloud (Amazon EC2) instances to host your containerized game servers. Use this operation to define how to deploy
        a container architecture onto each fleet instance and configure fleet settings. You can create a container fleet
        in any Amazon Web Services Regions that Amazon GameLift Servers supports for multi-location fleets. A container
        fleet can be deployed to a single location or multiple locations. Container fleets are deployed with Amazon
        Linux 2023 as the instance operating system. Define the fleet's container architecture using container group
        definitions. Each fleet can have one of the following container group types: The game server container group
        runs your game server build and dependent software. Amazon GameLift Servers deploys one or more replicas of this
        container group to each fleet instance. The number of replicas depends on the computing capabilities of the
        fleet instance in use. An optional per-instance container group might be used to run other software that only
        needs to run once per instance, such as background services, logging, or test processes. One per-i

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContainerFleet"),
            headers=[
                param[XAmzTargetAmazonGameLiftContainerFleetApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_container_fleet_error_mapper,
            request_options=request_options,
        )

    async def delete_container_fleet(
        self,
        x_amz_target: XAmzTargetDeleteContainerFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteContainerFleetErrorBody]:
        """This API works with the following fleet types: Container Deletes all resources and information related to a
        container fleet and shuts down currently running fleet instances, including those in remote locations. The
        container fleet must be in ACTIVE status to be deleted. To delete a fleet, specify the fleet ID to be
        terminated. During the deletion process, the fleet status is changed to DELETING. Learn more Setting up Amazon
        GameLift Servers Fleets

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContainerFleet"),
            headers=[
                param[XAmzTargetDeleteContainerFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_container_fleet_error_mapper,
            request_options=request_options,
        )

    async def describe_container_fleet(
        self,
        x_amz_target: XAmzTargetDescribeContainerFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeContainerFleetErrorBody]:
        """This API works with the following fleet types: Container Retrieves the properties for a container fleet. When
        requesting attributes for multiple fleets, use the pagination parameters to retrieve results as a set of
        sequential pages. Request options Get container fleet properties for a single fleet. Provide either the fleet ID
        or ARN value. Results If successful, a ContainerFleet object is returned. This object includes the fleet
        properties, including information about the most recent deployment. Some API operations limit the number of
        fleet IDs that are allowed in one request. If a request exceeds this limit, the request fails and the error
        message contains the maximum allowed number.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeContainerFleet"),
            headers=[
                param[XAmzTargetDescribeContainerFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_container_fleet_error_mapper,
            request_options=request_options,
        )

    async def list_container_fleets(
        self,
        x_amz_target: XAmzTargetListContainerFleetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContainerFleetsErrorBody]:
        """This API works with the following fleet types: Container Retrieves a collection of container fleet resources
        in an Amazon Web Services Region. For fleets that have multiple locations, this operation retrieves fleets based
        on their home Region only. Request options Get a list of all fleets. Call this operation without specifying a
        container group definition. Get a list of fleets filtered by container group definition. Provide the container
        group definition name or ARN value. To get a list of all Amazon GameLift Servers Realtime fleets with a specific
        configuration script, provide the script ID. Use the pagination parameters to retrieve results as a set of
        sequential pages. If successful, this operation returns a collection of container fleets that match the request
        parameters. A NextToken value is also returned if there are more result pages to retrieve. Fleet IDs are
        returned in no particular order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContainerFleets"),
            headers=[
                param[XAmzTargetListContainerFleetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_container_fleets_error_mapper,
            request_options=request_options,
        )

    async def update_container_fleet(
        self,
        x_amz_target: XAmzTargetUpdateContainerFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContainerFleetErrorBody]:
        """This API works with the following fleet types: Container Updates the properties of a managed container fleet.
        Depending on the properties being updated, this operation might initiate a fleet deployment. You can track
        deployments for a fleet using
        https://docs.aws.amazon.com/gamelift/latest/apireference/API_DescribeFleetDeployment.html. A managed fleet's
        runtime environment, which depends on the fleet's Amazon Machine Image (AMI) version, can't be updated. You must
        create a new fleet. As a best practice, we recommend replacing your managed fleets every 30 days to maintain a
        secure and up-to-date runtime environment for your hosted game servers. For guidance, see Security best
        practices for Amazon GameLift Servers. Request options As with CreateContainerFleet, many fleet properties use
        common defaults or are calculated based on the fleet's container group definitions. Update fleet properties that
        result in a fleet deployment. Include only those properties that you want to change. Specify deployment
        configuration settings. Update fleet properties that don't result in a fleet deployment. Include only those
        properties that you want to change. Changes to the following properties initiate

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContainerFleet"),
            headers=[
                param[XAmzTargetUpdateContainerFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_container_fleet_error_mapper,
            request_options=request_options,
        )
