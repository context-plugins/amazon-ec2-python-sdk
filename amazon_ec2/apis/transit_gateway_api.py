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
from ..models.action_create_transit_gateway_request import (
    ActionCreateTransitGatewayRequest,
    ActionCreateTransitGatewayRequestDict,
)
from ..models.action_delete_transit_gateway_request import (
    ActionDeleteTransitGatewayRequest,
    ActionDeleteTransitGatewayRequestDict,
)
from ..models.action_describe_transit_gateways_request import (
    ActionDescribeTransitGatewaysRequest,
    ActionDescribeTransitGatewaysRequestDict,
)
from ..models.action_modify_transit_gateway_request import (
    ActionModifyTransitGatewayRequest,
    ActionModifyTransitGatewayRequestDict,
)
from ..server.server import Server


class TransitGatewayApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayApiWithRawResponse(client, server, auth)

    def create_transit_gateway(
        self,
        body: ActionCreateTransitGatewayRequest | ActionCreateTransitGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transit gateway. You can use a transit gateway to interconnect your virtual private clouds (VPC)
        and on-premises networks. After the transit gateway enters the available state, you can attach your VPCs and VPN
        connections to the transit gateway. To attach your VPCs, use CreateTransitGatewayVpcAttachment. To attach a VPN
        connection, use CreateCustomerGateway to create a customer gateway and specify the ID of the customer gateway
        and the ID of the transit gateway in a call to CreateVpnConnection. When you create a transit gateway, we create
        a default transit gateway route table and use it as the default association route table and the default
        propagation route table. You can use CreateTransitGatewayRouteTable to create additional transit gateway route
        tables. If you disable automatic route propagation, we do not create a default transit gateway route table. You
        can use EnableTransitGatewayRouteTablePropagation to propagate routes from a resource attachment to a transit
        gateway route table. If you disable automatic associations, you can use AssociateTransitGatewayRouteTable to
        associate a resource attachment with a transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_transit_gateway(body, request_options=request_options))

    def delete_transit_gateway(
        self,
        body: ActionDeleteTransitGatewayRequest | ActionDeleteTransitGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_transit_gateway(body, request_options=request_options))

    def describe_transit_gateways(
        self,
        body: ActionDescribeTransitGatewaysRequest | ActionDescribeTransitGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more transit gateways. By default, all transit gateways are described. Alternatively, you
        can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_transit_gateways(body, request_options=request_options))

    def modify_transit_gateway(
        self,
        body: ActionModifyTransitGatewayRequest | ActionModifyTransitGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified transit gateway. When you modify a transit gateway, the modified options are applied
        to new transit gateway attachments only. Your existing transit gateway attachments are not modified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_transit_gateway(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TransitGatewayApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayApiWithRawResponse(client, server, auth)

    async def create_transit_gateway(
        self,
        body: ActionCreateTransitGatewayRequest | ActionCreateTransitGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transit gateway. You can use a transit gateway to interconnect your virtual private clouds (VPC)
        and on-premises networks. After the transit gateway enters the available state, you can attach your VPCs and VPN
        connections to the transit gateway. To attach your VPCs, use CreateTransitGatewayVpcAttachment. To attach a VPN
        connection, use CreateCustomerGateway to create a customer gateway and specify the ID of the customer gateway
        and the ID of the transit gateway in a call to CreateVpnConnection. When you create a transit gateway, we create
        a default transit gateway route table and use it as the default association route table and the default
        propagation route table. You can use CreateTransitGatewayRouteTable to create additional transit gateway route
        tables. If you disable automatic route propagation, we do not create a default transit gateway route table. You
        can use EnableTransitGatewayRouteTablePropagation to propagate routes from a resource attachment to a transit
        gateway route table. If you disable automatic associations, you can use AssociateTransitGatewayRouteTable to
        associate a resource attachment with a transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_transit_gateway(body, request_options=request_options))

    async def delete_transit_gateway(
        self,
        body: ActionDeleteTransitGatewayRequest | ActionDeleteTransitGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_transit_gateway(body, request_options=request_options))

    async def describe_transit_gateways(
        self,
        body: ActionDescribeTransitGatewaysRequest | ActionDescribeTransitGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more transit gateways. By default, all transit gateways are described. Alternatively, you
        can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_transit_gateways(body, request_options=request_options))

    async def modify_transit_gateway(
        self,
        body: ActionModifyTransitGatewayRequest | ActionModifyTransitGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified transit gateway. When you modify a transit gateway, the modified options are applied
        to new transit gateway attachments only. Your existing transit gateway attachments are not modified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_transit_gateway(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTransitGatewayApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_transit_gateway(
        self,
        body: ActionCreateTransitGatewayRequest | ActionCreateTransitGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a transit gateway. You can use a transit gateway to interconnect your virtual private clouds (VPC)
        and on-premises networks. After the transit gateway enters the available state, you can attach your VPCs and VPN
        connections to the transit gateway. To attach your VPCs, use CreateTransitGatewayVpcAttachment. To attach a VPN
        connection, use CreateCustomerGateway to create a customer gateway and specify the ID of the customer gateway
        and the ID of the transit gateway in a call to CreateVpnConnection. When you create a transit gateway, we create
        a default transit gateway route table and use it as the default association route table and the default
        propagation route table. You can use CreateTransitGatewayRouteTable to create additional transit gateway route
        tables. If you disable automatic route propagation, we do not create a default transit gateway route table. You
        can use EnableTransitGatewayRouteTablePropagation to propagate routes from a resource attachment to a transit
        gateway route table. If you disable automatic associations, you can use AssociateTransitGatewayRouteTable to
        associate a resource attachment with a transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTransitGatewayRequest | ActionCreateTransitGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway(
        self,
        body: ActionDeleteTransitGatewayRequest | ActionDeleteTransitGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTransitGatewayRequest | ActionDeleteTransitGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_transit_gateways(
        self,
        body: ActionDescribeTransitGatewaysRequest | ActionDescribeTransitGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more transit gateways. By default, all transit gateways are described. Alternatively, you
        can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTransitGatewaysRequest | ActionDescribeTransitGatewaysRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_transit_gateway(
        self,
        body: ActionModifyTransitGatewayRequest | ActionModifyTransitGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified transit gateway. When you modify a transit gateway, the modified options are applied
        to new transit gateway attachments only. Your existing transit gateway attachments are not modified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTransitGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyTransitGatewayRequest | ActionModifyTransitGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_transit_gateway(
        self,
        body: ActionCreateTransitGatewayRequest | ActionCreateTransitGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a transit gateway. You can use a transit gateway to interconnect your virtual private clouds (VPC)
        and on-premises networks. After the transit gateway enters the available state, you can attach your VPCs and VPN
        connections to the transit gateway. To attach your VPCs, use CreateTransitGatewayVpcAttachment. To attach a VPN
        connection, use CreateCustomerGateway to create a customer gateway and specify the ID of the customer gateway
        and the ID of the transit gateway in a call to CreateVpnConnection. When you create a transit gateway, we create
        a default transit gateway route table and use it as the default association route table and the default
        propagation route table. You can use CreateTransitGatewayRouteTable to create additional transit gateway route
        tables. If you disable automatic route propagation, we do not create a default transit gateway route table. You
        can use EnableTransitGatewayRouteTablePropagation to propagate routes from a resource attachment to a transit
        gateway route table. If you disable automatic associations, you can use AssociateTransitGatewayRouteTable to
        associate a resource attachment with a transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTransitGatewayRequest | ActionCreateTransitGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway(
        self,
        body: ActionDeleteTransitGatewayRequest | ActionDeleteTransitGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTransitGatewayRequest | ActionDeleteTransitGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_transit_gateways(
        self,
        body: ActionDescribeTransitGatewaysRequest | ActionDescribeTransitGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more transit gateways. By default, all transit gateways are described. Alternatively, you
        can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTransitGatewaysRequest | ActionDescribeTransitGatewaysRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_transit_gateway(
        self,
        body: ActionModifyTransitGatewayRequest | ActionModifyTransitGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified transit gateway. When you modify a transit gateway, the modified options are applied
        to new transit gateway attachments only. Your existing transit gateway attachments are not modified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTransitGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyTransitGatewayRequest | ActionModifyTransitGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
