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
from ..models.action_create_local_gateway_route_table_vpc_association_request import (
    ActionCreateLocalGatewayRouteTableVpcAssociationRequest,
    ActionCreateLocalGatewayRouteTableVpcAssociationRequestDict,
)
from ..models.action_delete_local_gateway_route_table_vpc_association_request import (
    ActionDeleteLocalGatewayRouteTableVpcAssociationRequest,
    ActionDeleteLocalGatewayRouteTableVpcAssociationRequestDict,
)
from ..models.action_describe_local_gateway_route_table_vpc_associations_request import (
    ActionDescribeLocalGatewayRouteTableVpcAssociationsRequest,
    ActionDescribeLocalGatewayRouteTableVpcAssociationsRequestDict,
)
from ..server.server import Server


class LocalGatewayRouteTableVpcAssociationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocalGatewayRouteTableVpcAssociationApiWithRawResponse(client, server, auth)

    def create_local_gateway_route_table_vpc_association(
        self,
        body: (
            ActionCreateLocalGatewayRouteTableVpcAssociationRequest
            | ActionCreateLocalGatewayRouteTableVpcAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the specified VPC with the specified local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_local_gateway_route_table_vpc_association(
                body, request_options=request_options
            ),
        )

    def delete_local_gateway_route_table_vpc_association(
        self,
        body: (
            ActionDeleteLocalGatewayRouteTableVpcAssociationRequest
            | ActionDeleteLocalGatewayRouteTableVpcAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified association between a VPC and local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_local_gateway_route_table_vpc_association(
                body, request_options=request_options
            ),
        )

    def describe_local_gateway_route_table_vpc_associations(
        self,
        body: (
            ActionDescribeLocalGatewayRouteTableVpcAssociationsRequest
            | ActionDescribeLocalGatewayRouteTableVpcAssociationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified associations between VPCs and local gateway route tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_local_gateway_route_table_vpc_associations(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> LocalGatewayRouteTableVpcAssociationApiWithRawResponse:
        return self._with_raw_response


class AsyncLocalGatewayRouteTableVpcAssociationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocalGatewayRouteTableVpcAssociationApiWithRawResponse(client, server, auth)

    async def create_local_gateway_route_table_vpc_association(
        self,
        body: (
            ActionCreateLocalGatewayRouteTableVpcAssociationRequest
            | ActionCreateLocalGatewayRouteTableVpcAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the specified VPC with the specified local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_local_gateway_route_table_vpc_association(
                body, request_options=request_options
            ),
        )

    async def delete_local_gateway_route_table_vpc_association(
        self,
        body: (
            ActionDeleteLocalGatewayRouteTableVpcAssociationRequest
            | ActionDeleteLocalGatewayRouteTableVpcAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified association between a VPC and local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_local_gateway_route_table_vpc_association(
                body, request_options=request_options
            ),
        )

    async def describe_local_gateway_route_table_vpc_associations(
        self,
        body: (
            ActionDescribeLocalGatewayRouteTableVpcAssociationsRequest
            | ActionDescribeLocalGatewayRouteTableVpcAssociationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified associations between VPCs and local gateway route tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_local_gateway_route_table_vpc_associations(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLocalGatewayRouteTableVpcAssociationApiWithRawResponse:
        return self._with_raw_response


class LocalGatewayRouteTableVpcAssociationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_local_gateway_route_table_vpc_association(
        self,
        body: (
            ActionCreateLocalGatewayRouteTableVpcAssociationRequest
            | ActionCreateLocalGatewayRouteTableVpcAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates the specified VPC with the specified local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLocalGatewayRouteTableVpcAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateLocalGatewayRouteTableVpcAssociationRequest
                        | ActionCreateLocalGatewayRouteTableVpcAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_local_gateway_route_table_vpc_association(
        self,
        body: (
            ActionDeleteLocalGatewayRouteTableVpcAssociationRequest
            | ActionDeleteLocalGatewayRouteTableVpcAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified association between a VPC and local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLocalGatewayRouteTableVpcAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteLocalGatewayRouteTableVpcAssociationRequest
                        | ActionDeleteLocalGatewayRouteTableVpcAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_local_gateway_route_table_vpc_associations(
        self,
        body: (
            ActionDescribeLocalGatewayRouteTableVpcAssociationsRequest
            | ActionDescribeLocalGatewayRouteTableVpcAssociationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified associations between VPCs and local gateway route tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLocalGatewayRouteTableVpcAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeLocalGatewayRouteTableVpcAssociationsRequest
                        | ActionDescribeLocalGatewayRouteTableVpcAssociationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncLocalGatewayRouteTableVpcAssociationApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_local_gateway_route_table_vpc_association(
        self,
        body: (
            ActionCreateLocalGatewayRouteTableVpcAssociationRequest
            | ActionCreateLocalGatewayRouteTableVpcAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates the specified VPC with the specified local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLocalGatewayRouteTableVpcAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateLocalGatewayRouteTableVpcAssociationRequest
                        | ActionCreateLocalGatewayRouteTableVpcAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_local_gateway_route_table_vpc_association(
        self,
        body: (
            ActionDeleteLocalGatewayRouteTableVpcAssociationRequest
            | ActionDeleteLocalGatewayRouteTableVpcAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified association between a VPC and local gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLocalGatewayRouteTableVpcAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteLocalGatewayRouteTableVpcAssociationRequest
                        | ActionDeleteLocalGatewayRouteTableVpcAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_local_gateway_route_table_vpc_associations(
        self,
        body: (
            ActionDescribeLocalGatewayRouteTableVpcAssociationsRequest
            | ActionDescribeLocalGatewayRouteTableVpcAssociationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified associations between VPCs and local gateway route tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLocalGatewayRouteTableVpcAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeLocalGatewayRouteTableVpcAssociationsRequest
                        | ActionDescribeLocalGatewayRouteTableVpcAssociationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
