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
from ..models.action_associate_client_vpn_target_network_request import (
    ActionAssociateClientVpnTargetNetworkRequest,
    ActionAssociateClientVpnTargetNetworkRequestDict,
)
from ..models.action_describe_client_vpn_target_networks_request import (
    ActionDescribeClientVpnTargetNetworksRequest,
    ActionDescribeClientVpnTargetNetworksRequestDict,
)
from ..models.action_disassociate_client_vpn_target_network_request import (
    ActionDisassociateClientVpnTargetNetworkRequest,
    ActionDisassociateClientVpnTargetNetworkRequestDict,
)
from ..server.server import Server


class ClientVpnTargetNetwork:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClientVpnTargetNetworkWithRawResponse(client, server, auth)

    def associate_client_vpn_target_network(
        self,
        body: ActionAssociateClientVpnTargetNetworkRequest | ActionAssociateClientVpnTargetNetworkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a target network with a Client VPN endpoint. A target network is a subnet in a VPC. You can
        associate multiple subnets from the same VPC with a Client VPN endpoint. You can associate only one subnet in
        each Availability Zone. We recommend that you associate at least two subnets to provide Availability Zone
        redundancy. If you specified a VPC when you created the Client VPN endpoint or if you have previous subnet
        associations, the specified subnet must be in the same VPC. To specify a subnet that's in a different VPC, you
        must first modify the Client VPN endpoint (ModifyClientVpnEndpoint) and change the VPC that's associated with
        it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.associate_client_vpn_target_network(body, request_options=request_options)
        )

    def describe_client_vpn_target_networks(
        self,
        body: ActionDescribeClientVpnTargetNetworksRequest | ActionDescribeClientVpnTargetNetworksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the target networks associated with the specified Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_client_vpn_target_networks(body, request_options=request_options)
        )

    def disassociate_client_vpn_target_network(
        self,
        body: ActionDisassociateClientVpnTargetNetworkRequest | ActionDisassociateClientVpnTargetNetworkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a target network from the specified Client VPN endpoint. When you disassociate the last target
        network from a Client VPN, the following happens: The route that was automatically added for the VPC is deleted
        All active client connections are terminated New client connections are disallowed The Client VPN endpoint's
        status changes to pending-associate

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_client_vpn_target_network(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ClientVpnTargetNetworkWithRawResponse:
        return self._with_raw_response


class AsyncClientVpnTargetNetwork:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClientVpnTargetNetworkWithRawResponse(client, server, auth)

    async def associate_client_vpn_target_network(
        self,
        body: ActionAssociateClientVpnTargetNetworkRequest | ActionAssociateClientVpnTargetNetworkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a target network with a Client VPN endpoint. A target network is a subnet in a VPC. You can
        associate multiple subnets from the same VPC with a Client VPN endpoint. You can associate only one subnet in
        each Availability Zone. We recommend that you associate at least two subnets to provide Availability Zone
        redundancy. If you specified a VPC when you created the Client VPN endpoint or if you have previous subnet
        associations, the specified subnet must be in the same VPC. To specify a subnet that's in a different VPC, you
        must first modify the Client VPN endpoint (ModifyClientVpnEndpoint) and change the VPC that's associated with
        it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_client_vpn_target_network(body, request_options=request_options)
        )

    async def describe_client_vpn_target_networks(
        self,
        body: ActionDescribeClientVpnTargetNetworksRequest | ActionDescribeClientVpnTargetNetworksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the target networks associated with the specified Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_client_vpn_target_networks(body, request_options=request_options)
        )

    async def disassociate_client_vpn_target_network(
        self,
        body: ActionDisassociateClientVpnTargetNetworkRequest | ActionDisassociateClientVpnTargetNetworkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a target network from the specified Client VPN endpoint. When you disassociate the last target
        network from a Client VPN, the following happens: The route that was automatically added for the VPC is deleted
        All active client connections are terminated New client connections are disallowed The Client VPN endpoint's
        status changes to pending-associate

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_client_vpn_target_network(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncClientVpnTargetNetworkWithRawResponse:
        return self._with_raw_response


class ClientVpnTargetNetworkWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_client_vpn_target_network(
        self,
        body: ActionAssociateClientVpnTargetNetworkRequest | ActionAssociateClientVpnTargetNetworkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates a target network with a Client VPN endpoint. A target network is a subnet in a VPC. You can
        associate multiple subnets from the same VPC with a Client VPN endpoint. You can associate only one subnet in
        each Availability Zone. We recommend that you associate at least two subnets to provide Availability Zone
        redundancy. If you specified a VPC when you created the Client VPN endpoint or if you have previous subnet
        associations, the specified subnet must be in the same VPC. To specify a subnet that's in a different VPC, you
        must first modify the Client VPN endpoint (ModifyClientVpnEndpoint) and change the VPC that's associated with
        it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateClientVpnTargetNetwork"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateClientVpnTargetNetworkRequest | ActionAssociateClientVpnTargetNetworkRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_client_vpn_target_networks(
        self,
        body: ActionDescribeClientVpnTargetNetworksRequest | ActionDescribeClientVpnTargetNetworksRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the target networks associated with the specified Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeClientVpnTargetNetworks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeClientVpnTargetNetworksRequest | ActionDescribeClientVpnTargetNetworksRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disassociate_client_vpn_target_network(
        self,
        body: ActionDisassociateClientVpnTargetNetworkRequest | ActionDisassociateClientVpnTargetNetworkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates a target network from the specified Client VPN endpoint. When you disassociate the last target
        network from a Client VPN, the following happens: The route that was automatically added for the VPC is deleted
        All active client connections are terminated New client connections are disallowed The Client VPN endpoint's
        status changes to pending-associate

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateClientVpnTargetNetwork"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisassociateClientVpnTargetNetworkRequest
                        | ActionDisassociateClientVpnTargetNetworkRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncClientVpnTargetNetworkWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_client_vpn_target_network(
        self,
        body: ActionAssociateClientVpnTargetNetworkRequest | ActionAssociateClientVpnTargetNetworkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates a target network with a Client VPN endpoint. A target network is a subnet in a VPC. You can
        associate multiple subnets from the same VPC with a Client VPN endpoint. You can associate only one subnet in
        each Availability Zone. We recommend that you associate at least two subnets to provide Availability Zone
        redundancy. If you specified a VPC when you created the Client VPN endpoint or if you have previous subnet
        associations, the specified subnet must be in the same VPC. To specify a subnet that's in a different VPC, you
        must first modify the Client VPN endpoint (ModifyClientVpnEndpoint) and change the VPC that's associated with
        it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateClientVpnTargetNetwork"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateClientVpnTargetNetworkRequest | ActionAssociateClientVpnTargetNetworkRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_client_vpn_target_networks(
        self,
        body: ActionDescribeClientVpnTargetNetworksRequest | ActionDescribeClientVpnTargetNetworksRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the target networks associated with the specified Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeClientVpnTargetNetworks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeClientVpnTargetNetworksRequest | ActionDescribeClientVpnTargetNetworksRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disassociate_client_vpn_target_network(
        self,
        body: ActionDisassociateClientVpnTargetNetworkRequest | ActionDisassociateClientVpnTargetNetworkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates a target network from the specified Client VPN endpoint. When you disassociate the last target
        network from a Client VPN, the following happens: The route that was automatically added for the VPC is deleted
        All active client connections are terminated New client connections are disallowed The Client VPN endpoint's
        status changes to pending-associate

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateClientVpnTargetNetwork"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisassociateClientVpnTargetNetworkRequest
                        | ActionDisassociateClientVpnTargetNetworkRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
