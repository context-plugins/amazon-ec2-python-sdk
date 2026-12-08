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
from ..models.action_cancel_spot_fleet_requests_request import (
    ActionCancelSpotFleetRequestsRequest,
    ActionCancelSpotFleetRequestsRequestDict,
)
from ..models.action_describe_spot_fleet_requests_request import (
    ActionDescribeSpotFleetRequestsRequest,
    ActionDescribeSpotFleetRequestsRequestDict,
)
from ..models.action_modify_spot_fleet_request_request import (
    ActionModifySpotFleetRequestRequest,
    ActionModifySpotFleetRequestRequestDict,
)
from ..server.server import Server


class SpotFleetRequest:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SpotFleetRequestWithRawResponse(client, server, auth)

    def cancel_spot_fleet_requests(
        self,
        body: ActionCancelSpotFleetRequestsRequest | ActionCancelSpotFleetRequestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the specified Spot Fleet requests. After you cancel a Spot Fleet request, the Spot Fleet launches no
        new instances. You must also specify whether a canceled Spot Fleet request should terminate its instances. If
        you choose to terminate the instances, the Spot Fleet request enters the cancelled_terminating state. Otherwise,
        the Spot Fleet request enters the cancelled_running state and the instances continue to run until they are
        interrupted or you terminate them manually. Terminating an instance is permanent and irreversible. After you
        terminate an instance, you can no longer connect to it, and it can't be recovered. All attached Amazon EBS
        volumes that are configured to be deleted on termination are also permanently deleted and can't be recovered.
        All data stored on instance store volumes is permanently lost. For more information, see How instance
        termination works. Before you terminate an instance, ensure that you have backed up all data that you need to
        retain after the termination to persistent storage. Restrictions You can delete up to 100 fleets in a single
        request. If you exceed the specified number, no fleets are deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_spot_fleet_requests(body, request_options=request_options))

    def describe_spot_fleet_requests(
        self,
        body: ActionDescribeSpotFleetRequestsRequest | ActionDescribeSpotFleetRequestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your Spot Fleet requests. Spot Fleet requests are deleted 48 hours after they are canceled and
        their instances are terminated.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_spot_fleet_requests(body, request_options=request_options))

    def modify_spot_fleet_request(
        self,
        body: ActionModifySpotFleetRequestRequest | ActionModifySpotFleetRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified Spot Fleet request. You can only modify a Spot Fleet request of type maintain. While
        the Spot Fleet request is being modified, it is in the modifying state. To scale up your Spot Fleet, increase
        its target capacity. The Spot Fleet launches the additional Spot Instances according to the allocation strategy
        for the Spot Fleet request. If the allocation strategy is lowestPrice, the Spot Fleet launches instances using
        the Spot Instance pool with the lowest price. If the allocation strategy is diversified, the Spot Fleet
        distributes the instances across the Spot Instance pools. If the allocation strategy is capacityOptimized, Spot
        Fleet launches instances from Spot Instance pools with optimal capacity for the number of instances that are
        launching. To scale down your Spot Fleet, decrease its target capacity. First, the Spot Fleet cancels any open
        requests that exceed the new target capacity. You can request that the Spot Fleet terminate Spot Instances until
        the size of the fleet no longer exceeds the new target capacity. If the allocation strategy is lowestPrice, the
        Spot Fleet terminates the instances with the highest price per unit. If the allocation strategy is

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_spot_fleet_request(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SpotFleetRequestWithRawResponse:
        return self._with_raw_response


class AsyncSpotFleetRequest:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSpotFleetRequestWithRawResponse(client, server, auth)

    async def cancel_spot_fleet_requests(
        self,
        body: ActionCancelSpotFleetRequestsRequest | ActionCancelSpotFleetRequestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the specified Spot Fleet requests. After you cancel a Spot Fleet request, the Spot Fleet launches no
        new instances. You must also specify whether a canceled Spot Fleet request should terminate its instances. If
        you choose to terminate the instances, the Spot Fleet request enters the cancelled_terminating state. Otherwise,
        the Spot Fleet request enters the cancelled_running state and the instances continue to run until they are
        interrupted or you terminate them manually. Terminating an instance is permanent and irreversible. After you
        terminate an instance, you can no longer connect to it, and it can't be recovered. All attached Amazon EBS
        volumes that are configured to be deleted on termination are also permanently deleted and can't be recovered.
        All data stored on instance store volumes is permanently lost. For more information, see How instance
        termination works. Before you terminate an instance, ensure that you have backed up all data that you need to
        retain after the termination to persistent storage. Restrictions You can delete up to 100 fleets in a single
        request. If you exceed the specified number, no fleets are deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.cancel_spot_fleet_requests(body, request_options=request_options))

    async def describe_spot_fleet_requests(
        self,
        body: ActionDescribeSpotFleetRequestsRequest | ActionDescribeSpotFleetRequestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your Spot Fleet requests. Spot Fleet requests are deleted 48 hours after they are canceled and
        their instances are terminated.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_spot_fleet_requests(body, request_options=request_options))

    async def modify_spot_fleet_request(
        self,
        body: ActionModifySpotFleetRequestRequest | ActionModifySpotFleetRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified Spot Fleet request. You can only modify a Spot Fleet request of type maintain. While
        the Spot Fleet request is being modified, it is in the modifying state. To scale up your Spot Fleet, increase
        its target capacity. The Spot Fleet launches the additional Spot Instances according to the allocation strategy
        for the Spot Fleet request. If the allocation strategy is lowestPrice, the Spot Fleet launches instances using
        the Spot Instance pool with the lowest price. If the allocation strategy is diversified, the Spot Fleet
        distributes the instances across the Spot Instance pools. If the allocation strategy is capacityOptimized, Spot
        Fleet launches instances from Spot Instance pools with optimal capacity for the number of instances that are
        launching. To scale down your Spot Fleet, decrease its target capacity. First, the Spot Fleet cancels any open
        requests that exceed the new target capacity. You can request that the Spot Fleet terminate Spot Instances until
        the size of the fleet no longer exceeds the new target capacity. If the allocation strategy is lowestPrice, the
        Spot Fleet terminates the instances with the highest price per unit. If the allocation strategy is

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_spot_fleet_request(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSpotFleetRequestWithRawResponse:
        return self._with_raw_response


class SpotFleetRequestWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_spot_fleet_requests(
        self,
        body: ActionCancelSpotFleetRequestsRequest | ActionCancelSpotFleetRequestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Cancels the specified Spot Fleet requests. After you cancel a Spot Fleet request, the Spot Fleet launches no
        new instances. You must also specify whether a canceled Spot Fleet request should terminate its instances. If
        you choose to terminate the instances, the Spot Fleet request enters the cancelled_terminating state. Otherwise,
        the Spot Fleet request enters the cancelled_running state and the instances continue to run until they are
        interrupted or you terminate them manually. Terminating an instance is permanent and irreversible. After you
        terminate an instance, you can no longer connect to it, and it can't be recovered. All attached Amazon EBS
        volumes that are configured to be deleted on termination are also permanently deleted and can't be recovered.
        All data stored on instance store volumes is permanently lost. For more information, see How instance
        termination works. Before you terminate an instance, ensure that you have backed up all data that you need to
        retain after the termination to persistent storage. Restrictions You can delete up to 100 fleets in a single
        request. If you exceed the specified number, no fleets are deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelSpotFleetRequests"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCancelSpotFleetRequestsRequest | ActionCancelSpotFleetRequestsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_spot_fleet_requests(
        self,
        body: ActionDescribeSpotFleetRequestsRequest | ActionDescribeSpotFleetRequestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your Spot Fleet requests. Spot Fleet requests are deleted 48 hours after they are canceled and
        their instances are terminated.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSpotFleetRequests"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSpotFleetRequestsRequest | ActionDescribeSpotFleetRequestsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_spot_fleet_request(
        self,
        body: ActionModifySpotFleetRequestRequest | ActionModifySpotFleetRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified Spot Fleet request. You can only modify a Spot Fleet request of type maintain. While
        the Spot Fleet request is being modified, it is in the modifying state. To scale up your Spot Fleet, increase
        its target capacity. The Spot Fleet launches the additional Spot Instances according to the allocation strategy
        for the Spot Fleet request. If the allocation strategy is lowestPrice, the Spot Fleet launches instances using
        the Spot Instance pool with the lowest price. If the allocation strategy is diversified, the Spot Fleet
        distributes the instances across the Spot Instance pools. If the allocation strategy is capacityOptimized, Spot
        Fleet launches instances from Spot Instance pools with optimal capacity for the number of instances that are
        launching. To scale down your Spot Fleet, decrease its target capacity. First, the Spot Fleet cancels any open
        requests that exceed the new target capacity. You can request that the Spot Fleet terminate Spot Instances until
        the size of the fleet no longer exceeds the new target capacity. If the allocation strategy is lowestPrice, the
        Spot Fleet terminates the instances with the highest price per unit. If the allocation strategy is

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifySpotFleetRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifySpotFleetRequestRequest | ActionModifySpotFleetRequestRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncSpotFleetRequestWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_spot_fleet_requests(
        self,
        body: ActionCancelSpotFleetRequestsRequest | ActionCancelSpotFleetRequestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Cancels the specified Spot Fleet requests. After you cancel a Spot Fleet request, the Spot Fleet launches no
        new instances. You must also specify whether a canceled Spot Fleet request should terminate its instances. If
        you choose to terminate the instances, the Spot Fleet request enters the cancelled_terminating state. Otherwise,
        the Spot Fleet request enters the cancelled_running state and the instances continue to run until they are
        interrupted or you terminate them manually. Terminating an instance is permanent and irreversible. After you
        terminate an instance, you can no longer connect to it, and it can't be recovered. All attached Amazon EBS
        volumes that are configured to be deleted on termination are also permanently deleted and can't be recovered.
        All data stored on instance store volumes is permanently lost. For more information, see How instance
        termination works. Before you terminate an instance, ensure that you have backed up all data that you need to
        retain after the termination to persistent storage. Restrictions You can delete up to 100 fleets in a single
        request. If you exceed the specified number, no fleets are deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelSpotFleetRequests"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCancelSpotFleetRequestsRequest | ActionCancelSpotFleetRequestsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_spot_fleet_requests(
        self,
        body: ActionDescribeSpotFleetRequestsRequest | ActionDescribeSpotFleetRequestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your Spot Fleet requests. Spot Fleet requests are deleted 48 hours after they are canceled and
        their instances are terminated.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSpotFleetRequests"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSpotFleetRequestsRequest | ActionDescribeSpotFleetRequestsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_spot_fleet_request(
        self,
        body: ActionModifySpotFleetRequestRequest | ActionModifySpotFleetRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified Spot Fleet request. You can only modify a Spot Fleet request of type maintain. While
        the Spot Fleet request is being modified, it is in the modifying state. To scale up your Spot Fleet, increase
        its target capacity. The Spot Fleet launches the additional Spot Instances according to the allocation strategy
        for the Spot Fleet request. If the allocation strategy is lowestPrice, the Spot Fleet launches instances using
        the Spot Instance pool with the lowest price. If the allocation strategy is diversified, the Spot Fleet
        distributes the instances across the Spot Instance pools. If the allocation strategy is capacityOptimized, Spot
        Fleet launches instances from Spot Instance pools with optimal capacity for the number of instances that are
        launching. To scale down your Spot Fleet, decrease its target capacity. First, the Spot Fleet cancels any open
        requests that exceed the new target capacity. You can request that the Spot Fleet terminate Spot Instances until
        the size of the fleet no longer exceeds the new target capacity. If the allocation strategy is lowestPrice, the
        Spot Fleet terminates the instances with the highest price per unit. If the allocation strategy is

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifySpotFleetRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifySpotFleetRequestRequest | ActionModifySpotFleetRequestRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
