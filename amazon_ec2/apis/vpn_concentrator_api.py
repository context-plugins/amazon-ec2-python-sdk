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
from ..models.action_create_vpn_concentrator_request import (
    ActionCreateVpnConcentratorRequest,
    ActionCreateVpnConcentratorRequestDict,
)
from ..models.action_delete_vpn_concentrator_request import (
    ActionDeleteVpnConcentratorRequest,
    ActionDeleteVpnConcentratorRequestDict,
)
from ..models.action_describe_vpn_concentrators_request import (
    ActionDescribeVpnConcentratorsRequest,
    ActionDescribeVpnConcentratorsRequestDict,
)
from ..server.server import Server


class VpnConcentratorApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpnConcentratorApiWithRawResponse(client, server, auth)

    def create_vpn_concentrator(
        self,
        body: ActionCreateVpnConcentratorRequest | ActionCreateVpnConcentratorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a VPN concentrator that aggregates multiple VPN connections to a transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_vpn_concentrator(body, request_options=request_options))

    def delete_vpn_concentrator(
        self,
        body: ActionDeleteVpnConcentratorRequest | ActionDeleteVpnConcentratorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPN concentrator.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_vpn_concentrator(body, request_options=request_options))

    def describe_vpn_concentrators(
        self,
        body: ActionDescribeVpnConcentratorsRequest | ActionDescribeVpnConcentratorsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your VPN concentrators.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_vpn_concentrators(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VpnConcentratorApiWithRawResponse:
        return self._with_raw_response


class AsyncVpnConcentratorApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpnConcentratorApiWithRawResponse(client, server, auth)

    async def create_vpn_concentrator(
        self,
        body: ActionCreateVpnConcentratorRequest | ActionCreateVpnConcentratorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a VPN concentrator that aggregates multiple VPN connections to a transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_vpn_concentrator(body, request_options=request_options))

    async def delete_vpn_concentrator(
        self,
        body: ActionDeleteVpnConcentratorRequest | ActionDeleteVpnConcentratorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPN concentrator.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_vpn_concentrator(body, request_options=request_options))

    async def describe_vpn_concentrators(
        self,
        body: ActionDescribeVpnConcentratorsRequest | ActionDescribeVpnConcentratorsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your VPN concentrators.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_vpn_concentrators(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncVpnConcentratorApiWithRawResponse:
        return self._with_raw_response


class VpnConcentratorApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_vpn_concentrator(
        self,
        body: ActionCreateVpnConcentratorRequest | ActionCreateVpnConcentratorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a VPN concentrator that aggregates multiple VPN connections to a transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpnConcentrator"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVpnConcentratorRequest | ActionCreateVpnConcentratorRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_vpn_concentrator(
        self,
        body: ActionDeleteVpnConcentratorRequest | ActionDeleteVpnConcentratorRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPN concentrator.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpnConcentrator"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVpnConcentratorRequest | ActionDeleteVpnConcentratorRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_vpn_concentrators(
        self,
        body: ActionDescribeVpnConcentratorsRequest | ActionDescribeVpnConcentratorsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your VPN concentrators.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpnConcentrators"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpnConcentratorsRequest | ActionDescribeVpnConcentratorsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVpnConcentratorApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_vpn_concentrator(
        self,
        body: ActionCreateVpnConcentratorRequest | ActionCreateVpnConcentratorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a VPN concentrator that aggregates multiple VPN connections to a transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpnConcentrator"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVpnConcentratorRequest | ActionCreateVpnConcentratorRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_vpn_concentrator(
        self,
        body: ActionDeleteVpnConcentratorRequest | ActionDeleteVpnConcentratorRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPN concentrator.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpnConcentrator"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVpnConcentratorRequest | ActionDeleteVpnConcentratorRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_vpn_concentrators(
        self,
        body: ActionDescribeVpnConcentratorsRequest | ActionDescribeVpnConcentratorsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your VPN concentrators.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpnConcentrators"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpnConcentratorsRequest | ActionDescribeVpnConcentratorsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
