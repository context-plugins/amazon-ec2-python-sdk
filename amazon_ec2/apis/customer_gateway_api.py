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
from ..models.action_create_customer_gateway_request import (
    ActionCreateCustomerGatewayRequest,
    ActionCreateCustomerGatewayRequestDict,
)
from ..models.action_delete_customer_gateway_request import (
    ActionDeleteCustomerGatewayRequest,
    ActionDeleteCustomerGatewayRequestDict,
)
from ..models.action_describe_customer_gateways_request import (
    ActionDescribeCustomerGatewaysRequest,
    ActionDescribeCustomerGatewaysRequestDict,
)
from ..server.server import Server


class CustomerGatewayApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomerGatewayApiWithRawResponse(client, server, auth)

    def create_customer_gateway(
        self,
        body: ActionCreateCustomerGatewayRequest | ActionCreateCustomerGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides information to Amazon Web Services about your customer gateway device. The customer gateway device
        is the appliance at your end of the VPN connection. You must provide the IP address of the customer gateway
        device’s external interface. The IP address must be static and can be behind a device performing network address
        translation (NAT). For devices that use Border Gateway Protocol (BGP), you can also provide the device's BGP
        Autonomous System Number (ASN). You can use an existing ASN assigned to your network. If you don't have an ASN
        already, you can use a private ASN. For more information, see Customer gateway options for your Site-to-Site VPN
        connection in the Amazon Web Services Site-to-Site VPN User Guide. To create more than one customer gateway with
        the same VPN type, IP address, and BGP ASN, specify a unique device name for each customer gateway. An identical
        request returns information about the existing customer gateway; it doesn't create a new customer gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_customer_gateway(body, request_options=request_options))

    def delete_customer_gateway(
        self,
        body: ActionDeleteCustomerGatewayRequest | ActionDeleteCustomerGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified customer gateway. You must delete the VPN connection before you can delete the customer
        gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_customer_gateway(body, request_options=request_options))

    def describe_customer_gateways(
        self,
        body: ActionDescribeCustomerGatewaysRequest | ActionDescribeCustomerGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your VPN customer gateways. For more information, see Amazon Web Services
        Site-to-Site VPN in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_customer_gateways(body, request_options=request_options))

    @property
    def with_raw_response(self) -> CustomerGatewayApiWithRawResponse:
        return self._with_raw_response


class AsyncCustomerGatewayApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomerGatewayApiWithRawResponse(client, server, auth)

    async def create_customer_gateway(
        self,
        body: ActionCreateCustomerGatewayRequest | ActionCreateCustomerGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides information to Amazon Web Services about your customer gateway device. The customer gateway device
        is the appliance at your end of the VPN connection. You must provide the IP address of the customer gateway
        device’s external interface. The IP address must be static and can be behind a device performing network address
        translation (NAT). For devices that use Border Gateway Protocol (BGP), you can also provide the device's BGP
        Autonomous System Number (ASN). You can use an existing ASN assigned to your network. If you don't have an ASN
        already, you can use a private ASN. For more information, see Customer gateway options for your Site-to-Site VPN
        connection in the Amazon Web Services Site-to-Site VPN User Guide. To create more than one customer gateway with
        the same VPN type, IP address, and BGP ASN, specify a unique device name for each customer gateway. An identical
        request returns information about the existing customer gateway; it doesn't create a new customer gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_customer_gateway(body, request_options=request_options))

    async def delete_customer_gateway(
        self,
        body: ActionDeleteCustomerGatewayRequest | ActionDeleteCustomerGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified customer gateway. You must delete the VPN connection before you can delete the customer
        gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_customer_gateway(body, request_options=request_options))

    async def describe_customer_gateways(
        self,
        body: ActionDescribeCustomerGatewaysRequest | ActionDescribeCustomerGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your VPN customer gateways. For more information, see Amazon Web Services
        Site-to-Site VPN in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_customer_gateways(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCustomerGatewayApiWithRawResponse:
        return self._with_raw_response


class CustomerGatewayApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_customer_gateway(
        self,
        body: ActionCreateCustomerGatewayRequest | ActionCreateCustomerGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Provides information to Amazon Web Services about your customer gateway device. The customer gateway device
        is the appliance at your end of the VPN connection. You must provide the IP address of the customer gateway
        device’s external interface. The IP address must be static and can be behind a device performing network address
        translation (NAT). For devices that use Border Gateway Protocol (BGP), you can also provide the device's BGP
        Autonomous System Number (ASN). You can use an existing ASN assigned to your network. If you don't have an ASN
        already, you can use a private ASN. For more information, see Customer gateway options for your Site-to-Site VPN
        connection in the Amazon Web Services Site-to-Site VPN User Guide. To create more than one customer gateway with
        the same VPN type, IP address, and BGP ASN, specify a unique device name for each customer gateway. An identical
        request returns information about the existing customer gateway; it doesn't create a new customer gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCustomerGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCustomerGatewayRequest | ActionCreateCustomerGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_customer_gateway(
        self,
        body: ActionDeleteCustomerGatewayRequest | ActionDeleteCustomerGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified customer gateway. You must delete the VPN connection before you can delete the customer
        gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCustomerGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteCustomerGatewayRequest | ActionDeleteCustomerGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_customer_gateways(
        self,
        body: ActionDescribeCustomerGatewaysRequest | ActionDescribeCustomerGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your VPN customer gateways. For more information, see Amazon Web Services
        Site-to-Site VPN in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCustomerGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCustomerGatewaysRequest | ActionDescribeCustomerGatewaysRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncCustomerGatewayApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_customer_gateway(
        self,
        body: ActionCreateCustomerGatewayRequest | ActionCreateCustomerGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Provides information to Amazon Web Services about your customer gateway device. The customer gateway device
        is the appliance at your end of the VPN connection. You must provide the IP address of the customer gateway
        device’s external interface. The IP address must be static and can be behind a device performing network address
        translation (NAT). For devices that use Border Gateway Protocol (BGP), you can also provide the device's BGP
        Autonomous System Number (ASN). You can use an existing ASN assigned to your network. If you don't have an ASN
        already, you can use a private ASN. For more information, see Customer gateway options for your Site-to-Site VPN
        connection in the Amazon Web Services Site-to-Site VPN User Guide. To create more than one customer gateway with
        the same VPN type, IP address, and BGP ASN, specify a unique device name for each customer gateway. An identical
        request returns information about the existing customer gateway; it doesn't create a new customer gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCustomerGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCustomerGatewayRequest | ActionCreateCustomerGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_customer_gateway(
        self,
        body: ActionDeleteCustomerGatewayRequest | ActionDeleteCustomerGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified customer gateway. You must delete the VPN connection before you can delete the customer
        gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCustomerGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteCustomerGatewayRequest | ActionDeleteCustomerGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_customer_gateways(
        self,
        body: ActionDescribeCustomerGatewaysRequest | ActionDescribeCustomerGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your VPN customer gateways. For more information, see Amazon Web Services
        Site-to-Site VPN in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCustomerGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCustomerGatewaysRequest | ActionDescribeCustomerGatewaysRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
