from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..models.action_create_fleet_request import ActionCreateFleetRequest, ActionCreateFleetRequestDict
from ..models.action_delete_fleets_request import ActionDeleteFleetsRequest, ActionDeleteFleetsRequestDict
from ..models.action_describe_fleets_request import ActionDescribeFleetsRequest, ActionDescribeFleetsRequestDict
from ..models.action_modify_fleet_request import ActionModifyFleetRequest, ActionModifyFleetRequestDict
from ..server.server import Server


class Fleet:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FleetWithRawResponse(client, server, auth)

    def create_fleet(
        self,
        body: ActionCreateFleetRequest | ActionCreateFleetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an EC2 Fleet that contains the configuration information for On-Demand Instances and Spot Instances.
        Instances are launched immediately if there is available capacity. A single EC2 Fleet can include multiple
        launch specifications that vary by instance type, AMI, Availability Zone, or subnet. For more information, see
        EC2 Fleet in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_fleet(body, request_options=request_options))

    def delete_fleets(
        self,
        body: ActionDeleteFleetsRequest | ActionDeleteFleetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified EC2 Fleet request. After you delete an EC2 Fleet request, it launches no new instances.
        You must also specify whether a deleted EC2 Fleet request should terminate its instances. If you choose to
        terminate the instances, the EC2 Fleet request enters the deleted_terminating state. Otherwise, it enters the
        deleted_running state, and the instances continue to run until they are interrupted or you terminate them
        manually. A deleted instant fleet with running instances is not supported. When you delete an instant fleet,
        Amazon EC2 automatically terminates all its instances. For fleets with more than 1000 instances, the deletion
        request might fail. If your fleet has more than 1000 instances, first terminate most of the instances manually,
        leaving 1000 or fewer. Then delete the fleet, and the remaining instances will be terminated automatically.
        Terminating an instance is permanent and irreversible. After you terminate an instance, you can no longer
        connect to it, and it can't be recovered. All attached Amazon EBS volumes that are configured to be deleted on
        termination are also permanently deleted and can't be recovered. All data stored on instance store volumes is p

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_fleets(body, request_options=request_options))

    def describe_fleets(
        self,
        body: ActionDescribeFleetsRequest | ActionDescribeFleetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified EC2 Fleet or all of your EC2 Fleets. If a fleet is of type instant, you must specify
        the fleet ID in the request, otherwise the fleet does not appear in the response. For more information, see
        Describe your EC2 Fleet in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_fleets(body, request_options=request_options))

    def modify_fleet(
        self,
        body: ActionModifyFleetRequest | ActionModifyFleetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified EC2 Fleet. You can only modify an EC2 Fleet request of type maintain. While the EC2
        Fleet is being modified, it is in the modifying state. To scale up your EC2 Fleet, increase its target capacity.
        The EC2 Fleet launches the additional Spot Instances according to the allocation strategy for the EC2 Fleet
        request. If the allocation strategy is lowest-price, the EC2 Fleet launches instances using the Spot Instance
        pool with the lowest price. If the allocation strategy is diversified, the EC2 Fleet distributes the instances
        across the Spot Instance pools. If the allocation strategy is capacity-optimized, EC2 Fleet launches instances
        from Spot Instance pools with optimal capacity for the number of instances that are launching. To scale down
        your EC2 Fleet, decrease its target capacity. First, the EC2 Fleet cancels any open requests that exceed the new
        target capacity. You can request that the EC2 Fleet terminate Spot Instances until the size of the fleet no
        longer exceeds the new target capacity. If the allocation strategy is lowest-price, the EC2 Fleet terminates the
        instances with the highest price per unit. If the allocation strategy is capacity-optimized, the

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_fleet(body, request_options=request_options))

    @property
    def with_raw_response(self) -> FleetWithRawResponse:
        return self._with_raw_response


