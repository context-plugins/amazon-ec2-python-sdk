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
from ..models.action_create_network_interface_permission_request import (
    ActionCreateNetworkInterfacePermissionRequest,
    ActionCreateNetworkInterfacePermissionRequestDict,
)
from ..models.action_delete_network_interface_permission_request import (
    ActionDeleteNetworkInterfacePermissionRequest,
    ActionDeleteNetworkInterfacePermissionRequestDict,
)
from ..models.action_describe_network_interface_permissions_request import (
    ActionDescribeNetworkInterfacePermissionsRequest,
    ActionDescribeNetworkInterfacePermissionsRequestDict,
)
from ..server.server import Server


class NetworkInterfacePermissionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NetworkInterfacePermissionApiWithRawResponse(client, server, auth)

    def create_network_interface_permission(
        self,
        body: ActionCreateNetworkInterfacePermissionRequest | ActionCreateNetworkInterfacePermissionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Grants an Amazon Web Services-authorized account permission to attach the specified network interface to an
        instance in their account. You can grant permission to a single Amazon Web Services account only, and only one
        account at a time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_network_interface_permission(body, request_options=request_options)
        )

    def delete_network_interface_permission(
        self,
        body: ActionDeleteNetworkInterfacePermissionRequest | ActionDeleteNetworkInterfacePermissionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a permission for a network interface. By default, you cannot delete the permission if the account for
        which you're removing the permission has attached the network interface to an instance. However, you can force
        delete the permission, regardless of any attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_network_interface_permission(body, request_options=request_options)
        )

    def describe_network_interface_permissions(
        self,
        body: ActionDescribeNetworkInterfacePermissionsRequest | ActionDescribeNetworkInterfacePermissionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the permissions for your network interfaces.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_network_interface_permissions(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> NetworkInterfacePermissionApiWithRawResponse:
        return self._with_raw_response


class AsyncNetworkInterfacePermissionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNetworkInterfacePermissionApiWithRawResponse(client, server, auth)

    async def create_network_interface_permission(
        self,
        body: ActionCreateNetworkInterfacePermissionRequest | ActionCreateNetworkInterfacePermissionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Grants an Amazon Web Services-authorized account permission to attach the specified network interface to an
        instance in their account. You can grant permission to a single Amazon Web Services account only, and only one
        account at a time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_network_interface_permission(body, request_options=request_options)
        )

    async def delete_network_interface_permission(
        self,
        body: ActionDeleteNetworkInterfacePermissionRequest | ActionDeleteNetworkInterfacePermissionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a permission for a network interface. By default, you cannot delete the permission if the account for
        which you're removing the permission has attached the network interface to an instance. However, you can force
        delete the permission, regardless of any attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_network_interface_permission(body, request_options=request_options)
        )

    async def describe_network_interface_permissions(
        self,
        body: ActionDescribeNetworkInterfacePermissionsRequest | ActionDescribeNetworkInterfacePermissionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the permissions for your network interfaces.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_network_interface_permissions(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncNetworkInterfacePermissionApiWithRawResponse:
        return self._with_raw_response


class NetworkInterfacePermissionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_network_interface_permission(
        self,
        body: ActionCreateNetworkInterfacePermissionRequest | ActionCreateNetworkInterfacePermissionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Grants an Amazon Web Services-authorized account permission to attach the specified network interface to an
        instance in their account. You can grant permission to a single Amazon Web Services account only, and only one
        account at a time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateNetworkInterfacePermission"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionCreateNetworkInterfacePermissionRequest | ActionCreateNetworkInterfacePermissionRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_network_interface_permission(
        self,
        body: ActionDeleteNetworkInterfacePermissionRequest | ActionDeleteNetworkInterfacePermissionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a permission for a network interface. By default, you cannot delete the permission if the account for
        which you're removing the permission has attached the network interface to an instance. However, you can force
        delete the permission, regardless of any attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNetworkInterfacePermission"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDeleteNetworkInterfacePermissionRequest | ActionDeleteNetworkInterfacePermissionRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_network_interface_permissions(
        self,
        body: ActionDescribeNetworkInterfacePermissionsRequest | ActionDescribeNetworkInterfacePermissionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the permissions for your network interfaces.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNetworkInterfacePermissions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeNetworkInterfacePermissionsRequest
                        | ActionDescribeNetworkInterfacePermissionsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncNetworkInterfacePermissionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_network_interface_permission(
        self,
        body: ActionCreateNetworkInterfacePermissionRequest | ActionCreateNetworkInterfacePermissionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Grants an Amazon Web Services-authorized account permission to attach the specified network interface to an
        instance in their account. You can grant permission to a single Amazon Web Services account only, and only one
        account at a time.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateNetworkInterfacePermission"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionCreateNetworkInterfacePermissionRequest | ActionCreateNetworkInterfacePermissionRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_network_interface_permission(
        self,
        body: ActionDeleteNetworkInterfacePermissionRequest | ActionDeleteNetworkInterfacePermissionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a permission for a network interface. By default, you cannot delete the permission if the account for
        which you're removing the permission has attached the network interface to an instance. However, you can force
        delete the permission, regardless of any attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNetworkInterfacePermission"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDeleteNetworkInterfacePermissionRequest | ActionDeleteNetworkInterfacePermissionRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_network_interface_permissions(
        self,
        body: ActionDescribeNetworkInterfacePermissionsRequest | ActionDescribeNetworkInterfacePermissionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the permissions for your network interfaces.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNetworkInterfacePermissions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeNetworkInterfacePermissionsRequest
                        | ActionDescribeNetworkInterfacePermissionsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
