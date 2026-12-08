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
from ..models.action_create_transit_gateway_connect_peer_request import (
    ActionCreateTransitGatewayConnectPeerRequest,
    ActionCreateTransitGatewayConnectPeerRequestDict,
)
from ..models.action_delete_transit_gateway_connect_peer_request import (
    ActionDeleteTransitGatewayConnectPeerRequest,
    ActionDeleteTransitGatewayConnectPeerRequestDict,
)
from ..models.action_describe_transit_gateway_connect_peers_request import (
    ActionDescribeTransitGatewayConnectPeersRequest,
    ActionDescribeTransitGatewayConnectPeersRequestDict,
)
from ..server.server import Server


class TransitGatewayConnectPeerApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayConnectPeerApiWithRawResponse(client, server, auth)

    def create_transit_gateway_connect_peer(
        self,
        body: ActionCreateTransitGatewayConnectPeerRequest | ActionCreateTransitGatewayConnectPeerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Connect peer for a specified transit gateway Connect attachment between a transit gateway and an
        appliance. The peer address and transit gateway address must be the same IP address family (IPv4 or IPv6). For
        more information, see Connect peers in the Amazon Web Services Transit Gateways Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_transit_gateway_connect_peer(body, request_options=request_options)
        )

    def delete_transit_gateway_connect_peer(
        self,
        body: ActionDeleteTransitGatewayConnectPeerRequest | ActionDeleteTransitGatewayConnectPeerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Connect peer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_transit_gateway_connect_peer(body, request_options=request_options)
        )

    def describe_transit_gateway_connect_peers(
        self,
        body: ActionDescribeTransitGatewayConnectPeersRequest | ActionDescribeTransitGatewayConnectPeersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Connect peers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_transit_gateway_connect_peers(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TransitGatewayConnectPeerApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayConnectPeerApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayConnectPeerApiWithRawResponse(client, server, auth)

    async def create_transit_gateway_connect_peer(
        self,
        body: ActionCreateTransitGatewayConnectPeerRequest | ActionCreateTransitGatewayConnectPeerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Connect peer for a specified transit gateway Connect attachment between a transit gateway and an
        appliance. The peer address and transit gateway address must be the same IP address family (IPv4 or IPv6). For
        more information, see Connect peers in the Amazon Web Services Transit Gateways Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_transit_gateway_connect_peer(body, request_options=request_options)
        )

    async def delete_transit_gateway_connect_peer(
        self,
        body: ActionDeleteTransitGatewayConnectPeerRequest | ActionDeleteTransitGatewayConnectPeerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Connect peer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_transit_gateway_connect_peer(body, request_options=request_options)
        )

    async def describe_transit_gateway_connect_peers(
        self,
        body: ActionDescribeTransitGatewayConnectPeersRequest | ActionDescribeTransitGatewayConnectPeersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Connect peers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_transit_gateway_connect_peers(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayConnectPeerApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayConnectPeerApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_transit_gateway_connect_peer(
        self,
        body: ActionCreateTransitGatewayConnectPeerRequest | ActionCreateTransitGatewayConnectPeerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Connect peer for a specified transit gateway Connect attachment between a transit gateway and an
        appliance. The peer address and transit gateway address must be the same IP address family (IPv4 or IPv6). For
        more information, see Connect peers in the Amazon Web Services Transit Gateways Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayConnectPeer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTransitGatewayConnectPeerRequest | ActionCreateTransitGatewayConnectPeerRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_connect_peer(
        self,
        body: ActionDeleteTransitGatewayConnectPeerRequest | ActionDeleteTransitGatewayConnectPeerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Connect peer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayConnectPeer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTransitGatewayConnectPeerRequest | ActionDeleteTransitGatewayConnectPeerRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_transit_gateway_connect_peers(
        self,
        body: ActionDescribeTransitGatewayConnectPeersRequest | ActionDescribeTransitGatewayConnectPeersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Connect peers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayConnectPeers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayConnectPeersRequest
                        | ActionDescribeTransitGatewayConnectPeersRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayConnectPeerApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_transit_gateway_connect_peer(
        self,
        body: ActionCreateTransitGatewayConnectPeerRequest | ActionCreateTransitGatewayConnectPeerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Connect peer for a specified transit gateway Connect attachment between a transit gateway and an
        appliance. The peer address and transit gateway address must be the same IP address family (IPv4 or IPv6). For
        more information, see Connect peers in the Amazon Web Services Transit Gateways Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayConnectPeer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTransitGatewayConnectPeerRequest | ActionCreateTransitGatewayConnectPeerRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_connect_peer(
        self,
        body: ActionDeleteTransitGatewayConnectPeerRequest | ActionDeleteTransitGatewayConnectPeerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Connect peer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayConnectPeer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTransitGatewayConnectPeerRequest | ActionDeleteTransitGatewayConnectPeerRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_transit_gateway_connect_peers(
        self,
        body: ActionDescribeTransitGatewayConnectPeersRequest | ActionDescribeTransitGatewayConnectPeersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Connect peers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayConnectPeers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayConnectPeersRequest
                        | ActionDescribeTransitGatewayConnectPeersRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
