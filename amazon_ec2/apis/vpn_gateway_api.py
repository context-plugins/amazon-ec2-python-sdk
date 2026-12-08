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
from ..models.action_attach_vpn_gateway_request import ActionAttachVpnGatewayRequest, ActionAttachVpnGatewayRequestDict
from ..models.action_create_vpn_gateway_request import ActionCreateVpnGatewayRequest, ActionCreateVpnGatewayRequestDict
from ..models.action_delete_vpn_gateway_request import ActionDeleteVpnGatewayRequest, ActionDeleteVpnGatewayRequestDict
from ..models.action_describe_vpn_gateways_request import (
    ActionDescribeVpnGatewaysRequest,
    ActionDescribeVpnGatewaysRequestDict,
)
from ..models.action_detach_vpn_gateway_request import ActionDetachVpnGatewayRequest, ActionDetachVpnGatewayRequestDict
from ..server.server import Server


class VpnGatewayApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpnGatewayApiWithRawResponse(client, server, auth)

    def attach_vpn_gateway(
        self,
        body: ActionAttachVpnGatewayRequest | ActionAttachVpnGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an available virtual private gateway to a VPC. You can attach one virtual private gateway to one VPC
        at a time. For more information, see Amazon Web Services Site-to-Site VPN in the Amazon Web Services
        Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.attach_vpn_gateway(body, request_options=request_options))

    def create_vpn_gateway(
        self,
        body: ActionCreateVpnGatewayRequest | ActionCreateVpnGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a virtual private gateway. A virtual private gateway is the endpoint on the VPC side of your VPN
        connection. You can create a virtual private gateway before creating the VPC itself. For more information, see
        Amazon Web Services Site-to-Site VPN in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_vpn_gateway(body, request_options=request_options))

    def delete_vpn_gateway(
        self,
        body: ActionDeleteVpnGatewayRequest | ActionDeleteVpnGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified virtual private gateway. You must first detach the virtual private gateway from the
        VPC. Note that you don't need to delete the virtual private gateway if you plan to delete and recreate the VPN
        connection between your VPC and your network.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_vpn_gateway(body, request_options=request_options))

    def describe_vpn_gateways(
        self,
        body: ActionDescribeVpnGatewaysRequest | ActionDescribeVpnGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your virtual private gateways. For more information, see Amazon Web Services
        Site-to-Site VPN in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_vpn_gateways(body, request_options=request_options))

    def detach_vpn_gateway(
        self,
        body: ActionDetachVpnGatewayRequest | ActionDetachVpnGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches a virtual private gateway from a VPC. You do this if you're planning to turn off the VPC and not use
        it anymore. You can confirm a virtual private gateway has been completely detached from a VPC by describing the
        virtual private gateway (any attachments to the virtual private gateway are also described). You must wait for
        the attachment's state to switch to detached before you can delete the VPC or attach a different VPC to the
        virtual private gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detach_vpn_gateway(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VpnGatewayApiWithRawResponse:
        return self._with_raw_response


class AsyncVpnGatewayApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpnGatewayApiWithRawResponse(client, server, auth)

    async def attach_vpn_gateway(
        self,
        body: ActionAttachVpnGatewayRequest | ActionAttachVpnGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an available virtual private gateway to a VPC. You can attach one virtual private gateway to one VPC
        at a time. For more information, see Amazon Web Services Site-to-Site VPN in the Amazon Web Services
        Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.attach_vpn_gateway(body, request_options=request_options))

    async def create_vpn_gateway(
        self,
        body: ActionCreateVpnGatewayRequest | ActionCreateVpnGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a virtual private gateway. A virtual private gateway is the endpoint on the VPC side of your VPN
        connection. You can create a virtual private gateway before creating the VPC itself. For more information, see
        Amazon Web Services Site-to-Site VPN in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_vpn_gateway(body, request_options=request_options))

    async def delete_vpn_gateway(
        self,
        body: ActionDeleteVpnGatewayRequest | ActionDeleteVpnGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified virtual private gateway. You must first detach the virtual private gateway from the
        VPC. Note that you don't need to delete the virtual private gateway if you plan to delete and recreate the VPN
        connection between your VPC and your network.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_vpn_gateway(body, request_options=request_options))

    async def describe_vpn_gateways(
        self,
        body: ActionDescribeVpnGatewaysRequest | ActionDescribeVpnGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your virtual private gateways. For more information, see Amazon Web Services
        Site-to-Site VPN in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_vpn_gateways(body, request_options=request_options))

    async def detach_vpn_gateway(
        self,
        body: ActionDetachVpnGatewayRequest | ActionDetachVpnGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches a virtual private gateway from a VPC. You do this if you're planning to turn off the VPC and not use
        it anymore. You can confirm a virtual private gateway has been completely detached from a VPC by describing the
        virtual private gateway (any attachments to the virtual private gateway are also described). You must wait for
        the attachment's state to switch to detached before you can delete the VPC or attach a different VPC to the
        virtual private gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.detach_vpn_gateway(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncVpnGatewayApiWithRawResponse:
        return self._with_raw_response


class VpnGatewayApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_vpn_gateway(
        self,
        body: ActionAttachVpnGatewayRequest | ActionAttachVpnGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Attaches an available virtual private gateway to a VPC. You can attach one virtual private gateway to one VPC
        at a time. For more information, see Amazon Web Services Site-to-Site VPN in the Amazon Web Services
        Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachVpnGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachVpnGatewayRequest | ActionAttachVpnGatewayRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_vpn_gateway(
        self,
        body: ActionCreateVpnGatewayRequest | ActionCreateVpnGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a virtual private gateway. A virtual private gateway is the endpoint on the VPC side of your VPN
        connection. You can create a virtual private gateway before creating the VPC itself. For more information, see
        Amazon Web Services Site-to-Site VPN in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpnGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateVpnGatewayRequest | ActionCreateVpnGatewayRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_vpn_gateway(
        self,
        body: ActionDeleteVpnGatewayRequest | ActionDeleteVpnGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified virtual private gateway. You must first detach the virtual private gateway from the
        VPC. Note that you don't need to delete the virtual private gateway if you plan to delete and recreate the VPN
        connection between your VPC and your network.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpnGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteVpnGatewayRequest | ActionDeleteVpnGatewayRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_vpn_gateways(
        self,
        body: ActionDescribeVpnGatewaysRequest | ActionDescribeVpnGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your virtual private gateways. For more information, see Amazon Web Services
        Site-to-Site VPN in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpnGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpnGatewaysRequest | ActionDescribeVpnGatewaysRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def detach_vpn_gateway(
        self,
        body: ActionDetachVpnGatewayRequest | ActionDetachVpnGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Detaches a virtual private gateway from a VPC. You do this if you're planning to turn off the VPC and not use
        it anymore. You can confirm a virtual private gateway has been completely detached from a VPC by describing the
        virtual private gateway (any attachments to the virtual private gateway are also described). You must wait for
        the attachment's state to switch to detached before you can delete the VPC or attach a different VPC to the
        virtual private gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachVpnGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachVpnGatewayRequest | ActionDetachVpnGatewayRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVpnGatewayApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_vpn_gateway(
        self,
        body: ActionAttachVpnGatewayRequest | ActionAttachVpnGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Attaches an available virtual private gateway to a VPC. You can attach one virtual private gateway to one VPC
        at a time. For more information, see Amazon Web Services Site-to-Site VPN in the Amazon Web Services
        Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachVpnGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachVpnGatewayRequest | ActionAttachVpnGatewayRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_vpn_gateway(
        self,
        body: ActionCreateVpnGatewayRequest | ActionCreateVpnGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a virtual private gateway. A virtual private gateway is the endpoint on the VPC side of your VPN
        connection. You can create a virtual private gateway before creating the VPC itself. For more information, see
        Amazon Web Services Site-to-Site VPN in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpnGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateVpnGatewayRequest | ActionCreateVpnGatewayRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_vpn_gateway(
        self,
        body: ActionDeleteVpnGatewayRequest | ActionDeleteVpnGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified virtual private gateway. You must first detach the virtual private gateway from the
        VPC. Note that you don't need to delete the virtual private gateway if you plan to delete and recreate the VPN
        connection between your VPC and your network.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpnGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteVpnGatewayRequest | ActionDeleteVpnGatewayRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_vpn_gateways(
        self,
        body: ActionDescribeVpnGatewaysRequest | ActionDescribeVpnGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your virtual private gateways. For more information, see Amazon Web Services
        Site-to-Site VPN in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpnGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpnGatewaysRequest | ActionDescribeVpnGatewaysRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def detach_vpn_gateway(
        self,
        body: ActionDetachVpnGatewayRequest | ActionDetachVpnGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Detaches a virtual private gateway from a VPC. You do this if you're planning to turn off the VPC and not use
        it anymore. You can confirm a virtual private gateway has been completely detached from a VPC by describing the
        virtual private gateway (any attachments to the virtual private gateway are also described). You must wait for
        the attachment's state to switch to detached before you can delete the VPC or attach a different VPC to the
        virtual private gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachVpnGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachVpnGatewayRequest | ActionDetachVpnGatewayRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
