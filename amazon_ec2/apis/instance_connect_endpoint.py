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
from ..models.action_create_instance_connect_endpoint_request import (
    ActionCreateInstanceConnectEndpointRequest,
    ActionCreateInstanceConnectEndpointRequestDict,
)
from ..models.action_delete_instance_connect_endpoint_request import (
    ActionDeleteInstanceConnectEndpointRequest,
    ActionDeleteInstanceConnectEndpointRequestDict,
)
from ..models.action_describe_instance_connect_endpoints_request import (
    ActionDescribeInstanceConnectEndpointsRequest,
    ActionDescribeInstanceConnectEndpointsRequestDict,
)
from ..models.action_modify_instance_connect_endpoint_request import (
    ActionModifyInstanceConnectEndpointRequest,
    ActionModifyInstanceConnectEndpointRequestDict,
)
from ..server.server import Server


class InstanceConnectEndpoint:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InstanceConnectEndpointWithRawResponse(client, server, auth)

    def create_instance_connect_endpoint(
        self,
        body: ActionCreateInstanceConnectEndpointRequest | ActionCreateInstanceConnectEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an EC2 Instance Connect Endpoint. An EC2 Instance Connect Endpoint allows you to connect to an
        instance, without requiring the instance to have a public IPv4 or public IPv6 address. For more information, see
        Connect to your instances using EC2 Instance Connect Endpoint in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_instance_connect_endpoint(body, request_options=request_options))

    def delete_instance_connect_endpoint(
        self,
        body: ActionDeleteInstanceConnectEndpointRequest | ActionDeleteInstanceConnectEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified EC2 Instance Connect Endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_instance_connect_endpoint(body, request_options=request_options))

    def describe_instance_connect_endpoints(
        self,
        body: ActionDescribeInstanceConnectEndpointsRequest | ActionDescribeInstanceConnectEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified EC2 Instance Connect Endpoints or all EC2 Instance Connect Endpoints.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_instance_connect_endpoints(body, request_options=request_options)
        )

    def modify_instance_connect_endpoint(
        self,
        body: ActionModifyInstanceConnectEndpointRequest | ActionModifyInstanceConnectEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified EC2 Instance Connect Endpoint. For more information, see Modify an EC2 Instance
        Connect Endpoint in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_instance_connect_endpoint(body, request_options=request_options))

    @property
    def with_raw_response(self) -> InstanceConnectEndpointWithRawResponse:
        return self._with_raw_response


class AsyncInstanceConnectEndpoint:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInstanceConnectEndpointWithRawResponse(client, server, auth)

    async def create_instance_connect_endpoint(
        self,
        body: ActionCreateInstanceConnectEndpointRequest | ActionCreateInstanceConnectEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an EC2 Instance Connect Endpoint. An EC2 Instance Connect Endpoint allows you to connect to an
        instance, without requiring the instance to have a public IPv4 or public IPv6 address. For more information, see
        Connect to your instances using EC2 Instance Connect Endpoint in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_instance_connect_endpoint(body, request_options=request_options)
        )

    async def delete_instance_connect_endpoint(
        self,
        body: ActionDeleteInstanceConnectEndpointRequest | ActionDeleteInstanceConnectEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified EC2 Instance Connect Endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_instance_connect_endpoint(body, request_options=request_options)
        )

    async def describe_instance_connect_endpoints(
        self,
        body: ActionDescribeInstanceConnectEndpointsRequest | ActionDescribeInstanceConnectEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified EC2 Instance Connect Endpoints or all EC2 Instance Connect Endpoints.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_instance_connect_endpoints(body, request_options=request_options)
        )

    async def modify_instance_connect_endpoint(
        self,
        body: ActionModifyInstanceConnectEndpointRequest | ActionModifyInstanceConnectEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified EC2 Instance Connect Endpoint. For more information, see Modify an EC2 Instance
        Connect Endpoint in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_instance_connect_endpoint(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncInstanceConnectEndpointWithRawResponse:
        return self._with_raw_response


class InstanceConnectEndpointWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_instance_connect_endpoint(
        self,
        body: ActionCreateInstanceConnectEndpointRequest | ActionCreateInstanceConnectEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an EC2 Instance Connect Endpoint. An EC2 Instance Connect Endpoint allows you to connect to an
        instance, without requiring the instance to have a public IPv4 or public IPv6 address. For more information, see
        Connect to your instances using EC2 Instance Connect Endpoint in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateInstanceConnectEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateInstanceConnectEndpointRequest | ActionCreateInstanceConnectEndpointRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_instance_connect_endpoint(
        self,
        body: ActionDeleteInstanceConnectEndpointRequest | ActionDeleteInstanceConnectEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified EC2 Instance Connect Endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteInstanceConnectEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteInstanceConnectEndpointRequest | ActionDeleteInstanceConnectEndpointRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_instance_connect_endpoints(
        self,
        body: ActionDescribeInstanceConnectEndpointsRequest | ActionDescribeInstanceConnectEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified EC2 Instance Connect Endpoints or all EC2 Instance Connect Endpoints.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceConnectEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeInstanceConnectEndpointsRequest | ActionDescribeInstanceConnectEndpointsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_instance_connect_endpoint(
        self,
        body: ActionModifyInstanceConnectEndpointRequest | ActionModifyInstanceConnectEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified EC2 Instance Connect Endpoint. For more information, see Modify an EC2 Instance
        Connect Endpoint in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyInstanceConnectEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyInstanceConnectEndpointRequest | ActionModifyInstanceConnectEndpointRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncInstanceConnectEndpointWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_instance_connect_endpoint(
        self,
        body: ActionCreateInstanceConnectEndpointRequest | ActionCreateInstanceConnectEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an EC2 Instance Connect Endpoint. An EC2 Instance Connect Endpoint allows you to connect to an
        instance, without requiring the instance to have a public IPv4 or public IPv6 address. For more information, see
        Connect to your instances using EC2 Instance Connect Endpoint in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateInstanceConnectEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateInstanceConnectEndpointRequest | ActionCreateInstanceConnectEndpointRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_instance_connect_endpoint(
        self,
        body: ActionDeleteInstanceConnectEndpointRequest | ActionDeleteInstanceConnectEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified EC2 Instance Connect Endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteInstanceConnectEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteInstanceConnectEndpointRequest | ActionDeleteInstanceConnectEndpointRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_instance_connect_endpoints(
        self,
        body: ActionDescribeInstanceConnectEndpointsRequest | ActionDescribeInstanceConnectEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified EC2 Instance Connect Endpoints or all EC2 Instance Connect Endpoints.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceConnectEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeInstanceConnectEndpointsRequest | ActionDescribeInstanceConnectEndpointsRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_instance_connect_endpoint(
        self,
        body: ActionModifyInstanceConnectEndpointRequest | ActionModifyInstanceConnectEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified EC2 Instance Connect Endpoint. For more information, see Modify an EC2 Instance
        Connect Endpoint in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyInstanceConnectEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyInstanceConnectEndpointRequest | ActionModifyInstanceConnectEndpointRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
