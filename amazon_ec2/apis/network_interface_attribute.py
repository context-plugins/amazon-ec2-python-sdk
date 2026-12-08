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
from ..models.action_describe_network_interface_attribute_request import (
    ActionDescribeNetworkInterfaceAttributeRequest,
    ActionDescribeNetworkInterfaceAttributeRequestDict,
)
from ..models.action_modify_network_interface_attribute_request import (
    ActionModifyNetworkInterfaceAttributeRequest,
    ActionModifyNetworkInterfaceAttributeRequestDict,
)
from ..models.action_reset_network_interface_attribute_request import (
    ActionResetNetworkInterfaceAttributeRequest,
    ActionResetNetworkInterfaceAttributeRequestDict,
)
from ..server.server import Server


class NetworkInterfaceAttribute:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NetworkInterfaceAttributeWithRawResponse(client, server, auth)

    def describe_network_interface_attribute(
        self,
        body: ActionDescribeNetworkInterfaceAttributeRequest | ActionDescribeNetworkInterfaceAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a network interface attribute. You can specify only one attribute at a time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_network_interface_attribute(body, request_options=request_options)
        )

    def modify_network_interface_attribute(
        self,
        body: ActionModifyNetworkInterfaceAttributeRequest | ActionModifyNetworkInterfaceAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified network interface attribute. You can specify only one attribute at a time. You can use
        this action to attach and detach security groups from an existing EC2 instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_network_interface_attribute(body, request_options=request_options))

    def reset_network_interface_attribute(
        self,
        body: ActionResetNetworkInterfaceAttributeRequest | ActionResetNetworkInterfaceAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Resets a network interface attribute. You can specify only one attribute at a time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reset_network_interface_attribute(body, request_options=request_options))

    @property
    def with_raw_response(self) -> NetworkInterfaceAttributeWithRawResponse:
        return self._with_raw_response


class AsyncNetworkInterfaceAttribute:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNetworkInterfaceAttributeWithRawResponse(client, server, auth)

    async def describe_network_interface_attribute(
        self,
        body: ActionDescribeNetworkInterfaceAttributeRequest | ActionDescribeNetworkInterfaceAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a network interface attribute. You can specify only one attribute at a time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_network_interface_attribute(body, request_options=request_options)
        )

    async def modify_network_interface_attribute(
        self,
        body: ActionModifyNetworkInterfaceAttributeRequest | ActionModifyNetworkInterfaceAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified network interface attribute. You can specify only one attribute at a time. You can use
        this action to attach and detach security groups from an existing EC2 instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_network_interface_attribute(body, request_options=request_options)
        )

    async def reset_network_interface_attribute(
        self,
        body: ActionResetNetworkInterfaceAttributeRequest | ActionResetNetworkInterfaceAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Resets a network interface attribute. You can specify only one attribute at a time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.reset_network_interface_attribute(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncNetworkInterfaceAttributeWithRawResponse:
        return self._with_raw_response


class NetworkInterfaceAttributeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_network_interface_attribute(
        self,
        body: ActionDescribeNetworkInterfaceAttributeRequest | ActionDescribeNetworkInterfaceAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes a network interface attribute. You can specify only one attribute at a time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNetworkInterfaceAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeNetworkInterfaceAttributeRequest | ActionDescribeNetworkInterfaceAttributeRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_network_interface_attribute(
        self,
        body: ActionModifyNetworkInterfaceAttributeRequest | ActionModifyNetworkInterfaceAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified network interface attribute. You can specify only one attribute at a time. You can use
        this action to attach and detach security groups from an existing EC2 instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyNetworkInterfaceAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyNetworkInterfaceAttributeRequest | ActionModifyNetworkInterfaceAttributeRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reset_network_interface_attribute(
        self,
        body: ActionResetNetworkInterfaceAttributeRequest | ActionResetNetworkInterfaceAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Resets a network interface attribute. You can specify only one attribute at a time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetNetworkInterfaceAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetNetworkInterfaceAttributeRequest | ActionResetNetworkInterfaceAttributeRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncNetworkInterfaceAttributeWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_network_interface_attribute(
        self,
        body: ActionDescribeNetworkInterfaceAttributeRequest | ActionDescribeNetworkInterfaceAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes a network interface attribute. You can specify only one attribute at a time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNetworkInterfaceAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeNetworkInterfaceAttributeRequest | ActionDescribeNetworkInterfaceAttributeRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_network_interface_attribute(
        self,
        body: ActionModifyNetworkInterfaceAttributeRequest | ActionModifyNetworkInterfaceAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified network interface attribute. You can specify only one attribute at a time. You can use
        this action to attach and detach security groups from an existing EC2 instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyNetworkInterfaceAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyNetworkInterfaceAttributeRequest | ActionModifyNetworkInterfaceAttributeRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reset_network_interface_attribute(
        self,
        body: ActionResetNetworkInterfaceAttributeRequest | ActionResetNetworkInterfaceAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Resets a network interface attribute. You can specify only one attribute at a time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetNetworkInterfaceAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetNetworkInterfaceAttributeRequest | ActionResetNetworkInterfaceAttributeRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
