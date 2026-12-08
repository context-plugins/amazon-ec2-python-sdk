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
from ..models.action_create_vpc_endpoint_request import (
    ActionCreateVpcEndpointRequest,
    ActionCreateVpcEndpointRequestDict,
)
from ..models.action_delete_vpc_endpoints_request import (
    ActionDeleteVpcEndpointsRequest,
    ActionDeleteVpcEndpointsRequestDict,
)
from ..models.action_describe_vpc_endpoints_request import (
    ActionDescribeVpcEndpointsRequest,
    ActionDescribeVpcEndpointsRequestDict,
)
from ..models.action_modify_vpc_endpoint_request import (
    ActionModifyVpcEndpointRequest,
    ActionModifyVpcEndpointRequestDict,
)
from ..server.server import Server


class VpcEndpointApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpcEndpointApiWithRawResponse(client, server, auth)

    def create_vpc_endpoint(
        self,
        body: ActionCreateVpcEndpointRequest | ActionCreateVpcEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a VPC endpoint. A VPC endpoint provides a private connection between the specified VPC and the
        specified endpoint service. You can use an endpoint service provided by Amazon Web Services, an Amazon Web
        Services Marketplace Partner, or another Amazon Web Services account. For more information, see the Amazon Web
        Services PrivateLink User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_vpc_endpoint(body, request_options=request_options))

    def delete_vpc_endpoints(
        self,
        body: ActionDeleteVpcEndpointsRequest | ActionDeleteVpcEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPC endpoints. When you delete a gateway endpoint, we delete the endpoint routes in the
        route tables for the endpoint. When you delete a Gateway Load Balancer endpoint, we delete its endpoint network
        interfaces. You can only delete Gateway Load Balancer endpoints when the routes that are associated with the
        endpoint are deleted. When you delete an interface endpoint, we delete its endpoint network interfaces.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_vpc_endpoints(body, request_options=request_options))

    def describe_vpc_endpoints(
        self,
        body: ActionDescribeVpcEndpointsRequest | ActionDescribeVpcEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your VPC endpoints. The default is to describe all your VPC endpoints. Alternatively, you can
        specify specific VPC endpoint IDs or filter the results to include only the VPC endpoints that match specific
        criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_vpc_endpoints(body, request_options=request_options))

    def modify_vpc_endpoint(
        self,
        body: ActionModifyVpcEndpointRequest | ActionModifyVpcEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies attributes of a specified VPC endpoint. The attributes that you can modify depend on the type of VPC
        endpoint (interface, gateway, or Gateway Load Balancer). For more information, see the Amazon Web Services
        PrivateLink Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_vpc_endpoint(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VpcEndpointApiWithRawResponse:
        return self._with_raw_response


class AsyncVpcEndpointApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpcEndpointApiWithRawResponse(client, server, auth)

    async def create_vpc_endpoint(
        self,
        body: ActionCreateVpcEndpointRequest | ActionCreateVpcEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a VPC endpoint. A VPC endpoint provides a private connection between the specified VPC and the
        specified endpoint service. You can use an endpoint service provided by Amazon Web Services, an Amazon Web
        Services Marketplace Partner, or another Amazon Web Services account. For more information, see the Amazon Web
        Services PrivateLink User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_vpc_endpoint(body, request_options=request_options))

    async def delete_vpc_endpoints(
        self,
        body: ActionDeleteVpcEndpointsRequest | ActionDeleteVpcEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPC endpoints. When you delete a gateway endpoint, we delete the endpoint routes in the
        route tables for the endpoint. When you delete a Gateway Load Balancer endpoint, we delete its endpoint network
        interfaces. You can only delete Gateway Load Balancer endpoints when the routes that are associated with the
        endpoint are deleted. When you delete an interface endpoint, we delete its endpoint network interfaces.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_vpc_endpoints(body, request_options=request_options))

    async def describe_vpc_endpoints(
        self,
        body: ActionDescribeVpcEndpointsRequest | ActionDescribeVpcEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your VPC endpoints. The default is to describe all your VPC endpoints. Alternatively, you can
        specify specific VPC endpoint IDs or filter the results to include only the VPC endpoints that match specific
        criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_vpc_endpoints(body, request_options=request_options))

    async def modify_vpc_endpoint(
        self,
        body: ActionModifyVpcEndpointRequest | ActionModifyVpcEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies attributes of a specified VPC endpoint. The attributes that you can modify depend on the type of VPC
        endpoint (interface, gateway, or Gateway Load Balancer). For more information, see the Amazon Web Services
        PrivateLink Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_vpc_endpoint(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncVpcEndpointApiWithRawResponse:
        return self._with_raw_response


class VpcEndpointApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_vpc_endpoint(
        self,
        body: ActionCreateVpcEndpointRequest | ActionCreateVpcEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a VPC endpoint. A VPC endpoint provides a private connection between the specified VPC and the
        specified endpoint service. You can use an endpoint service provided by Amazon Web Services, an Amazon Web
        Services Marketplace Partner, or another Amazon Web Services account. For more information, see the Amazon Web
        Services PrivateLink User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpcEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateVpcEndpointRequest | ActionCreateVpcEndpointRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_vpc_endpoints(
        self,
        body: ActionDeleteVpcEndpointsRequest | ActionDeleteVpcEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPC endpoints. When you delete a gateway endpoint, we delete the endpoint routes in the
        route tables for the endpoint. When you delete a Gateway Load Balancer endpoint, we delete its endpoint network
        interfaces. You can only delete Gateway Load Balancer endpoints when the routes that are associated with the
        endpoint are deleted. When you delete an interface endpoint, we delete its endpoint network interfaces.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpcEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteVpcEndpointsRequest | ActionDeleteVpcEndpointsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_vpc_endpoints(
        self,
        body: ActionDescribeVpcEndpointsRequest | ActionDescribeVpcEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your VPC endpoints. The default is to describe all your VPC endpoints. Alternatively, you can
        specify specific VPC endpoint IDs or filter the results to include only the VPC endpoints that match specific
        criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpcEndpointsRequest | ActionDescribeVpcEndpointsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_vpc_endpoint(
        self,
        body: ActionModifyVpcEndpointRequest | ActionModifyVpcEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies attributes of a specified VPC endpoint. The attributes that you can modify depend on the type of VPC
        endpoint (interface, gateway, or Gateway Load Balancer). For more information, see the Amazon Web Services
        PrivateLink Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVpcEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyVpcEndpointRequest | ActionModifyVpcEndpointRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVpcEndpointApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_vpc_endpoint(
        self,
        body: ActionCreateVpcEndpointRequest | ActionCreateVpcEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a VPC endpoint. A VPC endpoint provides a private connection between the specified VPC and the
        specified endpoint service. You can use an endpoint service provided by Amazon Web Services, an Amazon Web
        Services Marketplace Partner, or another Amazon Web Services account. For more information, see the Amazon Web
        Services PrivateLink User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpcEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateVpcEndpointRequest | ActionCreateVpcEndpointRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_vpc_endpoints(
        self,
        body: ActionDeleteVpcEndpointsRequest | ActionDeleteVpcEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPC endpoints. When you delete a gateway endpoint, we delete the endpoint routes in the
        route tables for the endpoint. When you delete a Gateway Load Balancer endpoint, we delete its endpoint network
        interfaces. You can only delete Gateway Load Balancer endpoints when the routes that are associated with the
        endpoint are deleted. When you delete an interface endpoint, we delete its endpoint network interfaces.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpcEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteVpcEndpointsRequest | ActionDeleteVpcEndpointsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_vpc_endpoints(
        self,
        body: ActionDescribeVpcEndpointsRequest | ActionDescribeVpcEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your VPC endpoints. The default is to describe all your VPC endpoints. Alternatively, you can
        specify specific VPC endpoint IDs or filter the results to include only the VPC endpoints that match specific
        criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpcEndpointsRequest | ActionDescribeVpcEndpointsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_vpc_endpoint(
        self,
        body: ActionModifyVpcEndpointRequest | ActionModifyVpcEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies attributes of a specified VPC endpoint. The attributes that you can modify depend on the type of VPC
        endpoint (interface, gateway, or Gateway Load Balancer). For more information, see the Amazon Web Services
        PrivateLink Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVpcEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyVpcEndpointRequest | ActionModifyVpcEndpointRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
