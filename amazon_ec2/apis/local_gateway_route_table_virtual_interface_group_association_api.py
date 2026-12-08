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
from ..models.action_create_local_gateway_route_table_virtual_interface_group_association_request import (
    ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest,
    ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict,
)
from ..models.action_delete_local_gateway_route_table_virtual_interface_group_association_request import (
    ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest,
    ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict,
)
from ..models.action_describe_local_gateway_route_table_virtual_interface_group_associations_request import (
    ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest,
    ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict,
)
from ..server.server import Server


class LocalGatewayRouteTableVirtualInterfaceGroupAssociationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocalGatewayRouteTableVirtualInterfaceGroupAssociationApiWithRawResponse(
            client, server, auth
        )

    def create_local_gateway_route_table_virtual_interface_group_association(
        self,
        body: (
            ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest
            | ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a local gateway route table virtual interface group association.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_local_gateway_route_table_virtual_interface_group_association(
                body, request_options=request_options
            ),
        )

    def delete_local_gateway_route_table_virtual_interface_group_association(
        self,
        body: (
            ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest
            | ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a local gateway route table virtual interface group association.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_local_gateway_route_table_virtual_interface_group_association(
                body, request_options=request_options
            ),
        )

    def describe_local_gateway_route_table_virtual_interface_group_associations(
        self,
        body: (
            ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest
            | ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the associations between virtual interface groups and local gateway route tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_local_gateway_route_table_virtual_interface_group_associations(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> LocalGatewayRouteTableVirtualInterfaceGroupAssociationApiWithRawResponse:
        return self._with_raw_response


class AsyncLocalGatewayRouteTableVirtualInterfaceGroupAssociationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocalGatewayRouteTableVirtualInterfaceGroupAssociationApiWithRawResponse(
            client, server, auth
        )

    async def create_local_gateway_route_table_virtual_interface_group_association(
        self,
        body: (
            ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest
            | ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a local gateway route table virtual interface group association.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_local_gateway_route_table_virtual_interface_group_association(
                body, request_options=request_options
            ),
        )

    async def delete_local_gateway_route_table_virtual_interface_group_association(
        self,
        body: (
            ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest
            | ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a local gateway route table virtual interface group association.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_local_gateway_route_table_virtual_interface_group_association(
                body, request_options=request_options
            ),
        )

    async def describe_local_gateway_route_table_virtual_interface_group_associations(
        self,
        body: (
            ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest
            | ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the associations between virtual interface groups and local gateway route tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_local_gateway_route_table_virtual_interface_group_associations(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLocalGatewayRouteTableVirtualInterfaceGroupAssociationApiWithRawResponse:
        return self._with_raw_response


class LocalGatewayRouteTableVirtualInterfaceGroupAssociationApiWithRawResponse(
    SecuredRawResponse[RawClient, Server, AuthSchemes]
):
    def create_local_gateway_route_table_virtual_interface_group_association(
        self,
        body: (
            ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest
            | ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a local gateway route table virtual interface group association.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest
                        | ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_local_gateway_route_table_virtual_interface_group_association(
        self,
        body: (
            ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest
            | ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a local gateway route table virtual interface group association.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest
                        | ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_local_gateway_route_table_virtual_interface_group_associations(
        self,
        body: (
            ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest
            | ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the associations between virtual interface groups and local gateway route tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/?Action=DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest
                        | ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncLocalGatewayRouteTableVirtualInterfaceGroupAssociationApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_local_gateway_route_table_virtual_interface_group_association(
        self,
        body: (
            ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest
            | ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a local gateway route table virtual interface group association.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest
                        | ActionCreateLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_local_gateway_route_table_virtual_interface_group_association(
        self,
        body: (
            ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest
            | ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a local gateway route table virtual interface group association.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequest
                        | ActionDeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_local_gateway_route_table_virtual_interface_group_associations(
        self,
        body: (
            ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest
            | ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the associations between virtual interface groups and local gateway route tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/?Action=DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest
                        | ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
