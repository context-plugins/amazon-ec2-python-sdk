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
from ..models.action_cancel_reserved_instances_listing_request import (
    ActionCancelReservedInstancesListingRequest,
    ActionCancelReservedInstancesListingRequestDict,
)
from ..models.action_create_reserved_instances_listing_request import (
    ActionCreateReservedInstancesListingRequest,
    ActionCreateReservedInstancesListingRequestDict,
)
from ..models.action_describe_reserved_instances_listings_request import (
    ActionDescribeReservedInstancesListingsRequest,
    ActionDescribeReservedInstancesListingsRequestDict,
)
from ..server.server import Server


class ReservedInstancesListingApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReservedInstancesListingApiWithRawResponse(client, server, auth)

    def cancel_reserved_instances_listing(
        self,
        body: ActionCancelReservedInstancesListingRequest | ActionCancelReservedInstancesListingRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the specified Reserved Instance listing in the Reserved Instance Marketplace. For more information,
        see Sell in the Reserved Instance Marketplace in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_reserved_instances_listing(body, request_options=request_options))

    def create_reserved_instances_listing(
        self,
        body: ActionCreateReservedInstancesListingRequest | ActionCreateReservedInstancesListingRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a listing for Amazon EC2 Standard Reserved Instances to be sold in the Reserved Instance Marketplace.
        You can submit one Standard Reserved Instance listing at a time. To get a list of your Standard Reserved
        Instances, you can use the DescribeReservedInstances operation. Only Standard Reserved Instances can be sold in
        the Reserved Instance Marketplace. Convertible Reserved Instances cannot be sold. The Reserved Instance
        Marketplace matches sellers who want to resell Standard Reserved Instance capacity that they no longer need with
        buyers who want to purchase additional capacity. Reserved Instances bought and sold through the Reserved
        Instance Marketplace work like any other Reserved Instances. To sell your Standard Reserved Instances, you must
        first register as a seller in the Reserved Instance Marketplace. After completing the registration process, you
        can create a Reserved Instance Marketplace listing of some or all of your Standard Reserved Instances, and
        specify the upfront price to receive for them. Your Standard Reserved Instance listings then become available
        for purchase. To view the details of your Standard Reserved Instance listing, you can use the DescribeReserved

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_reserved_instances_listing(body, request_options=request_options))

    def describe_reserved_instances_listings(
        self,
        body: ActionDescribeReservedInstancesListingsRequest | ActionDescribeReservedInstancesListingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your account's Reserved Instance listings in the Reserved Instance Marketplace. The Reserved
        Instance Marketplace matches sellers who want to resell Reserved Instance capacity that they no longer need with
        buyers who want to purchase additional capacity. Reserved Instances bought and sold through the Reserved
        Instance Marketplace work like any other Reserved Instances. As a seller, you choose to list some or all of your
        Reserved Instances, and you specify the upfront price to receive for them. Your Reserved Instances are then
        listed in the Reserved Instance Marketplace and are available for purchase. As a buyer, you specify the
        configuration of the Reserved Instance to purchase, and the Marketplace matches what you're searching for with
        what's available. The Marketplace first sells the lowest priced Reserved Instances to you, and continues to sell
        available Reserved Instance listings to you until your demand is met. You are charged based on the total price
        of all of the listings that you purchase. For more information, see Sell in the Reserved Instance Marketplace in
        the Amazon EC2 User Guide. The order of the elements in the response, including those within nested struct

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_reserved_instances_listings(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ReservedInstancesListingApiWithRawResponse:
        return self._with_raw_response


class AsyncReservedInstancesListingApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReservedInstancesListingApiWithRawResponse(client, server, auth)

    async def cancel_reserved_instances_listing(
        self,
        body: ActionCancelReservedInstancesListingRequest | ActionCancelReservedInstancesListingRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the specified Reserved Instance listing in the Reserved Instance Marketplace. For more information,
        see Sell in the Reserved Instance Marketplace in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_reserved_instances_listing(body, request_options=request_options)
        )

    async def create_reserved_instances_listing(
        self,
        body: ActionCreateReservedInstancesListingRequest | ActionCreateReservedInstancesListingRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a listing for Amazon EC2 Standard Reserved Instances to be sold in the Reserved Instance Marketplace.
        You can submit one Standard Reserved Instance listing at a time. To get a list of your Standard Reserved
        Instances, you can use the DescribeReservedInstances operation. Only Standard Reserved Instances can be sold in
        the Reserved Instance Marketplace. Convertible Reserved Instances cannot be sold. The Reserved Instance
        Marketplace matches sellers who want to resell Standard Reserved Instance capacity that they no longer need with
        buyers who want to purchase additional capacity. Reserved Instances bought and sold through the Reserved
        Instance Marketplace work like any other Reserved Instances. To sell your Standard Reserved Instances, you must
        first register as a seller in the Reserved Instance Marketplace. After completing the registration process, you
        can create a Reserved Instance Marketplace listing of some or all of your Standard Reserved Instances, and
        specify the upfront price to receive for them. Your Standard Reserved Instance listings then become available
        for purchase. To view the details of your Standard Reserved Instance listing, you can use the DescribeReserved

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_reserved_instances_listing(body, request_options=request_options)
        )

    async def describe_reserved_instances_listings(
        self,
        body: ActionDescribeReservedInstancesListingsRequest | ActionDescribeReservedInstancesListingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your account's Reserved Instance listings in the Reserved Instance Marketplace. The Reserved
        Instance Marketplace matches sellers who want to resell Reserved Instance capacity that they no longer need with
        buyers who want to purchase additional capacity. Reserved Instances bought and sold through the Reserved
        Instance Marketplace work like any other Reserved Instances. As a seller, you choose to list some or all of your
        Reserved Instances, and you specify the upfront price to receive for them. Your Reserved Instances are then
        listed in the Reserved Instance Marketplace and are available for purchase. As a buyer, you specify the
        configuration of the Reserved Instance to purchase, and the Marketplace matches what you're searching for with
        what's available. The Marketplace first sells the lowest priced Reserved Instances to you, and continues to sell
        available Reserved Instance listings to you until your demand is met. You are charged based on the total price
        of all of the listings that you purchase. For more information, see Sell in the Reserved Instance Marketplace in
        the Amazon EC2 User Guide. The order of the elements in the response, including those within nested struct

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_reserved_instances_listings(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncReservedInstancesListingApiWithRawResponse:
        return self._with_raw_response


class ReservedInstancesListingApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_reserved_instances_listing(
        self,
        body: ActionCancelReservedInstancesListingRequest | ActionCancelReservedInstancesListingRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Cancels the specified Reserved Instance listing in the Reserved Instance Marketplace. For more information,
        see Sell in the Reserved Instance Marketplace in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelReservedInstancesListing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCancelReservedInstancesListingRequest | ActionCancelReservedInstancesListingRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_reserved_instances_listing(
        self,
        body: ActionCreateReservedInstancesListingRequest | ActionCreateReservedInstancesListingRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a listing for Amazon EC2 Standard Reserved Instances to be sold in the Reserved Instance Marketplace.
        You can submit one Standard Reserved Instance listing at a time. To get a list of your Standard Reserved
        Instances, you can use the DescribeReservedInstances operation. Only Standard Reserved Instances can be sold in
        the Reserved Instance Marketplace. Convertible Reserved Instances cannot be sold. The Reserved Instance
        Marketplace matches sellers who want to resell Standard Reserved Instance capacity that they no longer need with
        buyers who want to purchase additional capacity. Reserved Instances bought and sold through the Reserved
        Instance Marketplace work like any other Reserved Instances. To sell your Standard Reserved Instances, you must
        first register as a seller in the Reserved Instance Marketplace. After completing the registration process, you
        can create a Reserved Instance Marketplace listing of some or all of your Standard Reserved Instances, and
        specify the upfront price to receive for them. Your Standard Reserved Instance listings then become available
        for purchase. To view the details of your Standard Reserved Instance listing, you can use the DescribeReserved

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateReservedInstancesListing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateReservedInstancesListingRequest | ActionCreateReservedInstancesListingRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_reserved_instances_listings(
        self,
        body: ActionDescribeReservedInstancesListingsRequest | ActionDescribeReservedInstancesListingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your account's Reserved Instance listings in the Reserved Instance Marketplace. The Reserved
        Instance Marketplace matches sellers who want to resell Reserved Instance capacity that they no longer need with
        buyers who want to purchase additional capacity. Reserved Instances bought and sold through the Reserved
        Instance Marketplace work like any other Reserved Instances. As a seller, you choose to list some or all of your
        Reserved Instances, and you specify the upfront price to receive for them. Your Reserved Instances are then
        listed in the Reserved Instance Marketplace and are available for purchase. As a buyer, you specify the
        configuration of the Reserved Instance to purchase, and the Marketplace matches what you're searching for with
        what's available. The Marketplace first sells the lowest priced Reserved Instances to you, and continues to sell
        available Reserved Instance listings to you until your demand is met. You are charged based on the total price
        of all of the listings that you purchase. For more information, see Sell in the Reserved Instance Marketplace in
        the Amazon EC2 User Guide. The order of the elements in the response, including those within nested struct

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeReservedInstancesListings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeReservedInstancesListingsRequest | ActionDescribeReservedInstancesListingsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncReservedInstancesListingApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_reserved_instances_listing(
        self,
        body: ActionCancelReservedInstancesListingRequest | ActionCancelReservedInstancesListingRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Cancels the specified Reserved Instance listing in the Reserved Instance Marketplace. For more information,
        see Sell in the Reserved Instance Marketplace in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelReservedInstancesListing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCancelReservedInstancesListingRequest | ActionCancelReservedInstancesListingRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_reserved_instances_listing(
        self,
        body: ActionCreateReservedInstancesListingRequest | ActionCreateReservedInstancesListingRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a listing for Amazon EC2 Standard Reserved Instances to be sold in the Reserved Instance Marketplace.
        You can submit one Standard Reserved Instance listing at a time. To get a list of your Standard Reserved
        Instances, you can use the DescribeReservedInstances operation. Only Standard Reserved Instances can be sold in
        the Reserved Instance Marketplace. Convertible Reserved Instances cannot be sold. The Reserved Instance
        Marketplace matches sellers who want to resell Standard Reserved Instance capacity that they no longer need with
        buyers who want to purchase additional capacity. Reserved Instances bought and sold through the Reserved
        Instance Marketplace work like any other Reserved Instances. To sell your Standard Reserved Instances, you must
        first register as a seller in the Reserved Instance Marketplace. After completing the registration process, you
        can create a Reserved Instance Marketplace listing of some or all of your Standard Reserved Instances, and
        specify the upfront price to receive for them. Your Standard Reserved Instance listings then become available
        for purchase. To view the details of your Standard Reserved Instance listing, you can use the DescribeReserved

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateReservedInstancesListing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateReservedInstancesListingRequest | ActionCreateReservedInstancesListingRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_reserved_instances_listings(
        self,
        body: ActionDescribeReservedInstancesListingsRequest | ActionDescribeReservedInstancesListingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your account's Reserved Instance listings in the Reserved Instance Marketplace. The Reserved
        Instance Marketplace matches sellers who want to resell Reserved Instance capacity that they no longer need with
        buyers who want to purchase additional capacity. Reserved Instances bought and sold through the Reserved
        Instance Marketplace work like any other Reserved Instances. As a seller, you choose to list some or all of your
        Reserved Instances, and you specify the upfront price to receive for them. Your Reserved Instances are then
        listed in the Reserved Instance Marketplace and are available for purchase. As a buyer, you specify the
        configuration of the Reserved Instance to purchase, and the Marketplace matches what you're searching for with
        what's available. The Marketplace first sells the lowest priced Reserved Instances to you, and continues to sell
        available Reserved Instance listings to you until your demand is met. You are charged based on the total price
        of all of the listings that you purchase. For more information, see Sell in the Reserved Instance Marketplace in
        the Amazon EC2 User Guide. The order of the elements in the response, including those within nested struct

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeReservedInstancesListings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeReservedInstancesListingsRequest | ActionDescribeReservedInstancesListingsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
