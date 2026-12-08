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
from ..models.action_create_route_server_peer_request import (
    ActionCreateRouteServerPeerRequest,
    ActionCreateRouteServerPeerRequestDict,
)
from ..models.action_delete_route_server_peer_request import (
    ActionDeleteRouteServerPeerRequest,
    ActionDeleteRouteServerPeerRequestDict,
)
from ..models.action_describe_route_server_peers_request import (
    ActionDescribeRouteServerPeersRequest,
    ActionDescribeRouteServerPeersRequestDict,
)
from ..server.server import Server


class RouteServerPeerApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RouteServerPeerApiWithRawResponse(client, server, auth)

    def create_route_server_peer(
        self,
        body: ActionCreateRouteServerPeerRequest | ActionCreateRouteServerPeerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new BGP peer for a specified route server endpoint. A route server peer is a session between a
        route server endpoint and the device deployed in Amazon Web Services (such as a firewall appliance or other
        network security function running on an EC2 instance). The device must meet these requirements: Have an elastic
        network interface in the VPC Support BGP (Border Gateway Protocol) Can initiate BGP sessions For more
        information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_route_server_peer(body, request_options=request_options))

    def delete_route_server_peer(
        self,
        body: ActionDeleteRouteServerPeerRequest | ActionDeleteRouteServerPeerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified BGP peer from a route server. A route server peer is a session between a route server
        endpoint and the device deployed in Amazon Web Services (such as a firewall appliance or other network security
        function running on an EC2 instance). The device must meet these requirements: Have an elastic network interface
        in the VPC Support BGP (Border Gateway Protocol) Can initiate BGP sessions

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_route_server_peer(body, request_options=request_options))

    def describe_route_server_peers(
        self,
        body: ActionDescribeRouteServerPeersRequest | ActionDescribeRouteServerPeersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more route server peers. A route server peer is a session between a route server endpoint
        and the device deployed in Amazon Web Services (such as a firewall appliance or other network security function
        running on an EC2 instance). The device must meet these requirements: Have an elastic network interface in the
        VPC Support BGP (Border Gateway Protocol) Can initiate BGP sessions For more information see Dynamic routing in
        your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_route_server_peers(body, request_options=request_options))

    @property
    def with_raw_response(self) -> RouteServerPeerApiWithRawResponse:
        return self._with_raw_response


class AsyncRouteServerPeerApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRouteServerPeerApiWithRawResponse(client, server, auth)

    async def create_route_server_peer(
        self,
        body: ActionCreateRouteServerPeerRequest | ActionCreateRouteServerPeerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new BGP peer for a specified route server endpoint. A route server peer is a session between a
        route server endpoint and the device deployed in Amazon Web Services (such as a firewall appliance or other
        network security function running on an EC2 instance). The device must meet these requirements: Have an elastic
        network interface in the VPC Support BGP (Border Gateway Protocol) Can initiate BGP sessions For more
        information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_route_server_peer(body, request_options=request_options))

    async def delete_route_server_peer(
        self,
        body: ActionDeleteRouteServerPeerRequest | ActionDeleteRouteServerPeerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified BGP peer from a route server. A route server peer is a session between a route server
        endpoint and the device deployed in Amazon Web Services (such as a firewall appliance or other network security
        function running on an EC2 instance). The device must meet these requirements: Have an elastic network interface
        in the VPC Support BGP (Border Gateway Protocol) Can initiate BGP sessions

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_route_server_peer(body, request_options=request_options))

    async def describe_route_server_peers(
        self,
        body: ActionDescribeRouteServerPeersRequest | ActionDescribeRouteServerPeersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more route server peers. A route server peer is a session between a route server endpoint
        and the device deployed in Amazon Web Services (such as a firewall appliance or other network security function
        running on an EC2 instance). The device must meet these requirements: Have an elastic network interface in the
        VPC Support BGP (Border Gateway Protocol) Can initiate BGP sessions For more information see Dynamic routing in
        your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_route_server_peers(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRouteServerPeerApiWithRawResponse:
        return self._with_raw_response


class RouteServerPeerApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_route_server_peer(
        self,
        body: ActionCreateRouteServerPeerRequest | ActionCreateRouteServerPeerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a new BGP peer for a specified route server endpoint. A route server peer is a session between a
        route server endpoint and the device deployed in Amazon Web Services (such as a firewall appliance or other
        network security function running on an EC2 instance). The device must meet these requirements: Have an elastic
        network interface in the VPC Support BGP (Border Gateway Protocol) Can initiate BGP sessions For more
        information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateRouteServerPeer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateRouteServerPeerRequest | ActionCreateRouteServerPeerRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_route_server_peer(
        self,
        body: ActionDeleteRouteServerPeerRequest | ActionDeleteRouteServerPeerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified BGP peer from a route server. A route server peer is a session between a route server
        endpoint and the device deployed in Amazon Web Services (such as a firewall appliance or other network security
        function running on an EC2 instance). The device must meet these requirements: Have an elastic network interface
        in the VPC Support BGP (Border Gateway Protocol) Can initiate BGP sessions

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRouteServerPeer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteRouteServerPeerRequest | ActionDeleteRouteServerPeerRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_route_server_peers(
        self,
        body: ActionDescribeRouteServerPeersRequest | ActionDescribeRouteServerPeersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more route server peers. A route server peer is a session between a route server endpoint
        and the device deployed in Amazon Web Services (such as a firewall appliance or other network security function
        running on an EC2 instance). The device must meet these requirements: Have an elastic network interface in the
        VPC Support BGP (Border Gateway Protocol) Can initiate BGP sessions For more information see Dynamic routing in
        your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeRouteServerPeers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeRouteServerPeersRequest | ActionDescribeRouteServerPeersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncRouteServerPeerApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_route_server_peer(
        self,
        body: ActionCreateRouteServerPeerRequest | ActionCreateRouteServerPeerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a new BGP peer for a specified route server endpoint. A route server peer is a session between a
        route server endpoint and the device deployed in Amazon Web Services (such as a firewall appliance or other
        network security function running on an EC2 instance). The device must meet these requirements: Have an elastic
        network interface in the VPC Support BGP (Border Gateway Protocol) Can initiate BGP sessions For more
        information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateRouteServerPeer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateRouteServerPeerRequest | ActionCreateRouteServerPeerRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_route_server_peer(
        self,
        body: ActionDeleteRouteServerPeerRequest | ActionDeleteRouteServerPeerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified BGP peer from a route server. A route server peer is a session between a route server
        endpoint and the device deployed in Amazon Web Services (such as a firewall appliance or other network security
        function running on an EC2 instance). The device must meet these requirements: Have an elastic network interface
        in the VPC Support BGP (Border Gateway Protocol) Can initiate BGP sessions

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRouteServerPeer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteRouteServerPeerRequest | ActionDeleteRouteServerPeerRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_route_server_peers(
        self,
        body: ActionDescribeRouteServerPeersRequest | ActionDescribeRouteServerPeersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more route server peers. A route server peer is a session between a route server endpoint
        and the device deployed in Amazon Web Services (such as a firewall appliance or other network security function
        running on an EC2 instance). The device must meet these requirements: Have an elastic network interface in the
        VPC Support BGP (Border Gateway Protocol) Can initiate BGP sessions For more information see Dynamic routing in
        your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeRouteServerPeers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeRouteServerPeersRequest | ActionDescribeRouteServerPeersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
