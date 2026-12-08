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
from ..models.action_associate_route_table_request import (
    ActionAssociateRouteTableRequest,
    ActionAssociateRouteTableRequestDict,
)
from ..models.action_create_route_table_request import ActionCreateRouteTableRequest, ActionCreateRouteTableRequestDict
from ..models.action_delete_route_table_request import ActionDeleteRouteTableRequest, ActionDeleteRouteTableRequestDict
from ..models.action_describe_route_tables_request import (
    ActionDescribeRouteTablesRequest,
    ActionDescribeRouteTablesRequestDict,
)
from ..models.action_disassociate_route_table_request import (
    ActionDisassociateRouteTableRequest,
    ActionDisassociateRouteTableRequestDict,
)
from ..server.server import Server


class RouteTableApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RouteTableApiWithRawResponse(client, server, auth)

    def associate_route_table(
        self,
        body: ActionAssociateRouteTableRequest | ActionAssociateRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a subnet in your VPC or an internet gateway or virtual private gateway attached to your VPC with a
        route table in your VPC. This association causes traffic from the subnet or gateway to be routed according to
        the routes in the route table. The action returns an association ID, which you need in order to disassociate the
        route table later. A route table can be associated with multiple subnets. For more information, see Route tables
        in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_route_table(body, request_options=request_options))

    def create_route_table(
        self,
        body: ActionCreateRouteTableRequest | ActionCreateRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a route table for the specified VPC. After you create a route table, you can add routes and associate
        the table with a subnet. For more information, see Route tables in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_route_table(body, request_options=request_options))

    def delete_route_table(
        self,
        body: ActionDeleteRouteTableRequest | ActionDeleteRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified route table. You must disassociate the route table from any subnets before you can
        delete it. You can't delete the main route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_route_table(body, request_options=request_options))

    def describe_route_tables(
        self,
        body: ActionDescribeRouteTablesRequest | ActionDescribeRouteTablesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your route tables. The default is to describe all your route tables. Alternatively, you can specify
        specific route table IDs or filter the results to include only the route tables that match specific criteria.
        Each subnet in your VPC must be associated with a route table. If a subnet is not explicitly associated with any
        route table, it is implicitly associated with the main route table. This command does not return the subnet ID
        for implicit associations. For more information, see Route tables in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_route_tables(body, request_options=request_options))

    def disassociate_route_table(
        self,
        body: ActionDisassociateRouteTableRequest | ActionDisassociateRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a subnet or gateway from a route table. After you perform this action, the subnet no longer
        uses the routes in the route table. Instead, it uses the routes in the VPC's main route table. For more
        information about route tables, see Route tables in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disassociate_route_table(body, request_options=request_options))

    @property
    def with_raw_response(self) -> RouteTableApiWithRawResponse:
        return self._with_raw_response


class AsyncRouteTableApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRouteTableApiWithRawResponse(client, server, auth)

    async def associate_route_table(
        self,
        body: ActionAssociateRouteTableRequest | ActionAssociateRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a subnet in your VPC or an internet gateway or virtual private gateway attached to your VPC with a
        route table in your VPC. This association causes traffic from the subnet or gateway to be routed according to
        the routes in the route table. The action returns an association ID, which you need in order to disassociate the
        route table later. A route table can be associated with multiple subnets. For more information, see Route tables
        in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.associate_route_table(body, request_options=request_options))

    async def create_route_table(
        self,
        body: ActionCreateRouteTableRequest | ActionCreateRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a route table for the specified VPC. After you create a route table, you can add routes and associate
        the table with a subnet. For more information, see Route tables in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_route_table(body, request_options=request_options))

    async def delete_route_table(
        self,
        body: ActionDeleteRouteTableRequest | ActionDeleteRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified route table. You must disassociate the route table from any subnets before you can
        delete it. You can't delete the main route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_route_table(body, request_options=request_options))

    async def describe_route_tables(
        self,
        body: ActionDescribeRouteTablesRequest | ActionDescribeRouteTablesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your route tables. The default is to describe all your route tables. Alternatively, you can specify
        specific route table IDs or filter the results to include only the route tables that match specific criteria.
        Each subnet in your VPC must be associated with a route table. If a subnet is not explicitly associated with any
        route table, it is implicitly associated with the main route table. This command does not return the subnet ID
        for implicit associations. For more information, see Route tables in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_route_tables(body, request_options=request_options))

    async def disassociate_route_table(
        self,
        body: ActionDisassociateRouteTableRequest | ActionDisassociateRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a subnet or gateway from a route table. After you perform this action, the subnet no longer
        uses the routes in the route table. Instead, it uses the routes in the VPC's main route table. For more
        information about route tables, see Route tables in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disassociate_route_table(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRouteTableApiWithRawResponse:
        return self._with_raw_response


class RouteTableApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_route_table(
        self,
        body: ActionAssociateRouteTableRequest | ActionAssociateRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates a subnet in your VPC or an internet gateway or virtual private gateway attached to your VPC with a
        route table in your VPC. This association causes traffic from the subnet or gateway to be routed according to
        the routes in the route table. The action returns an association ID, which you need in order to disassociate the
        route table later. A route table can be associated with multiple subnets. For more information, see Route tables
        in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateRouteTableRequest | ActionAssociateRouteTableRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_route_table(
        self,
        body: ActionCreateRouteTableRequest | ActionCreateRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a route table for the specified VPC. After you create a route table, you can add routes and associate
        the table with a subnet. For more information, see Route tables in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateRouteTableRequest | ActionCreateRouteTableRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_route_table(
        self,
        body: ActionDeleteRouteTableRequest | ActionDeleteRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified route table. You must disassociate the route table from any subnets before you can
        delete it. You can't delete the main route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteRouteTableRequest | ActionDeleteRouteTableRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_route_tables(
        self,
        body: ActionDescribeRouteTablesRequest | ActionDescribeRouteTablesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your route tables. The default is to describe all your route tables. Alternatively, you can specify
        specific route table IDs or filter the results to include only the route tables that match specific criteria.
        Each subnet in your VPC must be associated with a route table. If a subnet is not explicitly associated with any
        route table, it is implicitly associated with the main route table. This command does not return the subnet ID
        for implicit associations. For more information, see Route tables in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeRouteTables"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeRouteTablesRequest | ActionDescribeRouteTablesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disassociate_route_table(
        self,
        body: ActionDisassociateRouteTableRequest | ActionDisassociateRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates a subnet or gateway from a route table. After you perform this action, the subnet no longer
        uses the routes in the route table. Instead, it uses the routes in the VPC's main route table. For more
        information about route tables, see Route tables in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisassociateRouteTableRequest | ActionDisassociateRouteTableRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncRouteTableApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_route_table(
        self,
        body: ActionAssociateRouteTableRequest | ActionAssociateRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates a subnet in your VPC or an internet gateway or virtual private gateway attached to your VPC with a
        route table in your VPC. This association causes traffic from the subnet or gateway to be routed according to
        the routes in the route table. The action returns an association ID, which you need in order to disassociate the
        route table later. A route table can be associated with multiple subnets. For more information, see Route tables
        in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateRouteTableRequest | ActionAssociateRouteTableRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_route_table(
        self,
        body: ActionCreateRouteTableRequest | ActionCreateRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a route table for the specified VPC. After you create a route table, you can add routes and associate
        the table with a subnet. For more information, see Route tables in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateRouteTableRequest | ActionCreateRouteTableRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_route_table(
        self,
        body: ActionDeleteRouteTableRequest | ActionDeleteRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified route table. You must disassociate the route table from any subnets before you can
        delete it. You can't delete the main route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteRouteTableRequest | ActionDeleteRouteTableRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_route_tables(
        self,
        body: ActionDescribeRouteTablesRequest | ActionDescribeRouteTablesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your route tables. The default is to describe all your route tables. Alternatively, you can specify
        specific route table IDs or filter the results to include only the route tables that match specific criteria.
        Each subnet in your VPC must be associated with a route table. If a subnet is not explicitly associated with any
        route table, it is implicitly associated with the main route table. This command does not return the subnet ID
        for implicit associations. For more information, see Route tables in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeRouteTables"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeRouteTablesRequest | ActionDescribeRouteTablesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disassociate_route_table(
        self,
        body: ActionDisassociateRouteTableRequest | ActionDisassociateRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates a subnet or gateway from a route table. After you perform this action, the subnet no longer
        uses the routes in the route table. Instead, it uses the routes in the VPC's main route table. For more
        information about route tables, see Route tables in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisassociateRouteTableRequest | ActionDisassociateRouteTableRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
