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
from ..models.action_create_carrier_gateway_request import (
    ActionCreateCarrierGatewayRequest,
    ActionCreateCarrierGatewayRequestDict,
)
from ..models.action_delete_carrier_gateway_request import (
    ActionDeleteCarrierGatewayRequest,
    ActionDeleteCarrierGatewayRequestDict,
)
from ..models.action_describe_carrier_gateways_request import (
    ActionDescribeCarrierGatewaysRequest,
    ActionDescribeCarrierGatewaysRequestDict,
)
from ..server.server import Server


class CarrierGatewayApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CarrierGatewayApiWithRawResponse(client, server, auth)

    def create_carrier_gateway(
        self,
        body: ActionCreateCarrierGatewayRequest | ActionCreateCarrierGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a carrier gateway. For more information about carrier gateways, see Carrier gateways in the Amazon
        Web Services Wavelength Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_carrier_gateway(body, request_options=request_options))

    def delete_carrier_gateway(
        self,
        body: ActionDeleteCarrierGatewayRequest | ActionDeleteCarrierGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a carrier gateway. If you do not delete the route that contains the carrier gateway as the Target,
        the route is a blackhole route. For information about how to delete a route, see DeleteRoute.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_carrier_gateway(body, request_options=request_options))

    def describe_carrier_gateways(
        self,
        body: ActionDescribeCarrierGatewaysRequest | ActionDescribeCarrierGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your carrier gateways.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_carrier_gateways(body, request_options=request_options))

    @property
    def with_raw_response(self) -> CarrierGatewayApiWithRawResponse:
        return self._with_raw_response


class AsyncCarrierGatewayApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCarrierGatewayApiWithRawResponse(client, server, auth)

    async def create_carrier_gateway(
        self,
        body: ActionCreateCarrierGatewayRequest | ActionCreateCarrierGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a carrier gateway. For more information about carrier gateways, see Carrier gateways in the Amazon
        Web Services Wavelength Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_carrier_gateway(body, request_options=request_options))

    async def delete_carrier_gateway(
        self,
        body: ActionDeleteCarrierGatewayRequest | ActionDeleteCarrierGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a carrier gateway. If you do not delete the route that contains the carrier gateway as the Target,
        the route is a blackhole route. For information about how to delete a route, see DeleteRoute.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_carrier_gateway(body, request_options=request_options))

    async def describe_carrier_gateways(
        self,
        body: ActionDescribeCarrierGatewaysRequest | ActionDescribeCarrierGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your carrier gateways.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_carrier_gateways(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCarrierGatewayApiWithRawResponse:
        return self._with_raw_response


class CarrierGatewayApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_carrier_gateway(
        self,
        body: ActionCreateCarrierGatewayRequest | ActionCreateCarrierGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a carrier gateway. For more information about carrier gateways, see Carrier gateways in the Amazon
        Web Services Wavelength Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCarrierGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCarrierGatewayRequest | ActionCreateCarrierGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_carrier_gateway(
        self,
        body: ActionDeleteCarrierGatewayRequest | ActionDeleteCarrierGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a carrier gateway. If you do not delete the route that contains the carrier gateway as the Target,
        the route is a blackhole route. For information about how to delete a route, see DeleteRoute.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCarrierGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteCarrierGatewayRequest | ActionDeleteCarrierGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_carrier_gateways(
        self,
        body: ActionDescribeCarrierGatewaysRequest | ActionDescribeCarrierGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your carrier gateways.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCarrierGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCarrierGatewaysRequest | ActionDescribeCarrierGatewaysRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncCarrierGatewayApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_carrier_gateway(
        self,
        body: ActionCreateCarrierGatewayRequest | ActionCreateCarrierGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a carrier gateway. For more information about carrier gateways, see Carrier gateways in the Amazon
        Web Services Wavelength Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCarrierGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCarrierGatewayRequest | ActionCreateCarrierGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_carrier_gateway(
        self,
        body: ActionDeleteCarrierGatewayRequest | ActionDeleteCarrierGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a carrier gateway. If you do not delete the route that contains the carrier gateway as the Target,
        the route is a blackhole route. For information about how to delete a route, see DeleteRoute.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCarrierGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteCarrierGatewayRequest | ActionDeleteCarrierGatewayRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_carrier_gateways(
        self,
        body: ActionDescribeCarrierGatewaysRequest | ActionDescribeCarrierGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your carrier gateways.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCarrierGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCarrierGatewaysRequest | ActionDescribeCarrierGatewaysRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
