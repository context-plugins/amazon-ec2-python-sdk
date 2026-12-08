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
from ..models.action_create_egress_only_internet_gateway_request import (
    ActionCreateEgressOnlyInternetGatewayRequest,
    ActionCreateEgressOnlyInternetGatewayRequestDict,
)
from ..models.action_delete_egress_only_internet_gateway_request import (
    ActionDeleteEgressOnlyInternetGatewayRequest,
    ActionDeleteEgressOnlyInternetGatewayRequestDict,
)
from ..models.action_describe_egress_only_internet_gateways_request import (
    ActionDescribeEgressOnlyInternetGatewaysRequest,
    ActionDescribeEgressOnlyInternetGatewaysRequestDict,
)
from ..server.server import Server


class EgressOnlyInternetGatewayApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EgressOnlyInternetGatewayApiWithRawResponse(client, server, auth)

    def create_egress_only_internet_gateway(
        self,
        body: ActionCreateEgressOnlyInternetGatewayRequest | ActionCreateEgressOnlyInternetGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """[IPv6 only] Creates an egress-only internet gateway for your VPC. An egress-only internet gateway is used to
        enable outbound communication over IPv6 from instances in your VPC to the internet, and prevents hosts outside
        of your VPC from initiating an IPv6 connection with your instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_egress_only_internet_gateway(body, request_options=request_options)
        )

    def delete_egress_only_internet_gateway(
        self,
        body: ActionDeleteEgressOnlyInternetGatewayRequest | ActionDeleteEgressOnlyInternetGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an egress-only internet gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_egress_only_internet_gateway(body, request_options=request_options)
        )

    def describe_egress_only_internet_gateways(
        self,
        body: ActionDescribeEgressOnlyInternetGatewaysRequest | ActionDescribeEgressOnlyInternetGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your egress-only internet gateways. The default is to describe all your egress-only internet
        gateways. Alternatively, you can specify specific egress-only internet gateway IDs or filter the results to
        include only the egress-only internet gateways that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_egress_only_internet_gateways(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> EgressOnlyInternetGatewayApiWithRawResponse:
        return self._with_raw_response


class AsyncEgressOnlyInternetGatewayApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEgressOnlyInternetGatewayApiWithRawResponse(client, server, auth)

    async def create_egress_only_internet_gateway(
        self,
        body: ActionCreateEgressOnlyInternetGatewayRequest | ActionCreateEgressOnlyInternetGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """[IPv6 only] Creates an egress-only internet gateway for your VPC. An egress-only internet gateway is used to
        enable outbound communication over IPv6 from instances in your VPC to the internet, and prevents hosts outside
        of your VPC from initiating an IPv6 connection with your instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_egress_only_internet_gateway(body, request_options=request_options)
        )

    async def delete_egress_only_internet_gateway(
        self,
        body: ActionDeleteEgressOnlyInternetGatewayRequest | ActionDeleteEgressOnlyInternetGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an egress-only internet gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_egress_only_internet_gateway(body, request_options=request_options)
        )

    async def describe_egress_only_internet_gateways(
        self,
        body: ActionDescribeEgressOnlyInternetGatewaysRequest | ActionDescribeEgressOnlyInternetGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your egress-only internet gateways. The default is to describe all your egress-only internet
        gateways. Alternatively, you can specify specific egress-only internet gateway IDs or filter the results to
        include only the egress-only internet gateways that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_egress_only_internet_gateways(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncEgressOnlyInternetGatewayApiWithRawResponse:
        return self._with_raw_response


class EgressOnlyInternetGatewayApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_egress_only_internet_gateway(
        self,
        body: ActionCreateEgressOnlyInternetGatewayRequest | ActionCreateEgressOnlyInternetGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """[IPv6 only] Creates an egress-only internet gateway for your VPC. An egress-only internet gateway is used to
        enable outbound communication over IPv6 from instances in your VPC to the internet, and prevents hosts outside
        of your VPC from initiating an IPv6 connection with your instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateEgressOnlyInternetGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateEgressOnlyInternetGatewayRequest | ActionCreateEgressOnlyInternetGatewayRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_egress_only_internet_gateway(
        self,
        body: ActionDeleteEgressOnlyInternetGatewayRequest | ActionDeleteEgressOnlyInternetGatewayRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an egress-only internet gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteEgressOnlyInternetGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteEgressOnlyInternetGatewayRequest | ActionDeleteEgressOnlyInternetGatewayRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_egress_only_internet_gateways(
        self,
        body: ActionDescribeEgressOnlyInternetGatewaysRequest | ActionDescribeEgressOnlyInternetGatewaysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your egress-only internet gateways. The default is to describe all your egress-only internet
        gateways. Alternatively, you can specify specific egress-only internet gateway IDs or filter the results to
        include only the egress-only internet gateways that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEgressOnlyInternetGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeEgressOnlyInternetGatewaysRequest
                        | ActionDescribeEgressOnlyInternetGatewaysRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncEgressOnlyInternetGatewayApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_egress_only_internet_gateway(
        self,
        body: ActionCreateEgressOnlyInternetGatewayRequest | ActionCreateEgressOnlyInternetGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """[IPv6 only] Creates an egress-only internet gateway for your VPC. An egress-only internet gateway is used to
        enable outbound communication over IPv6 from instances in your VPC to the internet, and prevents hosts outside
        of your VPC from initiating an IPv6 connection with your instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateEgressOnlyInternetGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateEgressOnlyInternetGatewayRequest | ActionCreateEgressOnlyInternetGatewayRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_egress_only_internet_gateway(
        self,
        body: ActionDeleteEgressOnlyInternetGatewayRequest | ActionDeleteEgressOnlyInternetGatewayRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an egress-only internet gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteEgressOnlyInternetGateway"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteEgressOnlyInternetGatewayRequest | ActionDeleteEgressOnlyInternetGatewayRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_egress_only_internet_gateways(
        self,
        body: ActionDescribeEgressOnlyInternetGatewaysRequest | ActionDescribeEgressOnlyInternetGatewaysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your egress-only internet gateways. The default is to describe all your egress-only internet
        gateways. Alternatively, you can specify specific egress-only internet gateway IDs or filter the results to
        include only the egress-only internet gateways that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEgressOnlyInternetGateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeEgressOnlyInternetGatewaysRequest
                        | ActionDescribeEgressOnlyInternetGatewaysRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
