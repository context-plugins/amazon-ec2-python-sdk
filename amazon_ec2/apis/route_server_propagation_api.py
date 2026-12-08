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
from ..models.action_disable_route_server_propagation_request import (
    ActionDisableRouteServerPropagationRequest,
    ActionDisableRouteServerPropagationRequestDict,
)
from ..models.action_enable_route_server_propagation_request import (
    ActionEnableRouteServerPropagationRequest,
    ActionEnableRouteServerPropagationRequestDict,
)
from ..models.action_get_route_server_propagations_request import (
    ActionGetRouteServerPropagationsRequest,
    ActionGetRouteServerPropagationsRequestDict,
)
from ..server.server import Server


class RouteServerPropagationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RouteServerPropagationApiWithRawResponse(client, server, auth)

    def disable_route_server_propagation(
        self,
        body: ActionDisableRouteServerPropagationRequest | ActionDisableRouteServerPropagationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables route propagation from a route server to a specified route table. When enabled, route server
        propagation installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and
        IPv6 route propagation. Amazon VPC Route Server simplifies routing for traffic between workloads that are
        deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and
        internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for
        those workloads. This enables you to automatically reroute traffic within a VPC, which increases the
        manageability of VPC routing and interoperability with third-party workloads. Route server supports the follow
        route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway route
        tables Route server does not support route tables associated with virtual private gateways. To propagate routes
        into a transit gateway route table, use Transit Gateway Connect. For more information see Dynamic routing in
        your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_route_server_propagation(body, request_options=request_options))

    def enable_route_server_propagation(
        self,
        body: ActionEnableRouteServerPropagationRequest | ActionEnableRouteServerPropagationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Defines which route tables the route server can update with routes. When enabled, route server propagation
        installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and IPv6 route
        propagation. For more information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_route_server_propagation(body, request_options=request_options))

    def get_route_server_propagations(
        self,
        body: ActionGetRouteServerPropagationsRequest | ActionGetRouteServerPropagationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the route propagations for the specified route server. When enabled, route server
        propagation installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and
        IPv6 route propagation. Amazon VPC Route Server simplifies routing for traffic between workloads that are
        deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and
        internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for
        those workloads. This enables you to automatically reroute traffic within a VPC, which increases the
        manageability of VPC routing and interoperability with third-party workloads. Route server supports the follow
        route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway route
        tables Route server does not support route tables associated with virtual private gateways. To propagate routes
        into a transit gateway route table, use Transit Gateway Connect.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_route_server_propagations(body, request_options=request_options))

    @property
    def with_raw_response(self) -> RouteServerPropagationApiWithRawResponse:
        return self._with_raw_response


class AsyncRouteServerPropagationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRouteServerPropagationApiWithRawResponse(client, server, auth)

    async def disable_route_server_propagation(
        self,
        body: ActionDisableRouteServerPropagationRequest | ActionDisableRouteServerPropagationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables route propagation from a route server to a specified route table. When enabled, route server
        propagation installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and
        IPv6 route propagation. Amazon VPC Route Server simplifies routing for traffic between workloads that are
        deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and
        internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for
        those workloads. This enables you to automatically reroute traffic within a VPC, which increases the
        manageability of VPC routing and interoperability with third-party workloads. Route server supports the follow
        route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway route
        tables Route server does not support route tables associated with virtual private gateways. To propagate routes
        into a transit gateway route table, use Transit Gateway Connect. For more information see Dynamic routing in
        your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_route_server_propagation(body, request_options=request_options)
        )

    async def enable_route_server_propagation(
        self,
        body: ActionEnableRouteServerPropagationRequest | ActionEnableRouteServerPropagationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Defines which route tables the route server can update with routes. When enabled, route server propagation
        installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and IPv6 route
        propagation. For more information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_route_server_propagation(body, request_options=request_options)
        )

    async def get_route_server_propagations(
        self,
        body: ActionGetRouteServerPropagationsRequest | ActionGetRouteServerPropagationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the route propagations for the specified route server. When enabled, route server
        propagation installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and
        IPv6 route propagation. Amazon VPC Route Server simplifies routing for traffic between workloads that are
        deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and
        internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for
        those workloads. This enables you to automatically reroute traffic within a VPC, which increases the
        manageability of VPC routing and interoperability with third-party workloads. Route server supports the follow
        route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway route
        tables Route server does not support route tables associated with virtual private gateways. To propagate routes
        into a transit gateway route table, use Transit Gateway Connect.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_route_server_propagations(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRouteServerPropagationApiWithRawResponse:
        return self._with_raw_response


class RouteServerPropagationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def disable_route_server_propagation(
        self,
        body: ActionDisableRouteServerPropagationRequest | ActionDisableRouteServerPropagationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables route propagation from a route server to a specified route table. When enabled, route server
        propagation installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and
        IPv6 route propagation. Amazon VPC Route Server simplifies routing for traffic between workloads that are
        deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and
        internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for
        those workloads. This enables you to automatically reroute traffic within a VPC, which increases the
        manageability of VPC routing and interoperability with third-party workloads. Route server supports the follow
        route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway route
        tables Route server does not support route tables associated with virtual private gateways. To propagate routes
        into a transit gateway route table, use Transit Gateway Connect. For more information see Dynamic routing in
        your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableRouteServerPropagation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableRouteServerPropagationRequest | ActionDisableRouteServerPropagationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def enable_route_server_propagation(
        self,
        body: ActionEnableRouteServerPropagationRequest | ActionEnableRouteServerPropagationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Defines which route tables the route server can update with routes. When enabled, route server propagation
        installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and IPv6 route
        propagation. For more information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableRouteServerPropagation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableRouteServerPropagationRequest | ActionEnableRouteServerPropagationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_route_server_propagations(
        self,
        body: ActionGetRouteServerPropagationsRequest | ActionGetRouteServerPropagationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets information about the route propagations for the specified route server. When enabled, route server
        propagation installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and
        IPv6 route propagation. Amazon VPC Route Server simplifies routing for traffic between workloads that are
        deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and
        internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for
        those workloads. This enables you to automatically reroute traffic within a VPC, which increases the
        manageability of VPC routing and interoperability with third-party workloads. Route server supports the follow
        route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway route
        tables Route server does not support route tables associated with virtual private gateways. To propagate routes
        into a transit gateway route table, use Transit Gateway Connect.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetRouteServerPropagations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetRouteServerPropagationsRequest | ActionGetRouteServerPropagationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncRouteServerPropagationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def disable_route_server_propagation(
        self,
        body: ActionDisableRouteServerPropagationRequest | ActionDisableRouteServerPropagationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables route propagation from a route server to a specified route table. When enabled, route server
        propagation installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and
        IPv6 route propagation. Amazon VPC Route Server simplifies routing for traffic between workloads that are
        deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and
        internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for
        those workloads. This enables you to automatically reroute traffic within a VPC, which increases the
        manageability of VPC routing and interoperability with third-party workloads. Route server supports the follow
        route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway route
        tables Route server does not support route tables associated with virtual private gateways. To propagate routes
        into a transit gateway route table, use Transit Gateway Connect. For more information see Dynamic routing in
        your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableRouteServerPropagation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableRouteServerPropagationRequest | ActionDisableRouteServerPropagationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def enable_route_server_propagation(
        self,
        body: ActionEnableRouteServerPropagationRequest | ActionEnableRouteServerPropagationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Defines which route tables the route server can update with routes. When enabled, route server propagation
        installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and IPv6 route
        propagation. For more information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableRouteServerPropagation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableRouteServerPropagationRequest | ActionEnableRouteServerPropagationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_route_server_propagations(
        self,
        body: ActionGetRouteServerPropagationsRequest | ActionGetRouteServerPropagationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets information about the route propagations for the specified route server. When enabled, route server
        propagation installs the routes in the FIB on the route table you've specified. Route server supports IPv4 and
        IPv6 route propagation. Amazon VPC Route Server simplifies routing for traffic between workloads that are
        deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and
        internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for
        those workloads. This enables you to automatically reroute traffic within a VPC, which increases the
        manageability of VPC routing and interoperability with third-party workloads. Route server supports the follow
        route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway route
        tables Route server does not support route tables associated with virtual private gateways. To propagate routes
        into a transit gateway route table, use Transit Gateway Connect.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetRouteServerPropagations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetRouteServerPropagationsRequest | ActionGetRouteServerPropagationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
