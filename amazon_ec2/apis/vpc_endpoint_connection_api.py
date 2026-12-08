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
from ..models.action_accept_vpc_endpoint_connections_request import (
    ActionAcceptVpcEndpointConnectionsRequest,
    ActionAcceptVpcEndpointConnectionsRequestDict,
)
from ..models.action_describe_vpc_endpoint_connections_request import (
    ActionDescribeVpcEndpointConnectionsRequest,
    ActionDescribeVpcEndpointConnectionsRequestDict,
)
from ..models.action_reject_vpc_endpoint_connections_request import (
    ActionRejectVpcEndpointConnectionsRequest,
    ActionRejectVpcEndpointConnectionsRequestDict,
)
from ..server.server import Server


class VpcEndpointConnectionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpcEndpointConnectionApiWithRawResponse(client, server, auth)

    def accept_vpc_endpoint_connections(
        self,
        body: ActionAcceptVpcEndpointConnectionsRequest | ActionAcceptVpcEndpointConnectionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts connection requests to your VPC endpoint service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.accept_vpc_endpoint_connections(body, request_options=request_options))

    def describe_vpc_endpoint_connections(
        self,
        body: ActionDescribeVpcEndpointConnectionsRequest | ActionDescribeVpcEndpointConnectionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the VPC endpoint connections to your VPC endpoint services, including any endpoints that are
        pending your acceptance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_vpc_endpoint_connections(body, request_options=request_options))

    def reject_vpc_endpoint_connections(
        self,
        body: ActionRejectVpcEndpointConnectionsRequest | ActionRejectVpcEndpointConnectionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects VPC endpoint connection requests to your VPC endpoint service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reject_vpc_endpoint_connections(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VpcEndpointConnectionApiWithRawResponse:
        return self._with_raw_response


class AsyncVpcEndpointConnectionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpcEndpointConnectionApiWithRawResponse(client, server, auth)

    async def accept_vpc_endpoint_connections(
        self,
        body: ActionAcceptVpcEndpointConnectionsRequest | ActionAcceptVpcEndpointConnectionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts connection requests to your VPC endpoint service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.accept_vpc_endpoint_connections(body, request_options=request_options)
        )

    async def describe_vpc_endpoint_connections(
        self,
        body: ActionDescribeVpcEndpointConnectionsRequest | ActionDescribeVpcEndpointConnectionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the VPC endpoint connections to your VPC endpoint services, including any endpoints that are
        pending your acceptance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_vpc_endpoint_connections(body, request_options=request_options)
        )

    async def reject_vpc_endpoint_connections(
        self,
        body: ActionRejectVpcEndpointConnectionsRequest | ActionRejectVpcEndpointConnectionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects VPC endpoint connection requests to your VPC endpoint service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.reject_vpc_endpoint_connections(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVpcEndpointConnectionApiWithRawResponse:
        return self._with_raw_response


class VpcEndpointConnectionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_vpc_endpoint_connections(
        self,
        body: ActionAcceptVpcEndpointConnectionsRequest | ActionAcceptVpcEndpointConnectionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accepts connection requests to your VPC endpoint service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptVpcEndpointConnections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAcceptVpcEndpointConnectionsRequest | ActionAcceptVpcEndpointConnectionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_vpc_endpoint_connections(
        self,
        body: ActionDescribeVpcEndpointConnectionsRequest | ActionDescribeVpcEndpointConnectionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the VPC endpoint connections to your VPC endpoint services, including any endpoints that are
        pending your acceptance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcEndpointConnections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpcEndpointConnectionsRequest | ActionDescribeVpcEndpointConnectionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reject_vpc_endpoint_connections(
        self,
        body: ActionRejectVpcEndpointConnectionsRequest | ActionRejectVpcEndpointConnectionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Rejects VPC endpoint connection requests to your VPC endpoint service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectVpcEndpointConnections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRejectVpcEndpointConnectionsRequest | ActionRejectVpcEndpointConnectionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVpcEndpointConnectionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_vpc_endpoint_connections(
        self,
        body: ActionAcceptVpcEndpointConnectionsRequest | ActionAcceptVpcEndpointConnectionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accepts connection requests to your VPC endpoint service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptVpcEndpointConnections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAcceptVpcEndpointConnectionsRequest | ActionAcceptVpcEndpointConnectionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_vpc_endpoint_connections(
        self,
        body: ActionDescribeVpcEndpointConnectionsRequest | ActionDescribeVpcEndpointConnectionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the VPC endpoint connections to your VPC endpoint services, including any endpoints that are
        pending your acceptance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcEndpointConnections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpcEndpointConnectionsRequest | ActionDescribeVpcEndpointConnectionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reject_vpc_endpoint_connections(
        self,
        body: ActionRejectVpcEndpointConnectionsRequest | ActionRejectVpcEndpointConnectionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Rejects VPC endpoint connection requests to your VPC endpoint service.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectVpcEndpointConnections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRejectVpcEndpointConnectionsRequest | ActionRejectVpcEndpointConnectionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
