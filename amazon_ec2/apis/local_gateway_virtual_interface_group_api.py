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
from ..models.action_create_local_gateway_virtual_interface_group_request import (
    ActionCreateLocalGatewayVirtualInterfaceGroupRequest,
    ActionCreateLocalGatewayVirtualInterfaceGroupRequestDict,
)
from ..models.action_delete_local_gateway_virtual_interface_group_request import (
    ActionDeleteLocalGatewayVirtualInterfaceGroupRequest,
    ActionDeleteLocalGatewayVirtualInterfaceGroupRequestDict,
)
from ..models.action_describe_local_gateway_virtual_interface_groups_request import (
    ActionDescribeLocalGatewayVirtualInterfaceGroupsRequest,
    ActionDescribeLocalGatewayVirtualInterfaceGroupsRequestDict,
)
from ..server.server import Server


class LocalGatewayVirtualInterfaceGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocalGatewayVirtualInterfaceGroupApiWithRawResponse(client, server, auth)

    def create_local_gateway_virtual_interface_group(
        self,
        body: (
            ActionCreateLocalGatewayVirtualInterfaceGroupRequest
            | ActionCreateLocalGatewayVirtualInterfaceGroupRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Create a local gateway virtual interface group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_local_gateway_virtual_interface_group(body, request_options=request_options)
        )

    def delete_local_gateway_virtual_interface_group(
        self,
        body: (
            ActionDeleteLocalGatewayVirtualInterfaceGroupRequest
            | ActionDeleteLocalGatewayVirtualInterfaceGroupRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete the specified local gateway interface group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_local_gateway_virtual_interface_group(body, request_options=request_options)
        )

    def describe_local_gateway_virtual_interface_groups(
        self,
        body: (
            ActionDescribeLocalGatewayVirtualInterfaceGroupsRequest
            | ActionDescribeLocalGatewayVirtualInterfaceGroupsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified local gateway virtual interface groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_local_gateway_virtual_interface_groups(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> LocalGatewayVirtualInterfaceGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncLocalGatewayVirtualInterfaceGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocalGatewayVirtualInterfaceGroupApiWithRawResponse(client, server, auth)

    async def create_local_gateway_virtual_interface_group(
        self,
        body: (
            ActionCreateLocalGatewayVirtualInterfaceGroupRequest
            | ActionCreateLocalGatewayVirtualInterfaceGroupRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Create a local gateway virtual interface group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_local_gateway_virtual_interface_group(
                body, request_options=request_options
            ),
        )

    async def delete_local_gateway_virtual_interface_group(
        self,
        body: (
            ActionDeleteLocalGatewayVirtualInterfaceGroupRequest
            | ActionDeleteLocalGatewayVirtualInterfaceGroupRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete the specified local gateway interface group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_local_gateway_virtual_interface_group(
                body, request_options=request_options
            ),
        )

    async def describe_local_gateway_virtual_interface_groups(
        self,
        body: (
            ActionDescribeLocalGatewayVirtualInterfaceGroupsRequest
            | ActionDescribeLocalGatewayVirtualInterfaceGroupsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified local gateway virtual interface groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_local_gateway_virtual_interface_groups(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLocalGatewayVirtualInterfaceGroupApiWithRawResponse:
        return self._with_raw_response


class LocalGatewayVirtualInterfaceGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_local_gateway_virtual_interface_group(
        self,
        body: (
            ActionCreateLocalGatewayVirtualInterfaceGroupRequest
            | ActionCreateLocalGatewayVirtualInterfaceGroupRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create a local gateway virtual interface group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLocalGatewayVirtualInterfaceGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateLocalGatewayVirtualInterfaceGroupRequest
                        | ActionCreateLocalGatewayVirtualInterfaceGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_local_gateway_virtual_interface_group(
        self,
        body: (
            ActionDeleteLocalGatewayVirtualInterfaceGroupRequest
            | ActionDeleteLocalGatewayVirtualInterfaceGroupRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete the specified local gateway interface group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLocalGatewayVirtualInterfaceGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteLocalGatewayVirtualInterfaceGroupRequest
                        | ActionDeleteLocalGatewayVirtualInterfaceGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_local_gateway_virtual_interface_groups(
        self,
        body: (
            ActionDescribeLocalGatewayVirtualInterfaceGroupsRequest
            | ActionDescribeLocalGatewayVirtualInterfaceGroupsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified local gateway virtual interface groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLocalGatewayVirtualInterfaceGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeLocalGatewayVirtualInterfaceGroupsRequest
                        | ActionDescribeLocalGatewayVirtualInterfaceGroupsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncLocalGatewayVirtualInterfaceGroupApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_local_gateway_virtual_interface_group(
        self,
        body: (
            ActionCreateLocalGatewayVirtualInterfaceGroupRequest
            | ActionCreateLocalGatewayVirtualInterfaceGroupRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create a local gateway virtual interface group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLocalGatewayVirtualInterfaceGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateLocalGatewayVirtualInterfaceGroupRequest
                        | ActionCreateLocalGatewayVirtualInterfaceGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_local_gateway_virtual_interface_group(
        self,
        body: (
            ActionDeleteLocalGatewayVirtualInterfaceGroupRequest
            | ActionDeleteLocalGatewayVirtualInterfaceGroupRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete the specified local gateway interface group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLocalGatewayVirtualInterfaceGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteLocalGatewayVirtualInterfaceGroupRequest
                        | ActionDeleteLocalGatewayVirtualInterfaceGroupRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_local_gateway_virtual_interface_groups(
        self,
        body: (
            ActionDescribeLocalGatewayVirtualInterfaceGroupsRequest
            | ActionDescribeLocalGatewayVirtualInterfaceGroupsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified local gateway virtual interface groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLocalGatewayVirtualInterfaceGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeLocalGatewayVirtualInterfaceGroupsRequest
                        | ActionDescribeLocalGatewayVirtualInterfaceGroupsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
