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
from ..models.action_create_transit_gateway_route_request import (
    ActionCreateTransitGatewayRouteRequest,
    ActionCreateTransitGatewayRouteRequestDict,
)
from ..models.action_delete_transit_gateway_route_request import (
    ActionDeleteTransitGatewayRouteRequest,
    ActionDeleteTransitGatewayRouteRequestDict,
)
from ..models.action_export_transit_gateway_routes_request import (
    ActionExportTransitGatewayRoutesRequest,
    ActionExportTransitGatewayRoutesRequestDict,
)
from ..models.action_search_transit_gateway_routes_request import (
    ActionSearchTransitGatewayRoutesRequest,
    ActionSearchTransitGatewayRoutesRequestDict,
)
from ..server.server import Server


class TransitGatewayRouteApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayRouteApiWithRawResponse(client, server, auth)

    def create_transit_gateway_route(
        self,
        body: ActionCreateTransitGatewayRouteRequest | ActionCreateTransitGatewayRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a static route for the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_transit_gateway_route(body, request_options=request_options))

    def delete_transit_gateway_route(
        self,
        body: ActionDeleteTransitGatewayRouteRequest | ActionDeleteTransitGatewayRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified route from the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_transit_gateway_route(body, request_options=request_options))

    def export_transit_gateway_routes(
        self,
        body: ActionExportTransitGatewayRoutesRequest | ActionExportTransitGatewayRoutesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Exports routes from the specified transit gateway route table to the specified S3 bucket. By default, all
        routes are exported. Alternatively, you can filter by CIDR range. The routes are saved to the specified bucket
        in a JSON file. For more information, see Export route tables to Amazon S3 in the Amazon Web Services Transit
        Gateways Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.export_transit_gateway_routes(body, request_options=request_options))

    def search_transit_gateway_routes(
        self,
        body: ActionSearchTransitGatewayRoutesRequest | ActionSearchTransitGatewayRoutesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Searches for routes in the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.search_transit_gateway_routes(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TransitGatewayRouteApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayRouteApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayRouteApiWithRawResponse(client, server, auth)

    async def create_transit_gateway_route(
        self,
        body: ActionCreateTransitGatewayRouteRequest | ActionCreateTransitGatewayRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a static route for the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_transit_gateway_route(body, request_options=request_options))

    async def delete_transit_gateway_route(
        self,
        body: ActionDeleteTransitGatewayRouteRequest | ActionDeleteTransitGatewayRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified route from the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_transit_gateway_route(body, request_options=request_options))

    async def export_transit_gateway_routes(
        self,
        body: ActionExportTransitGatewayRoutesRequest | ActionExportTransitGatewayRoutesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Exports routes from the specified transit gateway route table to the specified S3 bucket. By default, all
        routes are exported. Alternatively, you can filter by CIDR range. The routes are saved to the specified bucket
        in a JSON file. For more information, see Export route tables to Amazon S3 in the Amazon Web Services Transit
        Gateways Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.export_transit_gateway_routes(body, request_options=request_options)
        )

    async def search_transit_gateway_routes(
        self,
        body: ActionSearchTransitGatewayRoutesRequest | ActionSearchTransitGatewayRoutesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Searches for routes in the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.search_transit_gateway_routes(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayRouteApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayRouteApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_transit_gateway_route(
        self,
        body: ActionCreateTransitGatewayRouteRequest | ActionCreateTransitGatewayRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a static route for the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTransitGatewayRouteRequest | ActionCreateTransitGatewayRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_route(
        self,
        body: ActionDeleteTransitGatewayRouteRequest | ActionDeleteTransitGatewayRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified route from the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTransitGatewayRouteRequest | ActionDeleteTransitGatewayRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def export_transit_gateway_routes(
        self,
        body: ActionExportTransitGatewayRoutesRequest | ActionExportTransitGatewayRoutesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Exports routes from the specified transit gateway route table to the specified S3 bucket. By default, all
        routes are exported. Alternatively, you can filter by CIDR range. The routes are saved to the specified bucket
        in a JSON file. For more information, see Export route tables to Amazon S3 in the Amazon Web Services Transit
        Gateways Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExportTransitGatewayRoutes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionExportTransitGatewayRoutesRequest | ActionExportTransitGatewayRoutesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def search_transit_gateway_routes(
        self,
        body: ActionSearchTransitGatewayRoutesRequest | ActionSearchTransitGatewayRoutesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Searches for routes in the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SearchTransitGatewayRoutes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSearchTransitGatewayRoutesRequest | ActionSearchTransitGatewayRoutesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayRouteApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_transit_gateway_route(
        self,
        body: ActionCreateTransitGatewayRouteRequest | ActionCreateTransitGatewayRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a static route for the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTransitGatewayRouteRequest | ActionCreateTransitGatewayRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_route(
        self,
        body: ActionDeleteTransitGatewayRouteRequest | ActionDeleteTransitGatewayRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified route from the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTransitGatewayRouteRequest | ActionDeleteTransitGatewayRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def export_transit_gateway_routes(
        self,
        body: ActionExportTransitGatewayRoutesRequest | ActionExportTransitGatewayRoutesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Exports routes from the specified transit gateway route table to the specified S3 bucket. By default, all
        routes are exported. Alternatively, you can filter by CIDR range. The routes are saved to the specified bucket
        in a JSON file. For more information, see Export route tables to Amazon S3 in the Amazon Web Services Transit
        Gateways Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExportTransitGatewayRoutes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionExportTransitGatewayRoutesRequest | ActionExportTransitGatewayRoutesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def search_transit_gateway_routes(
        self,
        body: ActionSearchTransitGatewayRoutesRequest | ActionSearchTransitGatewayRoutesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Searches for routes in the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SearchTransitGatewayRoutes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSearchTransitGatewayRoutesRequest | ActionSearchTransitGatewayRoutesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
