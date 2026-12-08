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
from ..models.action_attach_network_interface_request import (
    ActionAttachNetworkInterfaceRequest,
    ActionAttachNetworkInterfaceRequestDict,
)
from ..models.action_create_network_interface_request import (
    ActionCreateNetworkInterfaceRequest,
    ActionCreateNetworkInterfaceRequestDict,
)
from ..models.action_delete_network_interface_request import (
    ActionDeleteNetworkInterfaceRequest,
    ActionDeleteNetworkInterfaceRequestDict,
)
from ..models.action_describe_network_interfaces_request import (
    ActionDescribeNetworkInterfacesRequest,
    ActionDescribeNetworkInterfacesRequestDict,
)
from ..models.action_detach_network_interface_request import (
    ActionDetachNetworkInterfaceRequest,
    ActionDetachNetworkInterfaceRequestDict,
)
from ..server.server import Server


class NetworkInterfaceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NetworkInterfaceApiWithRawResponse(client, server, auth)

    def attach_network_interface(
        self,
        body: ActionAttachNetworkInterfaceRequest | ActionAttachNetworkInterfaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches a network interface to an instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.attach_network_interface(body, request_options=request_options))

    def create_network_interface(
        self,
        body: ActionCreateNetworkInterfaceRequest | ActionCreateNetworkInterfaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a network interface in the specified subnet. The number of IP addresses you can assign to a network
        interface varies by instance type. For more information about network interfaces, see Elastic network interfaces
        in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_network_interface(body, request_options=request_options))

    def delete_network_interface(
        self,
        body: ActionDeleteNetworkInterfaceRequest | ActionDeleteNetworkInterfaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified network interface. You must detach the network interface before you can delete it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_network_interface(body, request_options=request_options))

    def describe_network_interfaces(
        self,
        body: ActionDescribeNetworkInterfacesRequest | ActionDescribeNetworkInterfacesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified network interfaces or all your network interfaces. If you have a large number of
        network interfaces, the operation fails unless you use pagination or one of the following filters: group-id,
        mac-address, private-dns-name, private-ip-address, subnet-id, or vpc-id. We strongly recommend using only
        paginated requests. Unpaginated requests are susceptible to throttling and timeouts.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_network_interfaces(body, request_options=request_options))

    def detach_network_interface(
        self,
        body: ActionDetachNetworkInterfaceRequest | ActionDetachNetworkInterfaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches a network interface from an instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detach_network_interface(body, request_options=request_options))

    @property
    def with_raw_response(self) -> NetworkInterfaceApiWithRawResponse:
        return self._with_raw_response


class AsyncNetworkInterfaceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNetworkInterfaceApiWithRawResponse(client, server, auth)

    async def attach_network_interface(
        self,
        body: ActionAttachNetworkInterfaceRequest | ActionAttachNetworkInterfaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches a network interface to an instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.attach_network_interface(body, request_options=request_options))

    async def create_network_interface(
        self,
        body: ActionCreateNetworkInterfaceRequest | ActionCreateNetworkInterfaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a network interface in the specified subnet. The number of IP addresses you can assign to a network
        interface varies by instance type. For more information about network interfaces, see Elastic network interfaces
        in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_network_interface(body, request_options=request_options))

    async def delete_network_interface(
        self,
        body: ActionDeleteNetworkInterfaceRequest | ActionDeleteNetworkInterfaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified network interface. You must detach the network interface before you can delete it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_network_interface(body, request_options=request_options))

    async def describe_network_interfaces(
        self,
        body: ActionDescribeNetworkInterfacesRequest | ActionDescribeNetworkInterfacesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified network interfaces or all your network interfaces. If you have a large number of
        network interfaces, the operation fails unless you use pagination or one of the following filters: group-id,
        mac-address, private-dns-name, private-ip-address, subnet-id, or vpc-id. We strongly recommend using only
        paginated requests. Unpaginated requests are susceptible to throttling and timeouts.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_network_interfaces(body, request_options=request_options))

    async def detach_network_interface(
        self,
        body: ActionDetachNetworkInterfaceRequest | ActionDetachNetworkInterfaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches a network interface from an instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.detach_network_interface(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncNetworkInterfaceApiWithRawResponse:
        return self._with_raw_response


class NetworkInterfaceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_network_interface(
        self,
        body: ActionAttachNetworkInterfaceRequest | ActionAttachNetworkInterfaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Attaches a network interface to an instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachNetworkInterface"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAttachNetworkInterfaceRequest | ActionAttachNetworkInterfaceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_network_interface(
        self,
        body: ActionCreateNetworkInterfaceRequest | ActionCreateNetworkInterfaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a network interface in the specified subnet. The number of IP addresses you can assign to a network
        interface varies by instance type. For more information about network interfaces, see Elastic network interfaces
        in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateNetworkInterface"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateNetworkInterfaceRequest | ActionCreateNetworkInterfaceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_network_interface(
        self,
        body: ActionDeleteNetworkInterfaceRequest | ActionDeleteNetworkInterfaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified network interface. You must detach the network interface before you can delete it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNetworkInterface"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteNetworkInterfaceRequest | ActionDeleteNetworkInterfaceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_network_interfaces(
        self,
        body: ActionDescribeNetworkInterfacesRequest | ActionDescribeNetworkInterfacesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified network interfaces or all your network interfaces. If you have a large number of
        network interfaces, the operation fails unless you use pagination or one of the following filters: group-id,
        mac-address, private-dns-name, private-ip-address, subnet-id, or vpc-id. We strongly recommend using only
        paginated requests. Unpaginated requests are susceptible to throttling and timeouts.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNetworkInterfaces"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeNetworkInterfacesRequest | ActionDescribeNetworkInterfacesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def detach_network_interface(
        self,
        body: ActionDetachNetworkInterfaceRequest | ActionDetachNetworkInterfaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Detaches a network interface from an instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachNetworkInterface"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetachNetworkInterfaceRequest | ActionDetachNetworkInterfaceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncNetworkInterfaceApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_network_interface(
        self,
        body: ActionAttachNetworkInterfaceRequest | ActionAttachNetworkInterfaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Attaches a network interface to an instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachNetworkInterface"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAttachNetworkInterfaceRequest | ActionAttachNetworkInterfaceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_network_interface(
        self,
        body: ActionCreateNetworkInterfaceRequest | ActionCreateNetworkInterfaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a network interface in the specified subnet. The number of IP addresses you can assign to a network
        interface varies by instance type. For more information about network interfaces, see Elastic network interfaces
        in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateNetworkInterface"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateNetworkInterfaceRequest | ActionCreateNetworkInterfaceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_network_interface(
        self,
        body: ActionDeleteNetworkInterfaceRequest | ActionDeleteNetworkInterfaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified network interface. You must detach the network interface before you can delete it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNetworkInterface"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteNetworkInterfaceRequest | ActionDeleteNetworkInterfaceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_network_interfaces(
        self,
        body: ActionDescribeNetworkInterfacesRequest | ActionDescribeNetworkInterfacesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified network interfaces or all your network interfaces. If you have a large number of
        network interfaces, the operation fails unless you use pagination or one of the following filters: group-id,
        mac-address, private-dns-name, private-ip-address, subnet-id, or vpc-id. We strongly recommend using only
        paginated requests. Unpaginated requests are susceptible to throttling and timeouts.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNetworkInterfaces"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeNetworkInterfacesRequest | ActionDescribeNetworkInterfacesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def detach_network_interface(
        self,
        body: ActionDetachNetworkInterfaceRequest | ActionDetachNetworkInterfaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Detaches a network interface from an instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachNetworkInterface"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetachNetworkInterfaceRequest | ActionDetachNetworkInterfaceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
