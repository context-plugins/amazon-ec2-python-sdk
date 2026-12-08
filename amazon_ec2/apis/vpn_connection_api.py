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
from ..models.action_create_vpn_connection_request import (
    ActionCreateVpnConnectionRequest,
    ActionCreateVpnConnectionRequestDict,
)
from ..models.action_delete_vpn_connection_request import (
    ActionDeleteVpnConnectionRequest,
    ActionDeleteVpnConnectionRequestDict,
)
from ..models.action_describe_vpn_connections_request import (
    ActionDescribeVpnConnectionsRequest,
    ActionDescribeVpnConnectionsRequestDict,
)
from ..models.action_modify_vpn_connection_request import (
    ActionModifyVpnConnectionRequest,
    ActionModifyVpnConnectionRequestDict,
)
from ..server.server import Server


class VpnConnectionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpnConnectionApiWithRawResponse(client, server, auth)

    def create_vpn_connection(
        self,
        body: ActionCreateVpnConnectionRequest | ActionCreateVpnConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a VPN connection between an existing virtual private gateway or transit gateway and a customer
        gateway. The supported connection type is ipsec.1. The response includes information that you need to give to
        your network administrator to configure your customer gateway. We strongly recommend that you use HTTPS when
        calling this operation because the response contains sensitive cryptographic information for configuring your
        customer gateway device. If you decide to shut down your VPN connection for any reason and later create a new
        VPN connection, you must reconfigure your customer gateway with the new information returned from this call.
        This is an idempotent operation. If you perform the operation more than once, Amazon EC2 doesn't return an
        error. For more information, see Amazon Web Services Site-to-Site VPN in the Amazon Web Services Site-to-Site
        VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_vpn_connection(body, request_options=request_options))

    def delete_vpn_connection(
        self,
        body: ActionDeleteVpnConnectionRequest | ActionDeleteVpnConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPN connection. If you're deleting the VPC and its associated components, we recommend
        that you detach the virtual private gateway from the VPC and delete the VPC before deleting the VPN connection.
        If you believe that the tunnel credentials for your VPN connection have been compromised, you can delete the VPN
        connection and create a new one that has new keys, without needing to delete the VPC or virtual private gateway.
        If you create a new VPN connection, you must reconfigure the customer gateway device using the new configuration
        information returned with the new VPN connection ID. For certificate-based authentication, delete all
        Certificate Manager (ACM) private certificates used for the Amazon Web Services-side tunnel endpoints for the
        VPN connection before deleting the VPN connection.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_vpn_connection(body, request_options=request_options))

    def describe_vpn_connections(
        self,
        body: ActionDescribeVpnConnectionsRequest | ActionDescribeVpnConnectionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your VPN connections. For more information, see Amazon Web Services Site-to-Site VPN
        in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_vpn_connections(body, request_options=request_options))

    def modify_vpn_connection(
        self,
        body: ActionModifyVpnConnectionRequest | ActionModifyVpnConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the customer gateway or the target gateway of an Amazon Web Services Site-to-Site VPN connection. To
        modify the target gateway, the following migration options are available: An existing virtual private gateway to
        a new virtual private gateway An existing virtual private gateway to a transit gateway An existing transit
        gateway to a new transit gateway An existing transit gateway to a virtual private gateway Before you perform the
        migration to the new gateway, you must configure the new gateway. Use CreateVpnGateway to create a virtual
        private gateway, or CreateTransitGateway to create a transit gateway. This step is required when you migrate
        from a virtual private gateway with static routes to a transit gateway. You must delete the static routes before
        you migrate to the new gateway. Keep a copy of the static route before you delete it. You will need to add back
        these routes to the transit gateway after the VPN connection migration is complete. After you migrate to the new
        gateway, you might need to modify your VPC route table. Use CreateRoute and DeleteRoute to make the changes
        described in Update VPC route tables in the Amazon Web Services Site-to-Site VPN User Guide. Wh

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_vpn_connection(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VpnConnectionApiWithRawResponse:
        return self._with_raw_response


class AsyncVpnConnectionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpnConnectionApiWithRawResponse(client, server, auth)

    async def create_vpn_connection(
        self,
        body: ActionCreateVpnConnectionRequest | ActionCreateVpnConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a VPN connection between an existing virtual private gateway or transit gateway and a customer
        gateway. The supported connection type is ipsec.1. The response includes information that you need to give to
        your network administrator to configure your customer gateway. We strongly recommend that you use HTTPS when
        calling this operation because the response contains sensitive cryptographic information for configuring your
        customer gateway device. If you decide to shut down your VPN connection for any reason and later create a new
        VPN connection, you must reconfigure your customer gateway with the new information returned from this call.
        This is an idempotent operation. If you perform the operation more than once, Amazon EC2 doesn't return an
        error. For more information, see Amazon Web Services Site-to-Site VPN in the Amazon Web Services Site-to-Site
        VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_vpn_connection(body, request_options=request_options))

    async def delete_vpn_connection(
        self,
        body: ActionDeleteVpnConnectionRequest | ActionDeleteVpnConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPN connection. If you're deleting the VPC and its associated components, we recommend
        that you detach the virtual private gateway from the VPC and delete the VPC before deleting the VPN connection.
        If you believe that the tunnel credentials for your VPN connection have been compromised, you can delete the VPN
        connection and create a new one that has new keys, without needing to delete the VPC or virtual private gateway.
        If you create a new VPN connection, you must reconfigure the customer gateway device using the new configuration
        information returned with the new VPN connection ID. For certificate-based authentication, delete all
        Certificate Manager (ACM) private certificates used for the Amazon Web Services-side tunnel endpoints for the
        VPN connection before deleting the VPN connection.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_vpn_connection(body, request_options=request_options))

    async def describe_vpn_connections(
        self,
        body: ActionDescribeVpnConnectionsRequest | ActionDescribeVpnConnectionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your VPN connections. For more information, see Amazon Web Services Site-to-Site VPN
        in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_vpn_connections(body, request_options=request_options))

    async def modify_vpn_connection(
        self,
        body: ActionModifyVpnConnectionRequest | ActionModifyVpnConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the customer gateway or the target gateway of an Amazon Web Services Site-to-Site VPN connection. To
        modify the target gateway, the following migration options are available: An existing virtual private gateway to
        a new virtual private gateway An existing virtual private gateway to a transit gateway An existing transit
        gateway to a new transit gateway An existing transit gateway to a virtual private gateway Before you perform the
        migration to the new gateway, you must configure the new gateway. Use CreateVpnGateway to create a virtual
        private gateway, or CreateTransitGateway to create a transit gateway. This step is required when you migrate
        from a virtual private gateway with static routes to a transit gateway. You must delete the static routes before
        you migrate to the new gateway. Keep a copy of the static route before you delete it. You will need to add back
        these routes to the transit gateway after the VPN connection migration is complete. After you migrate to the new
        gateway, you might need to modify your VPC route table. Use CreateRoute and DeleteRoute to make the changes
        described in Update VPC route tables in the Amazon Web Services Site-to-Site VPN User Guide. Wh

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_vpn_connection(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncVpnConnectionApiWithRawResponse:
        return self._with_raw_response


class VpnConnectionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_vpn_connection(
        self,
        body: ActionCreateVpnConnectionRequest | ActionCreateVpnConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a VPN connection between an existing virtual private gateway or transit gateway and a customer
        gateway. The supported connection type is ipsec.1. The response includes information that you need to give to
        your network administrator to configure your customer gateway. We strongly recommend that you use HTTPS when
        calling this operation because the response contains sensitive cryptographic information for configuring your
        customer gateway device. If you decide to shut down your VPN connection for any reason and later create a new
        VPN connection, you must reconfigure your customer gateway with the new information returned from this call.
        This is an idempotent operation. If you perform the operation more than once, Amazon EC2 doesn't return an
        error. For more information, see Amazon Web Services Site-to-Site VPN in the Amazon Web Services Site-to-Site
        VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpnConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVpnConnectionRequest | ActionCreateVpnConnectionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_vpn_connection(
        self,
        body: ActionDeleteVpnConnectionRequest | ActionDeleteVpnConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPN connection. If you're deleting the VPC and its associated components, we recommend
        that you detach the virtual private gateway from the VPC and delete the VPC before deleting the VPN connection.
        If you believe that the tunnel credentials for your VPN connection have been compromised, you can delete the VPN
        connection and create a new one that has new keys, without needing to delete the VPC or virtual private gateway.
        If you create a new VPN connection, you must reconfigure the customer gateway device using the new configuration
        information returned with the new VPN connection ID. For certificate-based authentication, delete all
        Certificate Manager (ACM) private certificates used for the Amazon Web Services-side tunnel endpoints for the
        VPN connection before deleting the VPN connection.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpnConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVpnConnectionRequest | ActionDeleteVpnConnectionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_vpn_connections(
        self,
        body: ActionDescribeVpnConnectionsRequest | ActionDescribeVpnConnectionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your VPN connections. For more information, see Amazon Web Services Site-to-Site VPN
        in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpnConnections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpnConnectionsRequest | ActionDescribeVpnConnectionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_vpn_connection(
        self,
        body: ActionModifyVpnConnectionRequest | ActionModifyVpnConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the customer gateway or the target gateway of an Amazon Web Services Site-to-Site VPN connection. To
        modify the target gateway, the following migration options are available: An existing virtual private gateway to
        a new virtual private gateway An existing virtual private gateway to a transit gateway An existing transit
        gateway to a new transit gateway An existing transit gateway to a virtual private gateway Before you perform the
        migration to the new gateway, you must configure the new gateway. Use CreateVpnGateway to create a virtual
        private gateway, or CreateTransitGateway to create a transit gateway. This step is required when you migrate
        from a virtual private gateway with static routes to a transit gateway. You must delete the static routes before
        you migrate to the new gateway. Keep a copy of the static route before you delete it. You will need to add back
        these routes to the transit gateway after the VPN connection migration is complete. After you migrate to the new
        gateway, you might need to modify your VPC route table. Use CreateRoute and DeleteRoute to make the changes
        described in Update VPC route tables in the Amazon Web Services Site-to-Site VPN User Guide. Wh

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVpnConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyVpnConnectionRequest | ActionModifyVpnConnectionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVpnConnectionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_vpn_connection(
        self,
        body: ActionCreateVpnConnectionRequest | ActionCreateVpnConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a VPN connection between an existing virtual private gateway or transit gateway and a customer
        gateway. The supported connection type is ipsec.1. The response includes information that you need to give to
        your network administrator to configure your customer gateway. We strongly recommend that you use HTTPS when
        calling this operation because the response contains sensitive cryptographic information for configuring your
        customer gateway device. If you decide to shut down your VPN connection for any reason and later create a new
        VPN connection, you must reconfigure your customer gateway with the new information returned from this call.
        This is an idempotent operation. If you perform the operation more than once, Amazon EC2 doesn't return an
        error. For more information, see Amazon Web Services Site-to-Site VPN in the Amazon Web Services Site-to-Site
        VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpnConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVpnConnectionRequest | ActionCreateVpnConnectionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_vpn_connection(
        self,
        body: ActionDeleteVpnConnectionRequest | ActionDeleteVpnConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPN connection. If you're deleting the VPC and its associated components, we recommend
        that you detach the virtual private gateway from the VPC and delete the VPC before deleting the VPN connection.
        If you believe that the tunnel credentials for your VPN connection have been compromised, you can delete the VPN
        connection and create a new one that has new keys, without needing to delete the VPC or virtual private gateway.
        If you create a new VPN connection, you must reconfigure the customer gateway device using the new configuration
        information returned with the new VPN connection ID. For certificate-based authentication, delete all
        Certificate Manager (ACM) private certificates used for the Amazon Web Services-side tunnel endpoints for the
        VPN connection before deleting the VPN connection.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpnConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVpnConnectionRequest | ActionDeleteVpnConnectionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_vpn_connections(
        self,
        body: ActionDescribeVpnConnectionsRequest | ActionDescribeVpnConnectionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your VPN connections. For more information, see Amazon Web Services Site-to-Site VPN
        in the Amazon Web Services Site-to-Site VPN User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpnConnections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpnConnectionsRequest | ActionDescribeVpnConnectionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_vpn_connection(
        self,
        body: ActionModifyVpnConnectionRequest | ActionModifyVpnConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the customer gateway or the target gateway of an Amazon Web Services Site-to-Site VPN connection. To
        modify the target gateway, the following migration options are available: An existing virtual private gateway to
        a new virtual private gateway An existing virtual private gateway to a transit gateway An existing transit
        gateway to a new transit gateway An existing transit gateway to a virtual private gateway Before you perform the
        migration to the new gateway, you must configure the new gateway. Use CreateVpnGateway to create a virtual
        private gateway, or CreateTransitGateway to create a transit gateway. This step is required when you migrate
        from a virtual private gateway with static routes to a transit gateway. You must delete the static routes before
        you migrate to the new gateway. Keep a copy of the static route before you delete it. You will need to add back
        these routes to the transit gateway after the VPN connection migration is complete. After you migrate to the new
        gateway, you might need to modify your VPC route table. Use CreateRoute and DeleteRoute to make the changes
        described in Update VPC route tables in the Amazon Web Services Site-to-Site VPN User Guide. Wh

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVpnConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyVpnConnectionRequest | ActionModifyVpnConnectionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
