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
from ..models.action_create_local_gateway_route_request import (
    ActionCreateLocalGatewayRouteRequest,
    ActionCreateLocalGatewayRouteRequestDict,
)
from ..models.action_delete_local_gateway_route_request import (
    ActionDeleteLocalGatewayRouteRequest,
    ActionDeleteLocalGatewayRouteRequestDict,
)
from ..models.action_modify_local_gateway_route_request import (
    ActionModifyLocalGatewayRouteRequest,
    ActionModifyLocalGatewayRouteRequestDict,
)
from ..models.action_search_local_gateway_routes_request import (
    ActionSearchLocalGatewayRoutesRequest,
    ActionSearchLocalGatewayRoutesRequestDict,
)
from ..server.server import Server


class LocalGatewayRouteApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocalGatewayRouteApiWithRawResponse(client, server, auth)

    def create_local_gateway_route(
        self,
        body: ActionCreateLocalGatewayRouteRequest | ActionCreateLocalGatewayRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a static route for the specified local gateway route table. You must specify one of the following
        targets: LocalGatewayVirtualInterfaceGroupId NetworkInterfaceId

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_local_gateway_route(body, request_options=request_options))

    def delete_local_gateway_route(
        self,
        body: ActionDeleteLocalGatewayRouteRequest | ActionDeleteLocalGatewayRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified route from the specified local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_local_gateway_route(body, request_options=request_options))

    def modify_local_gateway_route(
        self,
        body: ActionModifyLocalGatewayRouteRequest | ActionModifyLocalGatewayRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified local gateway route.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_local_gateway_route(body, request_options=request_options))

    def search_local_gateway_routes(
        self,
        body: ActionSearchLocalGatewayRoutesRequest | ActionSearchLocalGatewayRoutesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Searches for routes in the specified local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.search_local_gateway_routes(body, request_options=request_options))

    @property
    def with_raw_response(self) -> LocalGatewayRouteApiWithRawResponse:
        return self._with_raw_response


class AsyncLocalGatewayRouteApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocalGatewayRouteApiWithRawResponse(client, server, auth)

    async def create_local_gateway_route(
        self,
        body: ActionCreateLocalGatewayRouteRequest | ActionCreateLocalGatewayRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a static route for the specified local gateway route table. You must specify one of the following
        targets: LocalGatewayVirtualInterfaceGroupId NetworkInterfaceId

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_local_gateway_route(body, request_options=request_options))

    async def delete_local_gateway_route(
        self,
        body: ActionDeleteLocalGatewayRouteRequest | ActionDeleteLocalGatewayRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified route from the specified local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_local_gateway_route(body, request_options=request_options))

    async def modify_local_gateway_route(
        self,
        body: ActionModifyLocalGatewayRouteRequest | ActionModifyLocalGatewayRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified local gateway route.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_local_gateway_route(body, request_options=request_options))

    async def search_local_gateway_routes(
        self,
        body: ActionSearchLocalGatewayRoutesRequest | ActionSearchLocalGatewayRoutesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Searches for routes in the specified local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.search_local_gateway_routes(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLocalGatewayRouteApiWithRawResponse:
        return self._with_raw_response


class LocalGatewayRouteApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_local_gateway_route(
        self,
        body: ActionCreateLocalGatewayRouteRequest | ActionCreateLocalGatewayRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a static route for the specified local gateway route table. You must specify one of the following
        targets: LocalGatewayVirtualInterfaceGroupId NetworkInterfaceId

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLocalGatewayRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLocalGatewayRouteRequest | ActionCreateLocalGatewayRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_local_gateway_route(
        self,
        body: ActionDeleteLocalGatewayRouteRequest | ActionDeleteLocalGatewayRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified route from the specified local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLocalGatewayRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLocalGatewayRouteRequest | ActionDeleteLocalGatewayRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_local_gateway_route(
        self,
        body: ActionModifyLocalGatewayRouteRequest | ActionModifyLocalGatewayRouteRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified local gateway route.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyLocalGatewayRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyLocalGatewayRouteRequest | ActionModifyLocalGatewayRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def search_local_gateway_routes(
        self,
        body: ActionSearchLocalGatewayRoutesRequest | ActionSearchLocalGatewayRoutesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Searches for routes in the specified local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SearchLocalGatewayRoutes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSearchLocalGatewayRoutesRequest | ActionSearchLocalGatewayRoutesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncLocalGatewayRouteApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_local_gateway_route(
        self,
        body: ActionCreateLocalGatewayRouteRequest | ActionCreateLocalGatewayRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a static route for the specified local gateway route table. You must specify one of the following
        targets: LocalGatewayVirtualInterfaceGroupId NetworkInterfaceId

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLocalGatewayRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLocalGatewayRouteRequest | ActionCreateLocalGatewayRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_local_gateway_route(
        self,
        body: ActionDeleteLocalGatewayRouteRequest | ActionDeleteLocalGatewayRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified route from the specified local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLocalGatewayRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLocalGatewayRouteRequest | ActionDeleteLocalGatewayRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_local_gateway_route(
        self,
        body: ActionModifyLocalGatewayRouteRequest | ActionModifyLocalGatewayRouteRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified local gateway route.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyLocalGatewayRoute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyLocalGatewayRouteRequest | ActionModifyLocalGatewayRouteRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def search_local_gateway_routes(
        self,
        body: ActionSearchLocalGatewayRoutesRequest | ActionSearchLocalGatewayRoutesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Searches for routes in the specified local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SearchLocalGatewayRoutes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSearchLocalGatewayRoutesRequest | ActionSearchLocalGatewayRoutesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
