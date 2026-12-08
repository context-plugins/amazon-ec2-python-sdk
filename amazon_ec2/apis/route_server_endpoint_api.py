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
from ..models.action_create_route_server_endpoint_request import (
    ActionCreateRouteServerEndpointRequest,
    ActionCreateRouteServerEndpointRequestDict,
)
from ..models.action_delete_route_server_endpoint_request import (
    ActionDeleteRouteServerEndpointRequest,
    ActionDeleteRouteServerEndpointRequestDict,
)
from ..models.action_describe_route_server_endpoints_request import (
    ActionDescribeRouteServerEndpointsRequest,
    ActionDescribeRouteServerEndpointsRequestDict,
)
from ..server.server import Server


class RouteServerEndpointApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RouteServerEndpointApiWithRawResponse(client, server, auth)

    def create_route_server_endpoint(
        self,
        body: ActionCreateRouteServerEndpointRequest | ActionCreateRouteServerEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new endpoint for a route server in a specified subnet. A route server endpoint is an Amazon Web
        Services-managed component inside a subnet that facilitates BGP (Border Gateway Protocol) connections between
        your route server and your BGP peers. For more information see Dynamic routing in your VPC with VPC Route Server
        in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_route_server_endpoint(body, request_options=request_options))

    def delete_route_server_endpoint(
        self,
        body: ActionDeleteRouteServerEndpointRequest | ActionDeleteRouteServerEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified route server endpoint. A route server endpoint is an Amazon Web Services-managed
        component inside a subnet that facilitates BGP (Border Gateway Protocol) connections between your route server
        and your BGP peers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_route_server_endpoint(body, request_options=request_options))

    def describe_route_server_endpoints(
        self,
        body: ActionDescribeRouteServerEndpointsRequest | ActionDescribeRouteServerEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more route server endpoints. A route server endpoint is an Amazon Web Services-managed
        component inside a subnet that facilitates BGP (Border Gateway Protocol) connections between your route server
        and your BGP peers. For more information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_route_server_endpoints(body, request_options=request_options))

    @property
    def with_raw_response(self) -> RouteServerEndpointApiWithRawResponse:
        return self._with_raw_response


class AsyncRouteServerEndpointApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRouteServerEndpointApiWithRawResponse(client, server, auth)

    async def create_route_server_endpoint(
        self,
        body: ActionCreateRouteServerEndpointRequest | ActionCreateRouteServerEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new endpoint for a route server in a specified subnet. A route server endpoint is an Amazon Web
        Services-managed component inside a subnet that facilitates BGP (Border Gateway Protocol) connections between
        your route server and your BGP peers. For more information see Dynamic routing in your VPC with VPC Route Server
        in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_route_server_endpoint(body, request_options=request_options))

    async def delete_route_server_endpoint(
        self,
        body: ActionDeleteRouteServerEndpointRequest | ActionDeleteRouteServerEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified route server endpoint. A route server endpoint is an Amazon Web Services-managed
        component inside a subnet that facilitates BGP (Border Gateway Protocol) connections between your route server
        and your BGP peers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_route_server_endpoint(body, request_options=request_options))

    async def describe_route_server_endpoints(
        self,
        body: ActionDescribeRouteServerEndpointsRequest | ActionDescribeRouteServerEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more route server endpoints. A route server endpoint is an Amazon Web Services-managed
        component inside a subnet that facilitates BGP (Border Gateway Protocol) connections between your route server
        and your BGP peers. For more information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_route_server_endpoints(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRouteServerEndpointApiWithRawResponse:
        return self._with_raw_response


class RouteServerEndpointApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_route_server_endpoint(
        self,
        body: ActionCreateRouteServerEndpointRequest | ActionCreateRouteServerEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a new endpoint for a route server in a specified subnet. A route server endpoint is an Amazon Web
        Services-managed component inside a subnet that facilitates BGP (Border Gateway Protocol) connections between
        your route server and your BGP peers. For more information see Dynamic routing in your VPC with VPC Route Server
        in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateRouteServerEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateRouteServerEndpointRequest | ActionCreateRouteServerEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_route_server_endpoint(
        self,
        body: ActionDeleteRouteServerEndpointRequest | ActionDeleteRouteServerEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified route server endpoint. A route server endpoint is an Amazon Web Services-managed
        component inside a subnet that facilitates BGP (Border Gateway Protocol) connections between your route server
        and your BGP peers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRouteServerEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteRouteServerEndpointRequest | ActionDeleteRouteServerEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_route_server_endpoints(
        self,
        body: ActionDescribeRouteServerEndpointsRequest | ActionDescribeRouteServerEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more route server endpoints. A route server endpoint is an Amazon Web Services-managed
        component inside a subnet that facilitates BGP (Border Gateway Protocol) connections between your route server
        and your BGP peers. For more information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeRouteServerEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeRouteServerEndpointsRequest | ActionDescribeRouteServerEndpointsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncRouteServerEndpointApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_route_server_endpoint(
        self,
        body: ActionCreateRouteServerEndpointRequest | ActionCreateRouteServerEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a new endpoint for a route server in a specified subnet. A route server endpoint is an Amazon Web
        Services-managed component inside a subnet that facilitates BGP (Border Gateway Protocol) connections between
        your route server and your BGP peers. For more information see Dynamic routing in your VPC with VPC Route Server
        in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateRouteServerEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateRouteServerEndpointRequest | ActionCreateRouteServerEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_route_server_endpoint(
        self,
        body: ActionDeleteRouteServerEndpointRequest | ActionDeleteRouteServerEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified route server endpoint. A route server endpoint is an Amazon Web Services-managed
        component inside a subnet that facilitates BGP (Border Gateway Protocol) connections between your route server
        and your BGP peers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRouteServerEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteRouteServerEndpointRequest | ActionDeleteRouteServerEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_route_server_endpoints(
        self,
        body: ActionDescribeRouteServerEndpointsRequest | ActionDescribeRouteServerEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more route server endpoints. A route server endpoint is an Amazon Web Services-managed
        component inside a subnet that facilitates BGP (Border Gateway Protocol) connections between your route server
        and your BGP peers. For more information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeRouteServerEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeRouteServerEndpointsRequest | ActionDescribeRouteServerEndpointsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
