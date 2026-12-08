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
from ..models.action_associate_route_server_request import (
    ActionAssociateRouteServerRequest,
    ActionAssociateRouteServerRequestDict,
)
from ..models.action_create_route_server_request import (
    ActionCreateRouteServerRequest,
    ActionCreateRouteServerRequestDict,
)
from ..models.action_delete_route_server_request import (
    ActionDeleteRouteServerRequest,
    ActionDeleteRouteServerRequestDict,
)
from ..models.action_describe_route_servers_request import (
    ActionDescribeRouteServersRequest,
    ActionDescribeRouteServersRequestDict,
)
from ..models.action_disassociate_route_server_request import (
    ActionDisassociateRouteServerRequest,
    ActionDisassociateRouteServerRequestDict,
)
from ..models.action_modify_route_server_request import (
    ActionModifyRouteServerRequest,
    ActionModifyRouteServerRequestDict,
)
from ..server.server import Server


class RouteServerApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RouteServerApiWithRawResponse(client, server, auth)

    def associate_route_server(
        self,
        body: ActionAssociateRouteServerRequest | ActionAssociateRouteServerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a route server with a VPC to enable dynamic route updates. A route server association is the
        connection established between a route server and a VPC. For more information see Dynamic routing in your VPC
        with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_route_server(body, request_options=request_options))

    def create_route_server(
        self,
        body: ActionCreateRouteServerRequest | ActionCreateRouteServerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new route server to manage dynamic routing in a VPC. Amazon VPC Route Server simplifies routing for
        traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route
        Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to
        achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a
        VPC, which increases the manageability of VPC routing and interoperability with third-party workloads. Route
        server supports the follow route table types: VPC route tables not associated with subnets Subnet route tables
        Internet gateway route tables Route server does not support route tables associated with virtual private
        gateways. To propagate routes into a transit gateway route table, use Transit Gateway Connect. For more
        information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_route_server(body, request_options=request_options))

    def delete_route_server(
        self,
        body: ActionDeleteRouteServerRequest | ActionDeleteRouteServerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified route server. Amazon VPC Route Server simplifies routing for traffic between workloads
        that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically
        updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault
        tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases
        the manageability of VPC routing and interoperability with third-party workloads. Route server supports the
        follow route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway
        route tables Route server does not support route tables associated with virtual private gateways. To propagate
        routes into a transit gateway route table, use Transit Gateway Connect. For more information see Dynamic routing
        in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_route_server(body, request_options=request_options))

    def describe_route_servers(
        self,
        body: ActionDescribeRouteServersRequest | ActionDescribeRouteServersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more route servers. Amazon VPC Route Server simplifies routing for traffic between workloads
        that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically
        updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault
        tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases
        the manageability of VPC routing and interoperability with third-party workloads. Route server supports the
        follow route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway
        route tables Route server does not support route tables associated with virtual private gateways. To propagate
        routes into a transit gateway route table, use Transit Gateway Connect. For more information see Dynamic routing
        in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_route_servers(body, request_options=request_options))

    def disassociate_route_server(
        self,
        body: ActionDisassociateRouteServerRequest | ActionDisassociateRouteServerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a route server from a VPC. A route server association is the connection established between a
        route server and a VPC. For more information see Dynamic routing in your VPC with VPC Route Server in the Amazon
        VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disassociate_route_server(body, request_options=request_options))

    def modify_route_server(
        self,
        body: ActionModifyRouteServerRequest | ActionModifyRouteServerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the configuration of an existing route server. Amazon VPC Route Server simplifies routing for
        traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route
        Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to
        achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a
        VPC, which increases the manageability of VPC routing and interoperability with third-party workloads. Route
        server supports the follow route table types: VPC route tables not associated with subnets Subnet route tables
        Internet gateway route tables Route server does not support route tables associated with virtual private
        gateways. To propagate routes into a transit gateway route table, use Transit Gateway Connect. For more
        information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_route_server(body, request_options=request_options))

    @property
    def with_raw_response(self) -> RouteServerApiWithRawResponse:
        return self._with_raw_response


class AsyncRouteServerApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRouteServerApiWithRawResponse(client, server, auth)

    async def associate_route_server(
        self,
        body: ActionAssociateRouteServerRequest | ActionAssociateRouteServerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a route server with a VPC to enable dynamic route updates. A route server association is the
        connection established between a route server and a VPC. For more information see Dynamic routing in your VPC
        with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.associate_route_server(body, request_options=request_options))

    async def create_route_server(
        self,
        body: ActionCreateRouteServerRequest | ActionCreateRouteServerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new route server to manage dynamic routing in a VPC. Amazon VPC Route Server simplifies routing for
        traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route
        Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to
        achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a
        VPC, which increases the manageability of VPC routing and interoperability with third-party workloads. Route
        server supports the follow route table types: VPC route tables not associated with subnets Subnet route tables
        Internet gateway route tables Route server does not support route tables associated with virtual private
        gateways. To propagate routes into a transit gateway route table, use Transit Gateway Connect. For more
        information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_route_server(body, request_options=request_options))

    async def delete_route_server(
        self,
        body: ActionDeleteRouteServerRequest | ActionDeleteRouteServerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified route server. Amazon VPC Route Server simplifies routing for traffic between workloads
        that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically
        updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault
        tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases
        the manageability of VPC routing and interoperability with third-party workloads. Route server supports the
        follow route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway
        route tables Route server does not support route tables associated with virtual private gateways. To propagate
        routes into a transit gateway route table, use Transit Gateway Connect. For more information see Dynamic routing
        in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_route_server(body, request_options=request_options))

    async def describe_route_servers(
        self,
        body: ActionDescribeRouteServersRequest | ActionDescribeRouteServersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more route servers. Amazon VPC Route Server simplifies routing for traffic between workloads
        that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically
        updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault
        tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases
        the manageability of VPC routing and interoperability with third-party workloads. Route server supports the
        follow route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway
        route tables Route server does not support route tables associated with virtual private gateways. To propagate
        routes into a transit gateway route table, use Transit Gateway Connect. For more information see Dynamic routing
        in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_route_servers(body, request_options=request_options))

    async def disassociate_route_server(
        self,
        body: ActionDisassociateRouteServerRequest | ActionDisassociateRouteServerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a route server from a VPC. A route server association is the connection established between a
        route server and a VPC. For more information see Dynamic routing in your VPC with VPC Route Server in the Amazon
        VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disassociate_route_server(body, request_options=request_options))

    async def modify_route_server(
        self,
        body: ActionModifyRouteServerRequest | ActionModifyRouteServerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the configuration of an existing route server. Amazon VPC Route Server simplifies routing for
        traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route
        Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to
        achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a
        VPC, which increases the manageability of VPC routing and interoperability with third-party workloads. Route
        server supports the follow route table types: VPC route tables not associated with subnets Subnet route tables
        Internet gateway route tables Route server does not support route tables associated with virtual private
        gateways. To propagate routes into a transit gateway route table, use Transit Gateway Connect. For more
        information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_route_server(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRouteServerApiWithRawResponse:
        return self._with_raw_response


class RouteServerApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_route_server(
        self,
        body: ActionAssociateRouteServerRequest | ActionAssociateRouteServerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates a route server with a VPC to enable dynamic route updates. A route server association is the
        connection established between a route server and a VPC. For more information see Dynamic routing in your VPC
        with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateRouteServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateRouteServerRequest | ActionAssociateRouteServerRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_route_server(
        self,
        body: ActionCreateRouteServerRequest | ActionCreateRouteServerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a new route server to manage dynamic routing in a VPC. Amazon VPC Route Server simplifies routing for
        traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route
        Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to
        achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a
        VPC, which increases the manageability of VPC routing and interoperability with third-party workloads. Route
        server supports the follow route table types: VPC route tables not associated with subnets Subnet route tables
        Internet gateway route tables Route server does not support route tables associated with virtual private
        gateways. To propagate routes into a transit gateway route table, use Transit Gateway Connect. For more
        information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateRouteServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateRouteServerRequest | ActionCreateRouteServerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_route_server(
        self,
        body: ActionDeleteRouteServerRequest | ActionDeleteRouteServerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified route server. Amazon VPC Route Server simplifies routing for traffic between workloads
        that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically
        updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault
        tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases
        the manageability of VPC routing and interoperability with third-party workloads. Route server supports the
        follow route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway
        route tables Route server does not support route tables associated with virtual private gateways. To propagate
        routes into a transit gateway route table, use Transit Gateway Connect. For more information see Dynamic routing
        in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRouteServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteRouteServerRequest | ActionDeleteRouteServerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_route_servers(
        self,
        body: ActionDescribeRouteServersRequest | ActionDescribeRouteServersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more route servers. Amazon VPC Route Server simplifies routing for traffic between workloads
        that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically
        updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault
        tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases
        the manageability of VPC routing and interoperability with third-party workloads. Route server supports the
        follow route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway
        route tables Route server does not support route tables associated with virtual private gateways. To propagate
        routes into a transit gateway route table, use Transit Gateway Connect. For more information see Dynamic routing
        in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeRouteServers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeRouteServersRequest | ActionDescribeRouteServersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disassociate_route_server(
        self,
        body: ActionDisassociateRouteServerRequest | ActionDisassociateRouteServerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates a route server from a VPC. A route server association is the connection established between a
        route server and a VPC. For more information see Dynamic routing in your VPC with VPC Route Server in the Amazon
        VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateRouteServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisassociateRouteServerRequest | ActionDisassociateRouteServerRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_route_server(
        self,
        body: ActionModifyRouteServerRequest | ActionModifyRouteServerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the configuration of an existing route server. Amazon VPC Route Server simplifies routing for
        traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route
        Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to
        achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a
        VPC, which increases the manageability of VPC routing and interoperability with third-party workloads. Route
        server supports the follow route table types: VPC route tables not associated with subnets Subnet route tables
        Internet gateway route tables Route server does not support route tables associated with virtual private
        gateways. To propagate routes into a transit gateway route table, use Transit Gateway Connect. For more
        information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyRouteServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyRouteServerRequest | ActionModifyRouteServerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncRouteServerApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_route_server(
        self,
        body: ActionAssociateRouteServerRequest | ActionAssociateRouteServerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates a route server with a VPC to enable dynamic route updates. A route server association is the
        connection established between a route server and a VPC. For more information see Dynamic routing in your VPC
        with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateRouteServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateRouteServerRequest | ActionAssociateRouteServerRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_route_server(
        self,
        body: ActionCreateRouteServerRequest | ActionCreateRouteServerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a new route server to manage dynamic routing in a VPC. Amazon VPC Route Server simplifies routing for
        traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route
        Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to
        achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a
        VPC, which increases the manageability of VPC routing and interoperability with third-party workloads. Route
        server supports the follow route table types: VPC route tables not associated with subnets Subnet route tables
        Internet gateway route tables Route server does not support route tables associated with virtual private
        gateways. To propagate routes into a transit gateway route table, use Transit Gateway Connect. For more
        information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateRouteServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateRouteServerRequest | ActionCreateRouteServerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_route_server(
        self,
        body: ActionDeleteRouteServerRequest | ActionDeleteRouteServerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified route server. Amazon VPC Route Server simplifies routing for traffic between workloads
        that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically
        updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault
        tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases
        the manageability of VPC routing and interoperability with third-party workloads. Route server supports the
        follow route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway
        route tables Route server does not support route tables associated with virtual private gateways. To propagate
        routes into a transit gateway route table, use Transit Gateway Connect. For more information see Dynamic routing
        in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRouteServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteRouteServerRequest | ActionDeleteRouteServerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_route_servers(
        self,
        body: ActionDescribeRouteServersRequest | ActionDescribeRouteServersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more route servers. Amazon VPC Route Server simplifies routing for traffic between workloads
        that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically
        updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault
        tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases
        the manageability of VPC routing and interoperability with third-party workloads. Route server supports the
        follow route table types: VPC route tables not associated with subnets Subnet route tables Internet gateway
        route tables Route server does not support route tables associated with virtual private gateways. To propagate
        routes into a transit gateway route table, use Transit Gateway Connect. For more information see Dynamic routing
        in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeRouteServers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeRouteServersRequest | ActionDescribeRouteServersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disassociate_route_server(
        self,
        body: ActionDisassociateRouteServerRequest | ActionDisassociateRouteServerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates a route server from a VPC. A route server association is the connection established between a
        route server and a VPC. For more information see Dynamic routing in your VPC with VPC Route Server in the Amazon
        VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateRouteServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisassociateRouteServerRequest | ActionDisassociateRouteServerRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_route_server(
        self,
        body: ActionModifyRouteServerRequest | ActionModifyRouteServerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the configuration of an existing route server. Amazon VPC Route Server simplifies routing for
        traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route
        Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to
        achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a
        VPC, which increases the manageability of VPC routing and interoperability with third-party workloads. Route
        server supports the follow route table types: VPC route tables not associated with subnets Subnet route tables
        Internet gateway route tables Route server does not support route tables associated with virtual private
        gateways. To propagate routes into a transit gateway route table, use Transit Gateway Connect. For more
        information see Dynamic routing in your VPC with VPC Route Server in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyRouteServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyRouteServerRequest | ActionModifyRouteServerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
