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
from ..models.action_create_client_vpn_endpoint_request import (
    ActionCreateClientVpnEndpointRequest,
    ActionCreateClientVpnEndpointRequestDict,
)
from ..models.action_delete_client_vpn_endpoint_request import (
    ActionDeleteClientVpnEndpointRequest,
    ActionDeleteClientVpnEndpointRequestDict,
)
from ..models.action_describe_client_vpn_endpoints_request import (
    ActionDescribeClientVpnEndpointsRequest,
    ActionDescribeClientVpnEndpointsRequestDict,
)
from ..models.action_modify_client_vpn_endpoint_request import (
    ActionModifyClientVpnEndpointRequest,
    ActionModifyClientVpnEndpointRequestDict,
)
from ..server.server import Server


class ClientVpnEndpointApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClientVpnEndpointApiWithRawResponse(client, server, auth)

    def create_client_vpn_endpoint(
        self,
        body: ActionCreateClientVpnEndpointRequest | ActionCreateClientVpnEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Client VPN endpoint. A Client VPN endpoint is the resource you create and configure to enable and
        manage client VPN sessions. It is the destination endpoint at which all client VPN sessions are terminated.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_client_vpn_endpoint(body, request_options=request_options))

    def delete_client_vpn_endpoint(
        self,
        body: ActionDeleteClientVpnEndpointRequest | ActionDeleteClientVpnEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Client VPN endpoint. You must disassociate all target networks before you can delete a
        Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_client_vpn_endpoint(body, request_options=request_options))

    def describe_client_vpn_endpoints(
        self,
        body: ActionDescribeClientVpnEndpointsRequest | ActionDescribeClientVpnEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Client VPN endpoints in the account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_client_vpn_endpoints(body, request_options=request_options))

    def modify_client_vpn_endpoint(
        self,
        body: ActionModifyClientVpnEndpointRequest | ActionModifyClientVpnEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified Client VPN endpoint. Modifying the DNS server resets existing client connections.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_client_vpn_endpoint(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ClientVpnEndpointApiWithRawResponse:
        return self._with_raw_response


class AsyncClientVpnEndpointApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClientVpnEndpointApiWithRawResponse(client, server, auth)

    async def create_client_vpn_endpoint(
        self,
        body: ActionCreateClientVpnEndpointRequest | ActionCreateClientVpnEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Client VPN endpoint. A Client VPN endpoint is the resource you create and configure to enable and
        manage client VPN sessions. It is the destination endpoint at which all client VPN sessions are terminated.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_client_vpn_endpoint(body, request_options=request_options))

    async def delete_client_vpn_endpoint(
        self,
        body: ActionDeleteClientVpnEndpointRequest | ActionDeleteClientVpnEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Client VPN endpoint. You must disassociate all target networks before you can delete a
        Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_client_vpn_endpoint(body, request_options=request_options))

    async def describe_client_vpn_endpoints(
        self,
        body: ActionDescribeClientVpnEndpointsRequest | ActionDescribeClientVpnEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Client VPN endpoints in the account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_client_vpn_endpoints(body, request_options=request_options)
        )

    async def modify_client_vpn_endpoint(
        self,
        body: ActionModifyClientVpnEndpointRequest | ActionModifyClientVpnEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified Client VPN endpoint. Modifying the DNS server resets existing client connections.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_client_vpn_endpoint(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncClientVpnEndpointApiWithRawResponse:
        return self._with_raw_response


class ClientVpnEndpointApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_client_vpn_endpoint(
        self,
        body: ActionCreateClientVpnEndpointRequest | ActionCreateClientVpnEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Client VPN endpoint. A Client VPN endpoint is the resource you create and configure to enable and
        manage client VPN sessions. It is the destination endpoint at which all client VPN sessions are terminated.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateClientVpnEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateClientVpnEndpointRequest | ActionCreateClientVpnEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_client_vpn_endpoint(
        self,
        body: ActionDeleteClientVpnEndpointRequest | ActionDeleteClientVpnEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Client VPN endpoint. You must disassociate all target networks before you can delete a
        Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteClientVpnEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteClientVpnEndpointRequest | ActionDeleteClientVpnEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_client_vpn_endpoints(
        self,
        body: ActionDescribeClientVpnEndpointsRequest | ActionDescribeClientVpnEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Client VPN endpoints in the account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeClientVpnEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeClientVpnEndpointsRequest | ActionDescribeClientVpnEndpointsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_client_vpn_endpoint(
        self,
        body: ActionModifyClientVpnEndpointRequest | ActionModifyClientVpnEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified Client VPN endpoint. Modifying the DNS server resets existing client connections.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyClientVpnEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyClientVpnEndpointRequest | ActionModifyClientVpnEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncClientVpnEndpointApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_client_vpn_endpoint(
        self,
        body: ActionCreateClientVpnEndpointRequest | ActionCreateClientVpnEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Client VPN endpoint. A Client VPN endpoint is the resource you create and configure to enable and
        manage client VPN sessions. It is the destination endpoint at which all client VPN sessions are terminated.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateClientVpnEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateClientVpnEndpointRequest | ActionCreateClientVpnEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_client_vpn_endpoint(
        self,
        body: ActionDeleteClientVpnEndpointRequest | ActionDeleteClientVpnEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Client VPN endpoint. You must disassociate all target networks before you can delete a
        Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteClientVpnEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteClientVpnEndpointRequest | ActionDeleteClientVpnEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_client_vpn_endpoints(
        self,
        body: ActionDescribeClientVpnEndpointsRequest | ActionDescribeClientVpnEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Client VPN endpoints in the account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeClientVpnEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeClientVpnEndpointsRequest | ActionDescribeClientVpnEndpointsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_client_vpn_endpoint(
        self,
        body: ActionModifyClientVpnEndpointRequest | ActionModifyClientVpnEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified Client VPN endpoint. Modifying the DNS server resets existing client connections.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyClientVpnEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyClientVpnEndpointRequest | ActionModifyClientVpnEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
