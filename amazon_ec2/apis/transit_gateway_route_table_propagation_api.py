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
from ..models.action_disable_transit_gateway_route_table_propagation_request import (
    ActionDisableTransitGatewayRouteTablePropagationRequest,
    ActionDisableTransitGatewayRouteTablePropagationRequestDict,
)
from ..models.action_enable_transit_gateway_route_table_propagation_request import (
    ActionEnableTransitGatewayRouteTablePropagationRequest,
    ActionEnableTransitGatewayRouteTablePropagationRequestDict,
)
from ..models.action_get_transit_gateway_route_table_propagations_request import (
    ActionGetTransitGatewayRouteTablePropagationsRequest,
    ActionGetTransitGatewayRouteTablePropagationsRequestDict,
)
from ..server.server import Server


class TransitGatewayRouteTablePropagationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayRouteTablePropagationApiWithRawResponse(client, server, auth)

    def disable_transit_gateway_route_table_propagation(
        self,
        body: (
            ActionDisableTransitGatewayRouteTablePropagationRequest
            | ActionDisableTransitGatewayRouteTablePropagationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables the specified resource attachment from propagating routes to the specified propagation route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disable_transit_gateway_route_table_propagation(
                body, request_options=request_options
            ),
        )

    def enable_transit_gateway_route_table_propagation(
        self,
        body: (
            ActionEnableTransitGatewayRouteTablePropagationRequest
            | ActionEnableTransitGatewayRouteTablePropagationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the specified attachment to propagate routes to the specified propagation route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.enable_transit_gateway_route_table_propagation(
                body, request_options=request_options
            ),
        )

    def get_transit_gateway_route_table_propagations(
        self,
        body: (
            ActionGetTransitGatewayRouteTablePropagationsRequest
            | ActionGetTransitGatewayRouteTablePropagationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the route table propagations for the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_transit_gateway_route_table_propagations(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TransitGatewayRouteTablePropagationApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayRouteTablePropagationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayRouteTablePropagationApiWithRawResponse(client, server, auth)

    async def disable_transit_gateway_route_table_propagation(
        self,
        body: (
            ActionDisableTransitGatewayRouteTablePropagationRequest
            | ActionDisableTransitGatewayRouteTablePropagationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables the specified resource attachment from propagating routes to the specified propagation route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_transit_gateway_route_table_propagation(
                body, request_options=request_options
            ),
        )

    async def enable_transit_gateway_route_table_propagation(
        self,
        body: (
            ActionEnableTransitGatewayRouteTablePropagationRequest
            | ActionEnableTransitGatewayRouteTablePropagationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the specified attachment to propagate routes to the specified propagation route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_transit_gateway_route_table_propagation(
                body, request_options=request_options
            ),
        )

    async def get_transit_gateway_route_table_propagations(
        self,
        body: (
            ActionGetTransitGatewayRouteTablePropagationsRequest
            | ActionGetTransitGatewayRouteTablePropagationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the route table propagations for the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_transit_gateway_route_table_propagations(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayRouteTablePropagationApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayRouteTablePropagationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def disable_transit_gateway_route_table_propagation(
        self,
        body: (
            ActionDisableTransitGatewayRouteTablePropagationRequest
            | ActionDisableTransitGatewayRouteTablePropagationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables the specified resource attachment from propagating routes to the specified propagation route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableTransitGatewayRouteTablePropagation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisableTransitGatewayRouteTablePropagationRequest
                        | ActionDisableTransitGatewayRouteTablePropagationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def enable_transit_gateway_route_table_propagation(
        self,
        body: (
            ActionEnableTransitGatewayRouteTablePropagationRequest
            | ActionEnableTransitGatewayRouteTablePropagationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables the specified attachment to propagate routes to the specified propagation route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableTransitGatewayRouteTablePropagation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionEnableTransitGatewayRouteTablePropagationRequest
                        | ActionEnableTransitGatewayRouteTablePropagationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_transit_gateway_route_table_propagations(
        self,
        body: (
            ActionGetTransitGatewayRouteTablePropagationsRequest
            | ActionGetTransitGatewayRouteTablePropagationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets information about the route table propagations for the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTransitGatewayRouteTablePropagations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetTransitGatewayRouteTablePropagationsRequest
                        | ActionGetTransitGatewayRouteTablePropagationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayRouteTablePropagationApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def disable_transit_gateway_route_table_propagation(
        self,
        body: (
            ActionDisableTransitGatewayRouteTablePropagationRequest
            | ActionDisableTransitGatewayRouteTablePropagationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables the specified resource attachment from propagating routes to the specified propagation route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableTransitGatewayRouteTablePropagation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisableTransitGatewayRouteTablePropagationRequest
                        | ActionDisableTransitGatewayRouteTablePropagationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def enable_transit_gateway_route_table_propagation(
        self,
        body: (
            ActionEnableTransitGatewayRouteTablePropagationRequest
            | ActionEnableTransitGatewayRouteTablePropagationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables the specified attachment to propagate routes to the specified propagation route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableTransitGatewayRouteTablePropagation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionEnableTransitGatewayRouteTablePropagationRequest
                        | ActionEnableTransitGatewayRouteTablePropagationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_transit_gateway_route_table_propagations(
        self,
        body: (
            ActionGetTransitGatewayRouteTablePropagationsRequest
            | ActionGetTransitGatewayRouteTablePropagationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets information about the route table propagations for the specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTransitGatewayRouteTablePropagations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetTransitGatewayRouteTablePropagationsRequest
                        | ActionGetTransitGatewayRouteTablePropagationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
