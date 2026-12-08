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
from ..models.action_create_transit_gateway_connect_request import (
    ActionCreateTransitGatewayConnectRequest,
    ActionCreateTransitGatewayConnectRequestDict,
)
from ..models.action_delete_transit_gateway_connect_request import (
    ActionDeleteTransitGatewayConnectRequest,
    ActionDeleteTransitGatewayConnectRequestDict,
)
from ..models.action_describe_transit_gateway_connects_request import (
    ActionDescribeTransitGatewayConnectsRequest,
    ActionDescribeTransitGatewayConnectsRequestDict,
)
from ..server.server import Server


class TransitGatewayConnectApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayConnectApiWithRawResponse(client, server, auth)

    def create_transit_gateway_connect(
        self,
        body: ActionCreateTransitGatewayConnectRequest | ActionCreateTransitGatewayConnectRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Connect attachment from a specified transit gateway attachment. A Connect attachment is a GRE-based
        tunnel attachment that you can use to establish a connection between a transit gateway and an appliance. A
        Connect attachment uses an existing VPC or Amazon Web Services Direct Connect attachment as the underlying
        transport mechanism.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_transit_gateway_connect(body, request_options=request_options))

    def delete_transit_gateway_connect(
        self,
        body: ActionDeleteTransitGatewayConnectRequest | ActionDeleteTransitGatewayConnectRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Connect attachment. You must first delete any Connect peers for the attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_transit_gateway_connect(body, request_options=request_options))

    def describe_transit_gateway_connects(
        self,
        body: ActionDescribeTransitGatewayConnectsRequest | ActionDescribeTransitGatewayConnectsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Connect attachments.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_transit_gateway_connects(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TransitGatewayConnectApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayConnectApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayConnectApiWithRawResponse(client, server, auth)

    async def create_transit_gateway_connect(
        self,
        body: ActionCreateTransitGatewayConnectRequest | ActionCreateTransitGatewayConnectRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Connect attachment from a specified transit gateway attachment. A Connect attachment is a GRE-based
        tunnel attachment that you can use to establish a connection between a transit gateway and an appliance. A
        Connect attachment uses an existing VPC or Amazon Web Services Direct Connect attachment as the underlying
        transport mechanism.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_transit_gateway_connect(body, request_options=request_options)
        )

    async def delete_transit_gateway_connect(
        self,
        body: ActionDeleteTransitGatewayConnectRequest | ActionDeleteTransitGatewayConnectRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Connect attachment. You must first delete any Connect peers for the attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_transit_gateway_connect(body, request_options=request_options)
        )

    async def describe_transit_gateway_connects(
        self,
        body: ActionDescribeTransitGatewayConnectsRequest | ActionDescribeTransitGatewayConnectsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Connect attachments.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_transit_gateway_connects(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayConnectApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayConnectApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_transit_gateway_connect(
        self,
        body: ActionCreateTransitGatewayConnectRequest | ActionCreateTransitGatewayConnectRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Connect attachment from a specified transit gateway attachment. A Connect attachment is a GRE-based
        tunnel attachment that you can use to establish a connection between a transit gateway and an appliance. A
        Connect attachment uses an existing VPC or Amazon Web Services Direct Connect attachment as the underlying
        transport mechanism.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayConnect"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTransitGatewayConnectRequest | ActionCreateTransitGatewayConnectRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_connect(
        self,
        body: ActionDeleteTransitGatewayConnectRequest | ActionDeleteTransitGatewayConnectRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Connect attachment. You must first delete any Connect peers for the attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayConnect"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTransitGatewayConnectRequest | ActionDeleteTransitGatewayConnectRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_transit_gateway_connects(
        self,
        body: ActionDescribeTransitGatewayConnectsRequest | ActionDescribeTransitGatewayConnectsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Connect attachments.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayConnects"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTransitGatewayConnectsRequest | ActionDescribeTransitGatewayConnectsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayConnectApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_transit_gateway_connect(
        self,
        body: ActionCreateTransitGatewayConnectRequest | ActionCreateTransitGatewayConnectRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Connect attachment from a specified transit gateway attachment. A Connect attachment is a GRE-based
        tunnel attachment that you can use to establish a connection between a transit gateway and an appliance. A
        Connect attachment uses an existing VPC or Amazon Web Services Direct Connect attachment as the underlying
        transport mechanism.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayConnect"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTransitGatewayConnectRequest | ActionCreateTransitGatewayConnectRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_connect(
        self,
        body: ActionDeleteTransitGatewayConnectRequest | ActionDeleteTransitGatewayConnectRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Connect attachment. You must first delete any Connect peers for the attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayConnect"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTransitGatewayConnectRequest | ActionDeleteTransitGatewayConnectRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_transit_gateway_connects(
        self,
        body: ActionDescribeTransitGatewayConnectsRequest | ActionDescribeTransitGatewayConnectsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Connect attachments.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayConnects"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTransitGatewayConnectsRequest | ActionDescribeTransitGatewayConnectsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
