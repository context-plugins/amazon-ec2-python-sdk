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
from ..models.action_create_client_vpn_route_request import (
    ActionCreateClientVpnRouteRequest,
    ActionCreateClientVpnRouteRequestDict,
)
from ..models.action_delete_client_vpn_route_request import (
    ActionDeleteClientVpnRouteRequest,
    ActionDeleteClientVpnRouteRequestDict,
)
from ..models.action_describe_client_vpn_routes_request import (
    ActionDescribeClientVpnRoutesRequest,
    ActionDescribeClientVpnRoutesRequestDict,
)
from ..server.server import Server


class ClientVpnRouteApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClientVpnRouteApiWithRawResponse(client, server, auth)

    def create_client_vpn_route(
        self,
        body: ActionCreateClientVpnRouteRequest | ActionCreateClientVpnRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a route to a network to a Client VPN endpoint. Each Client VPN endpoint has a route table that describes
        the available destination network routes. Each route in the route table specifies the path for traﬃc to speciﬁc
        resources or networks.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_client_vpn_route(body, request_options=request_options))

    def delete_client_vpn_route(
        self,
        body: ActionDeleteClientVpnRouteRequest | ActionDeleteClientVpnRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a route from a Client VPN endpoint. You can only delete routes that you manually added using the
        CreateClientVpnRoute action. You cannot delete routes that were automatically added when associating a subnet.
        To remove routes that have been automatically added, disassociate the target subnet from the Client VPN
        endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_client_vpn_route(body, request_options=request_options))

    def describe_client_vpn_routes(
        self,
        body: ActionDescribeClientVpnRoutesRequest | ActionDescribeClientVpnRoutesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the routes for the specified Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_client_vpn_routes(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ClientVpnRouteApiWithRawResponse:
        return self._with_raw_response


class AsyncClientVpnRouteApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClientVpnRouteApiWithRawResponse(client, server, auth)

    async def create_client_vpn_route(
        self,
        body: ActionCreateClientVpnRouteRequest | ActionCreateClientVpnRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a route to a network to a Client VPN endpoint. Each Client VPN endpoint has a route table that describes
        the available destination network routes. Each route in the route table specifies the path for traﬃc to speciﬁc
        resources or networks.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_client_vpn_route(body, request_options=request_options))

    async def delete_client_vpn_route(
        self,
        body: ActionDeleteClientVpnRouteRequest | ActionDeleteClientVpnRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a route from a Client VPN endpoint. You can only delete routes that you manually added using the
        CreateClientVpnRoute action. You cannot delete routes that were automatically added when associating a subnet.
        To remove routes that have been automatically added, disassociate the target subnet from the Client VPN
        endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_client_vpn_route(body, request_options=request_options))

    async def describe_client_vpn_routes(
        self,
        body: ActionDescribeClientVpnRoutesRequest | ActionDescribeClientVpnRoutesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the routes for the specified Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_client_vpn_routes(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncClientVpnRouteApiWithRawResponse:
        return self._with_raw_response


class ClientVpnRouteApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_client_vpn_route(
        self,
        body: ActionCreateClientVpnRouteRequest | ActionCreateClientVpnRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Adds a route to a network to a Client VPN endpoint. Each Client VPN endpoint has a route table that describes
        the available destination network routes. Each route in the route table specifies the path for traﬃc to speciﬁc
        resources or networks.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateClientVpnRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateClientVpnRouteRequest | ActionCreateClientVpnRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_client_vpn_route(
        self,
        body: ActionDeleteClientVpnRouteRequest | ActionDeleteClientVpnRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a route from a Client VPN endpoint. You can only delete routes that you manually added using the
        CreateClientVpnRoute action. You cannot delete routes that were automatically added when associating a subnet.
        To remove routes that have been automatically added, disassociate the target subnet from the Client VPN
        endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteClientVpnRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteClientVpnRouteRequest | ActionDeleteClientVpnRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_client_vpn_routes(
        self,
        body: ActionDescribeClientVpnRoutesRequest | ActionDescribeClientVpnRoutesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the routes for the specified Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeClientVpnRoutes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeClientVpnRoutesRequest | ActionDescribeClientVpnRoutesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncClientVpnRouteApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_client_vpn_route(
        self,
        body: ActionCreateClientVpnRouteRequest | ActionCreateClientVpnRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Adds a route to a network to a Client VPN endpoint. Each Client VPN endpoint has a route table that describes
        the available destination network routes. Each route in the route table specifies the path for traﬃc to speciﬁc
        resources or networks.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateClientVpnRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateClientVpnRouteRequest | ActionCreateClientVpnRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_client_vpn_route(
        self,
        body: ActionDeleteClientVpnRouteRequest | ActionDeleteClientVpnRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a route from a Client VPN endpoint. You can only delete routes that you manually added using the
        CreateClientVpnRoute action. You cannot delete routes that were automatically added when associating a subnet.
        To remove routes that have been automatically added, disassociate the target subnet from the Client VPN
        endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteClientVpnRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteClientVpnRouteRequest | ActionDeleteClientVpnRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_client_vpn_routes(
        self,
        body: ActionDescribeClientVpnRoutesRequest | ActionDescribeClientVpnRoutesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the routes for the specified Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeClientVpnRoutes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeClientVpnRoutesRequest | ActionDescribeClientVpnRoutesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
