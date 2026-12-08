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
from ..models.action_cancel_capacity_reservation_request import (
    ActionCancelCapacityReservationRequest,
    ActionCancelCapacityReservationRequestDict,
)
from ..models.action_create_capacity_reservation_by_splitting_request import (
    ActionCreateCapacityReservationBySplittingRequest,
    ActionCreateCapacityReservationBySplittingRequestDict,
)
from ..models.action_create_capacity_reservation_request import (
    ActionCreateCapacityReservationRequest,
    ActionCreateCapacityReservationRequestDict,
)
from ..models.action_describe_capacity_reservations_request import (
    ActionDescribeCapacityReservationsRequest,
    ActionDescribeCapacityReservationsRequestDict,
)
from ..models.action_modify_capacity_reservation_request import (
    ActionModifyCapacityReservationRequest,
    ActionModifyCapacityReservationRequestDict,
)
from ..server.server import Server


class CapacityReservationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CapacityReservationApiWithRawResponse(client, server, auth)

    def cancel_capacity_reservation(
        self,
        body: ActionCancelCapacityReservationRequest | ActionCancelCapacityReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the specified Capacity Reservation, releases the reserved capacity, and changes the Capacity
        Reservation's state to cancelled. You can cancel a Capacity Reservation that is in the following states:
        assessing scheduled — requires a cancellation quote. Use CreateCapacityReservationCancellationQuote to generate
        a quote, then pass the quote ID with ApplyCancellationCharges set to commitment-wind-down. The cancellation
        charge depends on how close the reservation is to its start date. active and there is no commitment duration or
        the commitment duration has elapsed. active during the commitment duration — requires a cancellation quote. Use
        CreateCapacityReservationCancellationQuote to generate a quote, then pass the quote ID with
        ApplyCancellationCharges set to commitment-wind-down. The Capacity Reservation transitions to cancelling while
        charges are applied. delayed — the commitment duration is waived, so no cancellation charge applies. You can't
        modify or cancel a Capacity Block. For more information, see Capacity Blocks for ML. Instances running in the
        reserved capacity continue running until you stop them. Stopped instances that target the Capacity Reservation
        can no longer l

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_capacity_reservation(body, request_options=request_options))

    def create_capacity_reservation(
        self,
        body: ActionCreateCapacityReservationRequest | ActionCreateCapacityReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new Capacity Reservation with the specified attributes. Capacity Reservations enable you to reserve
        capacity for your Amazon EC2 instances in a specific Availability Zone for any duration. You can create a
        Capacity Reservation at any time, and you can choose when it starts. You can create a Capacity Reservation for
        immediate use or you can request a Capacity Reservation for a future date. For more information, see Reserve
        compute capacity with On-Demand Capacity Reservations in the Amazon EC2 User Guide. Your request to create a
        Capacity Reservation could fail if: Amazon EC2 does not have sufficient capacity. In this case, try again at a
        later time, try in a different Availability Zone, or request a smaller Capacity Reservation. If your workload is
        flexible across instance types and sizes, try with different instance attributes. The requested quantity exceeds
        your On-Demand Instance quota. In this case, increase your On-Demand Instance quota for the requested instance
        type and try again. For more information, see Amazon EC2 Service Quotas in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_capacity_reservation(body, request_options=request_options))

    def create_capacity_reservation_by_splitting(
        self,
        body: ActionCreateCapacityReservationBySplittingRequest | ActionCreateCapacityReservationBySplittingRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Create a new Capacity Reservation by splitting the capacity of the source Capacity Reservation. The new
        Capacity Reservation will have the same attributes as the source Capacity Reservation except for tags. The
        source Capacity Reservation must be active and owned by your Amazon Web Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_capacity_reservation_by_splitting(body, request_options=request_options)
        )

    def describe_capacity_reservations(
        self,
        body: ActionDescribeCapacityReservationsRequest | ActionDescribeCapacityReservationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your Capacity Reservations. The results describe only the Capacity Reservations in
        the Amazon Web Services Region that you're currently using.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_capacity_reservations(body, request_options=request_options))

    def modify_capacity_reservation(
        self,
        body: ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a Capacity Reservation's capacity, instance eligibility, and the conditions under which it is to be
        released. You can't modify a Capacity Reservation's instance type, EBS optimization, platform, instance store
        settings, Availability Zone, or tenancy. If you need to modify any of these attributes, we recommend that you
        cancel the Capacity Reservation, and then create a new one with the required attributes. For more information,
        see Modify an active Capacity Reservation. The allowed modifications depend on the state of the Capacity
        Reservation: assessing or scheduled state - You can modify the tags only. pending state - You can't modify the
        Capacity Reservation in any way. active state but still within the commitment duration - You can't decrease the
        instance count or set an end date that is within the commitment duration. All other modifications are allowed.
        active state with no commitment duration or elapsed commitment duration - All modifications are allowed.
        expired, cancelled, unsupported, or failed state - You can't modify the Capacity Reservation in any way. For a
        future-dated Capacity Reservation that has not yet been delivered, pushing out the start date requires a

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_capacity_reservation(body, request_options=request_options))

    @property
    def with_raw_response(self) -> CapacityReservationApiWithRawResponse:
        return self._with_raw_response


class AsyncCapacityReservationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCapacityReservationApiWithRawResponse(client, server, auth)

    async def cancel_capacity_reservation(
        self,
        body: ActionCancelCapacityReservationRequest | ActionCancelCapacityReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the specified Capacity Reservation, releases the reserved capacity, and changes the Capacity
        Reservation's state to cancelled. You can cancel a Capacity Reservation that is in the following states:
        assessing scheduled — requires a cancellation quote. Use CreateCapacityReservationCancellationQuote to generate
        a quote, then pass the quote ID with ApplyCancellationCharges set to commitment-wind-down. The cancellation
        charge depends on how close the reservation is to its start date. active and there is no commitment duration or
        the commitment duration has elapsed. active during the commitment duration — requires a cancellation quote. Use
        CreateCapacityReservationCancellationQuote to generate a quote, then pass the quote ID with
        ApplyCancellationCharges set to commitment-wind-down. The Capacity Reservation transitions to cancelling while
        charges are applied. delayed — the commitment duration is waived, so no cancellation charge applies. You can't
        modify or cancel a Capacity Block. For more information, see Capacity Blocks for ML. Instances running in the
        reserved capacity continue running until you stop them. Stopped instances that target the Capacity Reservation
        can no longer l

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.cancel_capacity_reservation(body, request_options=request_options))

    async def create_capacity_reservation(
        self,
        body: ActionCreateCapacityReservationRequest | ActionCreateCapacityReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new Capacity Reservation with the specified attributes. Capacity Reservations enable you to reserve
        capacity for your Amazon EC2 instances in a specific Availability Zone for any duration. You can create a
        Capacity Reservation at any time, and you can choose when it starts. You can create a Capacity Reservation for
        immediate use or you can request a Capacity Reservation for a future date. For more information, see Reserve
        compute capacity with On-Demand Capacity Reservations in the Amazon EC2 User Guide. Your request to create a
        Capacity Reservation could fail if: Amazon EC2 does not have sufficient capacity. In this case, try again at a
        later time, try in a different Availability Zone, or request a smaller Capacity Reservation. If your workload is
        flexible across instance types and sizes, try with different instance attributes. The requested quantity exceeds
        your On-Demand Instance quota. In this case, increase your On-Demand Instance quota for the requested instance
        type and try again. For more information, see Amazon EC2 Service Quotas in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_capacity_reservation(body, request_options=request_options))

    async def create_capacity_reservation_by_splitting(
        self,
        body: ActionCreateCapacityReservationBySplittingRequest | ActionCreateCapacityReservationBySplittingRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Create a new Capacity Reservation by splitting the capacity of the source Capacity Reservation. The new
        Capacity Reservation will have the same attributes as the source Capacity Reservation except for tags. The
        source Capacity Reservation must be active and owned by your Amazon Web Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_capacity_reservation_by_splitting(
                body, request_options=request_options
            ),
        )

    async def describe_capacity_reservations(
        self,
        body: ActionDescribeCapacityReservationsRequest | ActionDescribeCapacityReservationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your Capacity Reservations. The results describe only the Capacity Reservations in
        the Amazon Web Services Region that you're currently using.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_capacity_reservations(body, request_options=request_options)
        )

    async def modify_capacity_reservation(
        self,
        body: ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a Capacity Reservation's capacity, instance eligibility, and the conditions under which it is to be
        released. You can't modify a Capacity Reservation's instance type, EBS optimization, platform, instance store
        settings, Availability Zone, or tenancy. If you need to modify any of these attributes, we recommend that you
        cancel the Capacity Reservation, and then create a new one with the required attributes. For more information,
        see Modify an active Capacity Reservation. The allowed modifications depend on the state of the Capacity
        Reservation: assessing or scheduled state - You can modify the tags only. pending state - You can't modify the
        Capacity Reservation in any way. active state but still within the commitment duration - You can't decrease the
        instance count or set an end date that is within the commitment duration. All other modifications are allowed.
        active state with no commitment duration or elapsed commitment duration - All modifications are allowed.
        expired, cancelled, unsupported, or failed state - You can't modify the Capacity Reservation in any way. For a
        future-dated Capacity Reservation that has not yet been delivered, pushing out the start date requires a

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_capacity_reservation(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCapacityReservationApiWithRawResponse:
        return self._with_raw_response


class CapacityReservationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_capacity_reservation(
        self,
        body: ActionCancelCapacityReservationRequest | ActionCancelCapacityReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Cancels the specified Capacity Reservation, releases the reserved capacity, and changes the Capacity
        Reservation's state to cancelled. You can cancel a Capacity Reservation that is in the following states:
        assessing scheduled — requires a cancellation quote. Use CreateCapacityReservationCancellationQuote to generate
        a quote, then pass the quote ID with ApplyCancellationCharges set to commitment-wind-down. The cancellation
        charge depends on how close the reservation is to its start date. active and there is no commitment duration or
        the commitment duration has elapsed. active during the commitment duration — requires a cancellation quote. Use
        CreateCapacityReservationCancellationQuote to generate a quote, then pass the quote ID with
        ApplyCancellationCharges set to commitment-wind-down. The Capacity Reservation transitions to cancelling while
        charges are applied. delayed — the commitment duration is waived, so no cancellation charge applies. You can't
        modify or cancel a Capacity Block. For more information, see Capacity Blocks for ML. Instances running in the
        reserved capacity continue running until you stop them. Stopped instances that target the Capacity Reservation
        can no longer l

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelCapacityReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCancelCapacityReservationRequest | ActionCancelCapacityReservationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_capacity_reservation(
        self,
        body: ActionCreateCapacityReservationRequest | ActionCreateCapacityReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a new Capacity Reservation with the specified attributes. Capacity Reservations enable you to reserve
        capacity for your Amazon EC2 instances in a specific Availability Zone for any duration. You can create a
        Capacity Reservation at any time, and you can choose when it starts. You can create a Capacity Reservation for
        immediate use or you can request a Capacity Reservation for a future date. For more information, see Reserve
        compute capacity with On-Demand Capacity Reservations in the Amazon EC2 User Guide. Your request to create a
        Capacity Reservation could fail if: Amazon EC2 does not have sufficient capacity. In this case, try again at a
        later time, try in a different Availability Zone, or request a smaller Capacity Reservation. If your workload is
        flexible across instance types and sizes, try with different instance attributes. The requested quantity exceeds
        your On-Demand Instance quota. In this case, increase your On-Demand Instance quota for the requested instance
        type and try again. For more information, see Amazon EC2 Service Quotas in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCapacityReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCapacityReservationRequest | ActionCreateCapacityReservationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_capacity_reservation_by_splitting(
        self,
        body: ActionCreateCapacityReservationBySplittingRequest | ActionCreateCapacityReservationBySplittingRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create a new Capacity Reservation by splitting the capacity of the source Capacity Reservation. The new
        Capacity Reservation will have the same attributes as the source Capacity Reservation except for tags. The
        source Capacity Reservation must be active and owned by your Amazon Web Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCapacityReservationBySplitting"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateCapacityReservationBySplittingRequest
                        | ActionCreateCapacityReservationBySplittingRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_capacity_reservations(
        self,
        body: ActionDescribeCapacityReservationsRequest | ActionDescribeCapacityReservationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your Capacity Reservations. The results describe only the Capacity Reservations in
        the Amazon Web Services Region that you're currently using.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCapacityReservations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCapacityReservationsRequest | ActionDescribeCapacityReservationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_capacity_reservation(
        self,
        body: ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a Capacity Reservation's capacity, instance eligibility, and the conditions under which it is to be
        released. You can't modify a Capacity Reservation's instance type, EBS optimization, platform, instance store
        settings, Availability Zone, or tenancy. If you need to modify any of these attributes, we recommend that you
        cancel the Capacity Reservation, and then create a new one with the required attributes. For more information,
        see Modify an active Capacity Reservation. The allowed modifications depend on the state of the Capacity
        Reservation: assessing or scheduled state - You can modify the tags only. pending state - You can't modify the
        Capacity Reservation in any way. active state but still within the commitment duration - You can't decrease the
        instance count or set an end date that is within the commitment duration. All other modifications are allowed.
        active state with no commitment duration or elapsed commitment duration - All modifications are allowed.
        expired, cancelled, unsupported, or failed state - You can't modify the Capacity Reservation in any way. For a
        future-dated Capacity Reservation that has not yet been delivered, pushing out the start date requires a

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyCapacityReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncCapacityReservationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_capacity_reservation(
        self,
        body: ActionCancelCapacityReservationRequest | ActionCancelCapacityReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Cancels the specified Capacity Reservation, releases the reserved capacity, and changes the Capacity
        Reservation's state to cancelled. You can cancel a Capacity Reservation that is in the following states:
        assessing scheduled — requires a cancellation quote. Use CreateCapacityReservationCancellationQuote to generate
        a quote, then pass the quote ID with ApplyCancellationCharges set to commitment-wind-down. The cancellation
        charge depends on how close the reservation is to its start date. active and there is no commitment duration or
        the commitment duration has elapsed. active during the commitment duration — requires a cancellation quote. Use
        CreateCapacityReservationCancellationQuote to generate a quote, then pass the quote ID with
        ApplyCancellationCharges set to commitment-wind-down. The Capacity Reservation transitions to cancelling while
        charges are applied. delayed — the commitment duration is waived, so no cancellation charge applies. You can't
        modify or cancel a Capacity Block. For more information, see Capacity Blocks for ML. Instances running in the
        reserved capacity continue running until you stop them. Stopped instances that target the Capacity Reservation
        can no longer l

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelCapacityReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCancelCapacityReservationRequest | ActionCancelCapacityReservationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_capacity_reservation(
        self,
        body: ActionCreateCapacityReservationRequest | ActionCreateCapacityReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a new Capacity Reservation with the specified attributes. Capacity Reservations enable you to reserve
        capacity for your Amazon EC2 instances in a specific Availability Zone for any duration. You can create a
        Capacity Reservation at any time, and you can choose when it starts. You can create a Capacity Reservation for
        immediate use or you can request a Capacity Reservation for a future date. For more information, see Reserve
        compute capacity with On-Demand Capacity Reservations in the Amazon EC2 User Guide. Your request to create a
        Capacity Reservation could fail if: Amazon EC2 does not have sufficient capacity. In this case, try again at a
        later time, try in a different Availability Zone, or request a smaller Capacity Reservation. If your workload is
        flexible across instance types and sizes, try with different instance attributes. The requested quantity exceeds
        your On-Demand Instance quota. In this case, increase your On-Demand Instance quota for the requested instance
        type and try again. For more information, see Amazon EC2 Service Quotas in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCapacityReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCapacityReservationRequest | ActionCreateCapacityReservationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_capacity_reservation_by_splitting(
        self,
        body: ActionCreateCapacityReservationBySplittingRequest | ActionCreateCapacityReservationBySplittingRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create a new Capacity Reservation by splitting the capacity of the source Capacity Reservation. The new
        Capacity Reservation will have the same attributes as the source Capacity Reservation except for tags. The
        source Capacity Reservation must be active and owned by your Amazon Web Services account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCapacityReservationBySplitting"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateCapacityReservationBySplittingRequest
                        | ActionCreateCapacityReservationBySplittingRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_capacity_reservations(
        self,
        body: ActionDescribeCapacityReservationsRequest | ActionDescribeCapacityReservationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your Capacity Reservations. The results describe only the Capacity Reservations in
        the Amazon Web Services Region that you're currently using.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCapacityReservations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCapacityReservationsRequest | ActionDescribeCapacityReservationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_capacity_reservation(
        self,
        body: ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a Capacity Reservation's capacity, instance eligibility, and the conditions under which it is to be
        released. You can't modify a Capacity Reservation's instance type, EBS optimization, platform, instance store
        settings, Availability Zone, or tenancy. If you need to modify any of these attributes, we recommend that you
        cancel the Capacity Reservation, and then create a new one with the required attributes. For more information,
        see Modify an active Capacity Reservation. The allowed modifications depend on the state of the Capacity
        Reservation: assessing or scheduled state - You can modify the tags only. pending state - You can't modify the
        Capacity Reservation in any way. active state but still within the commitment duration - You can't decrease the
        instance count or set an end date that is within the commitment duration. All other modifications are allowed.
        active state with no commitment duration or elapsed commitment duration - All modifications are allowed.
        expired, cancelled, unsupported, or failed state - You can't modify the Capacity Reservation in any way. For a
        future-dated Capacity Reservation that has not yet been delivered, pushing out the start date requires a

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyCapacityReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
