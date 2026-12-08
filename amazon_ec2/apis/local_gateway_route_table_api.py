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
from ..models.action_create_local_gateway_route_table_request import (
    ActionCreateLocalGatewayRouteTableRequest,
    ActionCreateLocalGatewayRouteTableRequestDict,
)
from ..models.action_delete_local_gateway_route_table_request import (
    ActionDeleteLocalGatewayRouteTableRequest,
    ActionDeleteLocalGatewayRouteTableRequestDict,
)
from ..models.action_describe_local_gateway_route_tables_request import (
    ActionDescribeLocalGatewayRouteTablesRequest,
    ActionDescribeLocalGatewayRouteTablesRequestDict,
)
from ..server.server import Server


class LocalGatewayRouteTableApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocalGatewayRouteTableApiWithRawResponse(client, server, auth)

    def create_local_gateway_route_table(
        self,
        body: ActionCreateLocalGatewayRouteTableRequest | ActionCreateLocalGatewayRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_local_gateway_route_table(body, request_options=request_options))

    def delete_local_gateway_route_table(
        self,
        body: ActionDeleteLocalGatewayRouteTableRequest | ActionDeleteLocalGatewayRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_local_gateway_route_table(body, request_options=request_options))

    def describe_local_gateway_route_tables(
        self,
        body: ActionDescribeLocalGatewayRouteTablesRequest | ActionDescribeLocalGatewayRouteTablesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more local gateway route tables. By default, all local gateway route tables are described.
        Alternatively, you can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_local_gateway_route_tables(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LocalGatewayRouteTableApiWithRawResponse:
        return self._with_raw_response


class AsyncLocalGatewayRouteTableApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocalGatewayRouteTableApiWithRawResponse(client, server, auth)

    async def create_local_gateway_route_table(
        self,
        body: ActionCreateLocalGatewayRouteTableRequest | ActionCreateLocalGatewayRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_local_gateway_route_table(body, request_options=request_options)
        )

    async def delete_local_gateway_route_table(
        self,
        body: ActionDeleteLocalGatewayRouteTableRequest | ActionDeleteLocalGatewayRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_local_gateway_route_table(body, request_options=request_options)
        )

    async def describe_local_gateway_route_tables(
        self,
        body: ActionDescribeLocalGatewayRouteTablesRequest | ActionDescribeLocalGatewayRouteTablesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more local gateway route tables. By default, all local gateway route tables are described.
        Alternatively, you can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_local_gateway_route_tables(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLocalGatewayRouteTableApiWithRawResponse:
        return self._with_raw_response


class LocalGatewayRouteTableApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_local_gateway_route_table(
        self,
        body: ActionCreateLocalGatewayRouteTableRequest | ActionCreateLocalGatewayRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLocalGatewayRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLocalGatewayRouteTableRequest | ActionCreateLocalGatewayRouteTableRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_local_gateway_route_table(
        self,
        body: ActionDeleteLocalGatewayRouteTableRequest | ActionDeleteLocalGatewayRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLocalGatewayRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLocalGatewayRouteTableRequest | ActionDeleteLocalGatewayRouteTableRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_local_gateway_route_tables(
        self,
        body: ActionDescribeLocalGatewayRouteTablesRequest | ActionDescribeLocalGatewayRouteTablesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more local gateway route tables. By default, all local gateway route tables are described.
        Alternatively, you can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLocalGatewayRouteTables"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLocalGatewayRouteTablesRequest | ActionDescribeLocalGatewayRouteTablesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncLocalGatewayRouteTableApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_local_gateway_route_table(
        self,
        body: ActionCreateLocalGatewayRouteTableRequest | ActionCreateLocalGatewayRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLocalGatewayRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLocalGatewayRouteTableRequest | ActionCreateLocalGatewayRouteTableRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_local_gateway_route_table(
        self,
        body: ActionDeleteLocalGatewayRouteTableRequest | ActionDeleteLocalGatewayRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLocalGatewayRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLocalGatewayRouteTableRequest | ActionDeleteLocalGatewayRouteTableRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_local_gateway_route_tables(
        self,
        body: ActionDescribeLocalGatewayRouteTablesRequest | ActionDescribeLocalGatewayRouteTablesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more local gateway route tables. By default, all local gateway route tables are described.
        Alternatively, you can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLocalGatewayRouteTables"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLocalGatewayRouteTablesRequest | ActionDescribeLocalGatewayRouteTablesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