class AsyncFleet:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFleetWithRawResponse(client, server, auth)

    async def create_fleet(
        self,
        body: ActionCreateFleetRequest | ActionCreateFleetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an EC2 Fleet that contains the configuration information for On-Demand Instances and Spot Instances.
        Instances are launched immediately if there is available capacity. A single EC2 Fleet can include multiple
        launch specifications that vary by instance type, AMI, Availability Zone, or subnet. For more information, see
        EC2 Fleet in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_fleet(body, request_options=request_options))

    async def delete_fleets(
        self,
        body: ActionDeleteFleetsRequest | ActionDeleteFleetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified EC2 Fleet request. After you delete an EC2 Fleet request, it launches no new instances.
        You must also specify whether a deleted EC2 Fleet request should terminate its instances. If you choose to
        terminate the instances, the EC2 Fleet request enters the deleted_terminating state. Otherwise, it enters the
        deleted_running state, and the instances continue to run until they are interrupted or you terminate them
        manually. A deleted instant fleet with running instances is not supported. When you delete an instant fleet,
        Amazon EC2 automatically terminates all its instances. For fleets with more than 1000 instances, the deletion
        request might fail. If your fleet has more than 1000 instances, first terminate most of the instances manually,
        leaving 1000 or fewer. Then delete the fleet, and the remaining instances will be terminated automatically.
        Terminating an instance is permanent and irreversible. After you terminate an instance, you can no longer
        connect to it, and it can't be recovered. All attached Amazon EBS volumes that are configured to be deleted on
        termination are also permanently deleted and can't be recovered. All data stored on instance store volumes is p

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_fleets(body, request_options=request_options))

    async def describe_fleets(
        self,
        body: ActionDescribeFleetsRequest | ActionDescribeFleetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified EC2 Fleet or all of your EC2 Fleets. If a fleet is of type instant, you must specify
        the fleet ID in the request, otherwise the fleet does not appear in the response. For more information, see
        Describe your EC2 Fleet in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_fleets(body, request_options=request_options))

    async def modify_fleet(
        self,
        body: ActionModifyFleetRequest | ActionModifyFleetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified EC2 Fleet. You can only modify an EC2 Fleet request of type maintain. While the EC2
        Fleet is being modified, it is in the modifying state. To scale up your EC2 Fleet, increase its target capacity.
        The EC2 Fleet launches the additional Spot Instances according to the allocation strategy for the EC2 Fleet
        request. If the allocation strategy is lowest-price, the EC2 Fleet launches instances using the Spot Instance
        pool with the lowest price. If the allocation strategy is diversified, the EC2 Fleet distributes the instances
        across the Spot Instance pools. If the allocation strategy is capacity-optimized, EC2 Fleet launches instances
        from Spot Instance pools with optimal capacity for the number of instances that are launching. To scale down
        your EC2 Fleet, decrease its target capacity. First, the EC2 Fleet cancels any open requests that exceed the new
        target capacity. You can request that the EC2 Fleet terminate Spot Instances until the size of the fleet no
        longer exceeds the new target capacity. If the allocation strategy is lowest-price, the EC2 Fleet terminates the
        instances with the highest price per unit. If the allocation strategy is capacity-optimized, the

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_fleet(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFleetWithRawResponse:
        return self._with_raw_response


class FleetWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_fleet(
        self,
        body: ActionCreateFleetRequest | ActionCreateFleetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an EC2 Fleet that contains the configuration information for On-Demand Instances and Spot Instances.
        Instances are launched immediately if there is available capacity. A single EC2 Fleet can include multiple
        launch specifications that vary by instance type, AMI, Availability Zone, or subnet. For more information, see
        EC2 Fleet in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateFleet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateFleetRequest | ActionCreateFleetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_fleets(
        self,
        body: ActionDeleteFleetsRequest | ActionDeleteFleetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified EC2 Fleet request. After you delete an EC2 Fleet request, it launches no new instances.
        You must also specify whether a deleted EC2 Fleet request should terminate its instances. If you choose to
        terminate the instances, the EC2 Fleet request enters the deleted_terminating state. Otherwise, it enters the
        deleted_running state, and the instances continue to run until they are interrupted or you terminate them
        manually. A deleted instant fleet with running instances is not supported. When you delete an instant fleet,
        Amazon EC2 automatically terminates all its instances. For fleets with more than 1000 instances, the deletion
        request might fail. If your fleet has more than 1000 instances, first terminate most of the instances manually,
        leaving 1000 or fewer. Then delete the fleet, and the remaining instances will be terminated automatically.
        Terminating an instance is permanent and irreversible. After you terminate an instance, you can no longer
        connect to it, and it can't be recovered. All attached Amazon EBS volumes that are configured to be deleted on
        termination are also permanently deleted and can't be recovered. All data stored on instance store volumes is p

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteFleets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteFleetsRequest | ActionDeleteFleetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_fleets(
        self,
        body: ActionDescribeFleetsRequest | ActionDescribeFleetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified EC2 Fleet or all of your EC2 Fleets. If a fleet is of type instant, you must specify
        the fleet ID in the request, otherwise the fleet does not appear in the response. For more information, see
        Describe your EC2 Fleet in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeFleets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeFleetsRequest | ActionDescribeFleetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_fleet(
        self,
        body: ActionModifyFleetRequest | ActionModifyFleetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified EC2 Fleet. You can only modify an EC2 Fleet request of type maintain. While the EC2
        Fleet is being modified, it is in the modifying state. To scale up your EC2 Fleet, increase its target capacity.
        The EC2 Fleet launches the additional Spot Instances according to the allocation strategy for the EC2 Fleet
        request. If the allocation strategy is lowest-price, the EC2 Fleet launches instances using the Spot Instance
        pool with the lowest price. If the allocation strategy is diversified, the EC2 Fleet distributes the instances
        across the Spot Instance pools. If the allocation strategy is capacity-optimized, EC2 Fleet launches instances
        from Spot Instance pools with optimal capacity for the number of instances that are launching. To scale down
        your EC2 Fleet, decrease its target capacity. First, the EC2 Fleet cancels any open requests that exceed the new
        target capacity. You can request that the EC2 Fleet terminate Spot Instances until the size of the fleet no
        longer exceeds the new target capacity. If the allocation strategy is lowest-price, the EC2 Fleet terminates the
        instances with the highest price per unit. If the allocation strategy is capacity-optimized, the

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyFleet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyFleetRequest | ActionModifyFleetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncFleetWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_fleet(
        self,
        body: ActionCreateFleetRequest | ActionCreateFleetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an EC2 Fleet that contains the configuration information for On-Demand Instances and Spot Instances.
        Instances are launched immediately if there is available capacity. A single EC2 Fleet can include multiple
        launch specifications that vary by instance type, AMI, Availability Zone, or subnet. For more information, see
        EC2 Fleet in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateFleet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateFleetRequest | ActionCreateFleetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_fleets(
        self,
        body: ActionDeleteFleetsRequest | ActionDeleteFleetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified EC2 Fleet request. After you delete an EC2 Fleet request, it launches no new instances.
        You must also specify whether a deleted EC2 Fleet request should terminate its instances. If you choose to
        terminate the instances, the EC2 Fleet request enters the deleted_terminating state. Otherwise, it enters the
        deleted_running state, and the instances continue to run until they are interrupted or you terminate them
        manually. A deleted instant fleet with running instances is not supported. When you delete an instant fleet,
        Amazon EC2 automatically terminates all its instances. For fleets with more than 1000 instances, the deletion
        request might fail. If your fleet has more than 1000 instances, first terminate most of the instances manually,
        leaving 1000 or fewer. Then delete the fleet, and the remaining instances will be terminated automatically.
        Terminating an instance is permanent and irreversible. After you terminate an instance, you can no longer
        connect to it, and it can't be recovered. All attached Amazon EBS volumes that are configured to be deleted on
        termination are also permanently deleted and can't be recovered. All data stored on instance store volumes is p

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteFleets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteFleetsRequest | ActionDeleteFleetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_fleets(
        self,
        body: ActionDescribeFleetsRequest | ActionDescribeFleetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified EC2 Fleet or all of your EC2 Fleets. If a fleet is of type instant, you must specify
        the fleet ID in the request, otherwise the fleet does not appear in the response. For more information, see
        Describe your EC2 Fleet in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeFleets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeFleetsRequest | ActionDescribeFleetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_fleet(
        self,
        body: ActionModifyFleetRequest | ActionModifyFleetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified EC2 Fleet. You can only modify an EC2 Fleet request of type maintain. While the EC2
        Fleet is being modified, it is in the modifying state. To scale up your EC2 Fleet, increase its target capacity.
        The EC2 Fleet launches the additional Spot Instances according to the allocation strategy for the EC2 Fleet
        request. If the allocation strategy is lowest-price, the EC2 Fleet launches instances using the Spot Instance
        pool with the lowest price. If the allocation strategy is diversified, the EC2 Fleet distributes the instances
        across the Spot Instance pools. If the allocation strategy is capacity-optimized, EC2 Fleet launches instances
        from Spot Instance pools with optimal capacity for the number of instances that are launching. To scale down
        your EC2 Fleet, decrease its target capacity. First, the EC2 Fleet cancels any open requests that exceed the new
        target capacity. You can request that the EC2 Fleet terminate Spot Instances until the size of the fleet no
        longer exceeds the new target capacity. If the allocation strategy is lowest-price, the EC2 Fleet terminates the
        instances with the highest price per unit. If the allocation strategy is capacity-optimized, the

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyFleet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyFleetRequest | ActionModifyFleetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
