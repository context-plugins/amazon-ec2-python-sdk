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
from ..models.action_create_nat_gateway_request import ActionCreateNatGatewayRequest, ActionCreateNatGatewayRequestDict
from ..models.action_delete_nat_gateway_request import ActionDeleteNatGatewayRequest, ActionDeleteNatGatewayRequestDict
from ..models.action_describe_nat_gateways_request import (
    ActionDescribeNatGatewaysRequest,
    ActionDescribeNatGatewaysRequestDict,
)
from ..server.server import Server


class NatGatewayApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NatGatewayApiWithRawResponse(client, server, auth)

    def create_nat_gateway(
        self,
        body: ActionCreateNatGatewayRequest | ActionCreateNatGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a NAT gateway in the specified subnet. This action creates a network interface in the specified
        subnet with a private IP address from the IP address range of the subnet. You can create either a public NAT
        gateway or a private NAT gateway. With a public NAT gateway, internet-bound traffic from a private subnet can be
        routed to the NAT gateway, so that instances in a private subnet can connect to the internet. With a private NAT
        gateway, private communication is routed across VPCs and on-premises networks through a transit gateway or
        virtual private gateway. Common use cases include running large workloads behind a small pool of allowlisted
        IPv4 addresses, preserving private IPv4 addresses, and communicating between overlapping networks. For more
        information, see NAT gateways in the Amazon VPC User Guide. When you create a public NAT gateway and assign it
        an EIP or secondary EIPs, the network border group of the EIPs must match the network border group of the
        Availability Zone (AZ) that the public NAT gateway is in. If it's not the same, the NAT gateway will fail to
        launch. You can see the network border group for the subnet's AZ by viewing the details of the subnet. Similarl

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_nat_gateway(body, request_options=request_options))

    def delete_nat_gateway(
        self,
        body: ActionDeleteNatGatewayRequest | ActionDeleteNatGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified NAT gateway. Deleting a public NAT gateway disassociates its Elastic IP address, but
        does not release the address from your account. Deleting a NAT gateway does not delete any NAT gateway routes in
        your route tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_nat_gateway(body, request_options=request_options))

    def describe_nat_gateways(
        self,
        body: ActionDescribeNatGatewaysRequest | ActionDescribeNatGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your NAT gateways. The default is to describe all your NAT gateways. Alternatively, you can specify
        specific NAT gateway IDs or filter the results to include only the NAT gateways that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_nat_gateways(body, request_options=request_options))

    @property
    def with_raw_response(self) -> NatGatewayApiWithRawResponse:
        return self._with_raw_response


class AsyncNatGatewayApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNatGatewayApiWithRawResponse(client, server, auth)

    async def create_nat_gateway(
        self,
        body: ActionCreateNatGatewayRequest | ActionCreateNatGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a NAT gateway in the specified subnet. This action creates a network interface in the specified
        subnet with a private IP address from the IP address range of the subnet. You can create either a public NAT
        gateway or a private NAT gateway. With a public NAT gateway, internet-bound traffic from a private subnet can be
        routed to the NAT gateway, so that instances in a private subnet can connect to the internet. With a private NAT
        gateway, private communication is routed across VPCs and on-premises networks through a transit gateway or
        virtual private gateway. Common use cases include running large workloads behind a small pool of allowlisted
        IPv4 addresses, preserving private IPv4 addresses, and communicating between overlapping networks. For more
        information, see NAT gateways in the Amazon VPC User Guide. When you create a public NAT gateway and assign it
        an EIP or secondary EIPs, the network border group of the EIPs must match the network border group of the
        Availability Zone (AZ) that the public NAT gateway is in. If it's not the same, the NAT gateway will fail to
        launch. You can see the network border group for the subnet's AZ by viewing the details of the subnet. Similarl

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_nat_gateway(body, request_options=request_options))

    async def delete_nat_gateway(
        self,
        body: ActionDeleteNatGatewayRequest | ActionDeleteNatGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified NAT gateway. Deleting a public NAT gateway disassociates its Elastic IP address, but
        does not release the address from your account. Deleting a NAT gateway does not delete any NAT gateway routes in
        your route tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_nat_gateway(body, request_options=request_options))

    async def describe_nat_gateways(
        self,
        body: ActionDescribeNatGatewaysRequest | ActionDescribeNatGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your NAT gateways. The default is to describe all your NAT gateways. Alternatively, you can specify
        specific NAT gateway IDs or filter the results to include only the NAT gateways that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_nat_gateways(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncNatGatewayApiWithRawResponse:
        return self._with_raw_response


class NatGatewayApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_nat_gateway(
        self,
        body: ActionCreateNatGatewayRequest | ActionCreateNatGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a NAT gateway in the specified subnet. This action creates a network interface in the specified
        subnet with a private IP address from the IP address range of the subnet. You can create either a public NAT
        gateway or a private NAT gateway. With a public NAT gateway, internet-bound traffic from a private subnet can be
        routed to the NAT gateway, so that instances in a private subnet can connect to the internet. With a private NAT
        gateway, private communication is routed across VPCs and on-premises networks through a transit gateway or
        virtual private gateway. Common use cases include running large workloads behind a small pool of allowlisted
        IPv4 addresses, preserving private IPv4 addresses, and communicating between overlapping networks. For more
        information, see NAT gateways in the Amazon VPC User Guide. When you create a public NAT gateway and assign it
        an EIP or secondary EIPs, the network border group of the EIPs must match the network border group of the
        Availability Zone (AZ) that the public NAT gateway is in. If it's not the same, the NAT gateway will fail to
        launch. You can see the network border group for the subnet's AZ by viewing the details of the subnet. Similarl

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateNatGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateNatGatewayRequest | ActionCreateNatGatewayRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_nat_gateway(
        self,
        body: ActionDeleteNatGatewayRequest | ActionDeleteNatGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified NAT gateway. Deleting a public NAT gateway disassociates its Elastic IP address, but
        does not release the address from your account. Deleting a NAT gateway does not delete any NAT gateway routes in
        your route tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNatGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteNatGatewayRequest | ActionDeleteNatGatewayRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_nat_gateways(
        self,
        body: ActionDescribeNatGatewaysRequest | ActionDescribeNatGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your NAT gateways. The default is to describe all your NAT gateways. Alternatively, you can specify
        specific NAT gateway IDs or filter the results to include only the NAT gateways that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNatGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeNatGatewaysRequest | ActionDescribeNatGatewaysRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncNatGatewayApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_nat_gateway(
        self,
        body: ActionCreateNatGatewayRequest | ActionCreateNatGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a NAT gateway in the specified subnet. This action creates a network interface in the specified
        subnet with a private IP address from the IP address range of the subnet. You can create either a public NAT
        gateway or a private NAT gateway. With a public NAT gateway, internet-bound traffic from a private subnet can be
        routed to the NAT gateway, so that instances in a private subnet can connect to the internet. With a private NAT
        gateway, private communication is routed across VPCs and on-premises networks through a transit gateway or
        virtual private gateway. Common use cases include running large workloads behind a small pool of allowlisted
        IPv4 addresses, preserving private IPv4 addresses, and communicating between overlapping networks. For more
        information, see NAT gateways in the Amazon VPC User Guide. When you create a public NAT gateway and assign it
        an EIP or secondary EIPs, the network border group of the EIPs must match the network border group of the
        Availability Zone (AZ) that the public NAT gateway is in. If it's not the same, the NAT gateway will fail to
        launch. You can see the network border group for the subnet's AZ by viewing the details of the subnet. Similarl

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateNatGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateNatGatewayRequest | ActionCreateNatGatewayRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_nat_gateway(
        self,
        body: ActionDeleteNatGatewayRequest | ActionDeleteNatGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified NAT gateway. Deleting a public NAT gateway disassociates its Elastic IP address, but
        does not release the address from your account. Deleting a NAT gateway does not delete any NAT gateway routes in
        your route tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNatGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteNatGatewayRequest | ActionDeleteNatGatewayRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_nat_gateways(
        self,
        body: ActionDescribeNatGatewaysRequest | ActionDescribeNatGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your NAT gateways. The default is to describe all your NAT gateways. Alternatively, you can specify
        specific NAT gateway IDs or filter the results to include only the NAT gateways that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNatGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeNatGatewaysRequest | ActionDescribeNatGatewaysRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
