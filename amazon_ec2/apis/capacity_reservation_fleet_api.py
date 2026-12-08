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
from ..models.action_cancel_capacity_reservation_fleets_request import (
    ActionCancelCapacityReservationFleetsRequest,
    ActionCancelCapacityReservationFleetsRequestDict,
)
from ..models.action_create_capacity_reservation_fleet_request import (
    ActionCreateCapacityReservationFleetRequest,
    ActionCreateCapacityReservationFleetRequestDict,
)
from ..models.action_describe_capacity_reservation_fleets_request import (
    ActionDescribeCapacityReservationFleetsRequest,
    ActionDescribeCapacityReservationFleetsRequestDict,
)
from ..models.action_modify_capacity_reservation_fleet_request import (
    ActionModifyCapacityReservationFleetRequest,
    ActionModifyCapacityReservationFleetRequestDict,
)
from ..server.server import Server


class CapacityReservationFleetApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CapacityReservationFleetApiWithRawResponse(client, server, auth)

    def cancel_capacity_reservation_fleets(
        self,
        body: ActionCancelCapacityReservationFleetsRequest | ActionCancelCapacityReservationFleetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels one or more Capacity Reservation Fleets. When you cancel a Capacity Reservation Fleet, the following
        happens: The Capacity Reservation Fleet's status changes to cancelled. The individual Capacity Reservations in
        the Fleet are cancelled. Instances running in the Capacity Reservations at the time of cancelling the Fleet
        continue to run in shared capacity. The Fleet stops creating new Capacity Reservations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_capacity_reservation_fleets(body, request_options=request_options))

    def create_capacity_reservation_fleet(
        self,
        body: ActionCreateCapacityReservationFleetRequest | ActionCreateCapacityReservationFleetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Capacity Reservation Fleet. For more information, see Create a Capacity Reservation Fleet in the
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_capacity_reservation_fleet(body, request_options=request_options))

    def describe_capacity_reservation_fleets(
        self,
        body: ActionDescribeCapacityReservationFleetsRequest | ActionDescribeCapacityReservationFleetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Capacity Reservation Fleets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_capacity_reservation_fleets(body, request_options=request_options)
        )

    def modify_capacity_reservation_fleet(
        self,
        body: ActionModifyCapacityReservationFleetRequest | ActionModifyCapacityReservationFleetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a Capacity Reservation Fleet. When you modify the total target capacity of a Capacity Reservation
        Fleet, the Fleet automatically creates new Capacity Reservations, or modifies or cancels existing Capacity
        Reservations in the Fleet to meet the new total target capacity. When you modify the end date for the Fleet, the
        end dates for all of the individual Capacity Reservations in the Fleet are updated accordingly.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_capacity_reservation_fleet(body, request_options=request_options))

    @property
    def with_raw_response(self) -> CapacityReservationFleetApiWithRawResponse:
        return self._with_raw_response


class AsyncCapacityReservationFleetApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCapacityReservationFleetApiWithRawResponse(client, server, auth)

    async def cancel_capacity_reservation_fleets(
        self,
        body: ActionCancelCapacityReservationFleetsRequest | ActionCancelCapacityReservationFleetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels one or more Capacity Reservation Fleets. When you cancel a Capacity Reservation Fleet, the following
        happens: The Capacity Reservation Fleet's status changes to cancelled. The individual Capacity Reservations in
        the Fleet are cancelled. Instances running in the Capacity Reservations at the time of cancelling the Fleet
        continue to run in shared capacity. The Fleet stops creating new Capacity Reservations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_capacity_reservation_fleets(body, request_options=request_options)
        )

    async def create_capacity_reservation_fleet(
        self,
        body: ActionCreateCapacityReservationFleetRequest | ActionCreateCapacityReservationFleetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Capacity Reservation Fleet. For more information, see Create a Capacity Reservation Fleet in the
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_capacity_reservation_fleet(body, request_options=request_options)
        )

    async def describe_capacity_reservation_fleets(
        self,
        body: ActionDescribeCapacityReservationFleetsRequest | ActionDescribeCapacityReservationFleetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Capacity Reservation Fleets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_capacity_reservation_fleets(body, request_options=request_options)
        )

    async def modify_capacity_reservation_fleet(
        self,
        body: ActionModifyCapacityReservationFleetRequest | ActionModifyCapacityReservationFleetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a Capacity Reservation Fleet. When you modify the total target capacity of a Capacity Reservation
        Fleet, the Fleet automatically creates new Capacity Reservations, or modifies or cancels existing Capacity
        Reservations in the Fleet to meet the new total target capacity. When you modify the end date for the Fleet, the
        end dates for all of the individual Capacity Reservations in the Fleet are updated accordingly.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_capacity_reservation_fleet(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCapacityReservationFleetApiWithRawResponse:
        return self._with_raw_response


class CapacityReservationFleetApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_capacity_reservation_fleets(
        self,
        body: ActionCancelCapacityReservationFleetsRequest | ActionCancelCapacityReservationFleetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Cancels one or more Capacity Reservation Fleets. When you cancel a Capacity Reservation Fleet, the following
        happens: The Capacity Reservation Fleet's status changes to cancelled. The individual Capacity Reservations in
        the Fleet are cancelled. Instances running in the Capacity Reservations at the time of cancelling the Fleet
        continue to run in shared capacity. The Fleet stops creating new Capacity Reservations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelCapacityReservationFleets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCancelCapacityReservationFleetsRequest | ActionCancelCapacityReservationFleetsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_capacity_reservation_fleet(
        self,
        body: ActionCreateCapacityReservationFleetRequest | ActionCreateCapacityReservationFleetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Capacity Reservation Fleet. For more information, see Create a Capacity Reservation Fleet in the
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCapacityReservationFleet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCapacityReservationFleetRequest | ActionCreateCapacityReservationFleetRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_capacity_reservation_fleets(
        self,
        body: ActionDescribeCapacityReservationFleetsRequest | ActionDescribeCapacityReservationFleetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Capacity Reservation Fleets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCapacityReservationFleets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeCapacityReservationFleetsRequest | ActionDescribeCapacityReservationFleetsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_capacity_reservation_fleet(
        self,
        body: ActionModifyCapacityReservationFleetRequest | ActionModifyCapacityReservationFleetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a Capacity Reservation Fleet. When you modify the total target capacity of a Capacity Reservation
        Fleet, the Fleet automatically creates new Capacity Reservations, or modifies or cancels existing Capacity
        Reservations in the Fleet to meet the new total target capacity. When you modify the end date for the Fleet, the
        end dates for all of the individual Capacity Reservations in the Fleet are updated accordingly.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyCapacityReservationFleet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyCapacityReservationFleetRequest | ActionModifyCapacityReservationFleetRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncCapacityReservationFleetApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_capacity_reservation_fleets(
        self,
        body: ActionCancelCapacityReservationFleetsRequest | ActionCancelCapacityReservationFleetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Cancels one or more Capacity Reservation Fleets. When you cancel a Capacity Reservation Fleet, the following
        happens: The Capacity Reservation Fleet's status changes to cancelled. The individual Capacity Reservations in
        the Fleet are cancelled. Instances running in the Capacity Reservations at the time of cancelling the Fleet
        continue to run in shared capacity. The Fleet stops creating new Capacity Reservations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelCapacityReservationFleets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCancelCapacityReservationFleetsRequest | ActionCancelCapacityReservationFleetsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_capacity_reservation_fleet(
        self,
        body: ActionCreateCapacityReservationFleetRequest | ActionCreateCapacityReservationFleetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Capacity Reservation Fleet. For more information, see Create a Capacity Reservation Fleet in the
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCapacityReservationFleet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCapacityReservationFleetRequest | ActionCreateCapacityReservationFleetRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_capacity_reservation_fleets(
        self,
        body: ActionDescribeCapacityReservationFleetsRequest | ActionDescribeCapacityReservationFleetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Capacity Reservation Fleets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCapacityReservationFleets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeCapacityReservationFleetsRequest | ActionDescribeCapacityReservationFleetsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_capacity_reservation_fleet(
        self,
        body: ActionModifyCapacityReservationFleetRequest | ActionModifyCapacityReservationFleetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a Capacity Reservation Fleet. When you modify the total target capacity of a Capacity Reservation
        Fleet, the Fleet automatically creates new Capacity Reservations, or modifies or cancels existing Capacity
        Reservations in the Fleet to meet the new total target capacity. When you modify the end date for the Fleet, the
        end dates for all of the individual Capacity Reservations in the Fleet are updated accordingly.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyCapacityReservationFleet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyCapacityReservationFleetRequest | ActionModifyCapacityReservationFleetRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
