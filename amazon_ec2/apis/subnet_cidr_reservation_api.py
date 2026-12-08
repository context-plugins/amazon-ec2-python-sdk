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
from ..models.action_create_subnet_cidr_reservation_request import (
    ActionCreateSubnetCidrReservationRequest,
    ActionCreateSubnetCidrReservationRequestDict,
)
from ..models.action_delete_subnet_cidr_reservation_request import (
    ActionDeleteSubnetCidrReservationRequest,
    ActionDeleteSubnetCidrReservationRequestDict,
)
from ..models.action_get_subnet_cidr_reservations_request import (
    ActionGetSubnetCidrReservationsRequest,
    ActionGetSubnetCidrReservationsRequestDict,
)
from ..server.server import Server


class SubnetCidrReservationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SubnetCidrReservationApiWithRawResponse(client, server, auth)

    def create_subnet_cidr_reservation(
        self,
        body: ActionCreateSubnetCidrReservationRequest | ActionCreateSubnetCidrReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a subnet CIDR reservation. For more information, see Subnet CIDR reservations in the Amazon VPC User
        Guide and Manage prefixes for your network interfaces in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_subnet_cidr_reservation(body, request_options=request_options))

    def delete_subnet_cidr_reservation(
        self,
        body: ActionDeleteSubnetCidrReservationRequest | ActionDeleteSubnetCidrReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a subnet CIDR reservation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_subnet_cidr_reservation(body, request_options=request_options))

    def get_subnet_cidr_reservations(
        self,
        body: ActionGetSubnetCidrReservationsRequest | ActionGetSubnetCidrReservationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the subnet CIDR reservations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_subnet_cidr_reservations(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SubnetCidrReservationApiWithRawResponse:
        return self._with_raw_response


class AsyncSubnetCidrReservationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSubnetCidrReservationApiWithRawResponse(client, server, auth)

    async def create_subnet_cidr_reservation(
        self,
        body: ActionCreateSubnetCidrReservationRequest | ActionCreateSubnetCidrReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a subnet CIDR reservation. For more information, see Subnet CIDR reservations in the Amazon VPC User
        Guide and Manage prefixes for your network interfaces in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_subnet_cidr_reservation(body, request_options=request_options)
        )

    async def delete_subnet_cidr_reservation(
        self,
        body: ActionDeleteSubnetCidrReservationRequest | ActionDeleteSubnetCidrReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a subnet CIDR reservation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_subnet_cidr_reservation(body, request_options=request_options)
        )

    async def get_subnet_cidr_reservations(
        self,
        body: ActionGetSubnetCidrReservationsRequest | ActionGetSubnetCidrReservationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the subnet CIDR reservations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_subnet_cidr_reservations(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSubnetCidrReservationApiWithRawResponse:
        return self._with_raw_response


class SubnetCidrReservationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_subnet_cidr_reservation(
        self,
        body: ActionCreateSubnetCidrReservationRequest | ActionCreateSubnetCidrReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a subnet CIDR reservation. For more information, see Subnet CIDR reservations in the Amazon VPC User
        Guide and Manage prefixes for your network interfaces in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSubnetCidrReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateSubnetCidrReservationRequest | ActionCreateSubnetCidrReservationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_subnet_cidr_reservation(
        self,
        body: ActionDeleteSubnetCidrReservationRequest | ActionDeleteSubnetCidrReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a subnet CIDR reservation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSubnetCidrReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteSubnetCidrReservationRequest | ActionDeleteSubnetCidrReservationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_subnet_cidr_reservations(
        self,
        body: ActionGetSubnetCidrReservationsRequest | ActionGetSubnetCidrReservationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets information about the subnet CIDR reservations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetSubnetCidrReservations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetSubnetCidrReservationsRequest | ActionGetSubnetCidrReservationsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncSubnetCidrReservationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_subnet_cidr_reservation(
        self,
        body: ActionCreateSubnetCidrReservationRequest | ActionCreateSubnetCidrReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a subnet CIDR reservation. For more information, see Subnet CIDR reservations in the Amazon VPC User
        Guide and Manage prefixes for your network interfaces in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSubnetCidrReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateSubnetCidrReservationRequest | ActionCreateSubnetCidrReservationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_subnet_cidr_reservation(
        self,
        body: ActionDeleteSubnetCidrReservationRequest | ActionDeleteSubnetCidrReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a subnet CIDR reservation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSubnetCidrReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteSubnetCidrReservationRequest | ActionDeleteSubnetCidrReservationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_subnet_cidr_reservations(
        self,
        body: ActionGetSubnetCidrReservationsRequest | ActionGetSubnetCidrReservationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets information about the subnet CIDR reservations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetSubnetCidrReservations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetSubnetCidrReservationsRequest | ActionGetSubnetCidrReservationsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
