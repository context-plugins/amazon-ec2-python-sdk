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
from ..models.action_create_local_gateway_virtual_interface_request import (
    ActionCreateLocalGatewayVirtualInterfaceRequest,
    ActionCreateLocalGatewayVirtualInterfaceRequestDict,
)
from ..models.action_delete_local_gateway_virtual_interface_request import (
    ActionDeleteLocalGatewayVirtualInterfaceRequest,
    ActionDeleteLocalGatewayVirtualInterfaceRequestDict,
)
from ..models.action_describe_local_gateway_virtual_interfaces_request import (
    ActionDescribeLocalGatewayVirtualInterfacesRequest,
    ActionDescribeLocalGatewayVirtualInterfacesRequestDict,
)
from ..server.server import Server


class LocalGatewayVirtualInterfaceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocalGatewayVirtualInterfaceApiWithRawResponse(client, server, auth)

    def create_local_gateway_virtual_interface(
        self,
        body: ActionCreateLocalGatewayVirtualInterfaceRequest | ActionCreateLocalGatewayVirtualInterfaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Create a virtual interface for a local gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_local_gateway_virtual_interface(body, request_options=request_options)
        )

    def delete_local_gateway_virtual_interface(
        self,
        body: ActionDeleteLocalGatewayVirtualInterfaceRequest | ActionDeleteLocalGatewayVirtualInterfaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified local gateway virtual interface.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_local_gateway_virtual_interface(body, request_options=request_options)
        )

    def describe_local_gateway_virtual_interfaces(
        self,
        body: (
            ActionDescribeLocalGatewayVirtualInterfacesRequest | ActionDescribeLocalGatewayVirtualInterfacesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified local gateway virtual interfaces.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_local_gateway_virtual_interfaces(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LocalGatewayVirtualInterfaceApiWithRawResponse:
        return self._with_raw_response


class AsyncLocalGatewayVirtualInterfaceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocalGatewayVirtualInterfaceApiWithRawResponse(client, server, auth)

    async def create_local_gateway_virtual_interface(
        self,
        body: ActionCreateLocalGatewayVirtualInterfaceRequest | ActionCreateLocalGatewayVirtualInterfaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Create a virtual interface for a local gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_local_gateway_virtual_interface(body, request_options=request_options)
        )

    async def delete_local_gateway_virtual_interface(
        self,
        body: ActionDeleteLocalGatewayVirtualInterfaceRequest | ActionDeleteLocalGatewayVirtualInterfaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified local gateway virtual interface.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_local_gateway_virtual_interface(body, request_options=request_options)
        )

    async def describe_local_gateway_virtual_interfaces(
        self,
        body: (
            ActionDescribeLocalGatewayVirtualInterfacesRequest | ActionDescribeLocalGatewayVirtualInterfacesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified local gateway virtual interfaces.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_local_gateway_virtual_interfaces(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLocalGatewayVirtualInterfaceApiWithRawResponse:
        return self._with_raw_response


class LocalGatewayVirtualInterfaceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_local_gateway_virtual_interface(
        self,
        body: ActionCreateLocalGatewayVirtualInterfaceRequest | ActionCreateLocalGatewayVirtualInterfaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create a virtual interface for a local gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLocalGatewayVirtualInterface"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateLocalGatewayVirtualInterfaceRequest
                        | ActionCreateLocalGatewayVirtualInterfaceRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_local_gateway_virtual_interface(
        self,
        body: ActionDeleteLocalGatewayVirtualInterfaceRequest | ActionDeleteLocalGatewayVirtualInterfaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified local gateway virtual interface.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLocalGatewayVirtualInterface"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteLocalGatewayVirtualInterfaceRequest
                        | ActionDeleteLocalGatewayVirtualInterfaceRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_local_gateway_virtual_interfaces(
        self,
        body: (
            ActionDescribeLocalGatewayVirtualInterfacesRequest | ActionDescribeLocalGatewayVirtualInterfacesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified local gateway virtual interfaces.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLocalGatewayVirtualInterfaces"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeLocalGatewayVirtualInterfacesRequest
                        | ActionDescribeLocalGatewayVirtualInterfacesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncLocalGatewayVirtualInterfaceApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_local_gateway_virtual_interface(
        self,
        body: ActionCreateLocalGatewayVirtualInterfaceRequest | ActionCreateLocalGatewayVirtualInterfaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create a virtual interface for a local gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLocalGatewayVirtualInterface"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateLocalGatewayVirtualInterfaceRequest
                        | ActionCreateLocalGatewayVirtualInterfaceRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_local_gateway_virtual_interface(
        self,
        body: ActionDeleteLocalGatewayVirtualInterfaceRequest | ActionDeleteLocalGatewayVirtualInterfaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified local gateway virtual interface.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLocalGatewayVirtualInterface"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteLocalGatewayVirtualInterfaceRequest
                        | ActionDeleteLocalGatewayVirtualInterfaceRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_local_gateway_virtual_interfaces(
        self,
        body: (
            ActionDescribeLocalGatewayVirtualInterfacesRequest | ActionDescribeLocalGatewayVirtualInterfacesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified local gateway virtual interfaces.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLocalGatewayVirtualInterfaces"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeLocalGatewayVirtualInterfacesRequest
                        | ActionDescribeLocalGatewayVirtualInterfacesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
