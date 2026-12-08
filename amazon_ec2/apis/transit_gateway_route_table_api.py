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
from ..models.action_associate_transit_gateway_route_table_request import (
    ActionAssociateTransitGatewayRouteTableRequest,
    ActionAssociateTransitGatewayRouteTableRequestDict,
)
from ..models.action_create_transit_gateway_route_table_request import (
    ActionCreateTransitGatewayRouteTableRequest,
    ActionCreateTransitGatewayRouteTableRequestDict,
)
from ..models.action_delete_transit_gateway_route_table_request import (
    ActionDeleteTransitGatewayRouteTableRequest,
    ActionDeleteTransitGatewayRouteTableRequestDict,
)
from ..models.action_describe_transit_gateway_route_tables_request import (
    ActionDescribeTransitGatewayRouteTablesRequest,
    ActionDescribeTransitGatewayRouteTablesRequestDict,
)
from ..models.action_disassociate_transit_gateway_route_table_request import (
    ActionDisassociateTransitGatewayRouteTableRequest,
    ActionDisassociateTransitGatewayRouteTableRequestDict,
)
from ..server.server import Server


class TransitGatewayRouteTableApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayRouteTableApiWithRawResponse(client, server, auth)

    def associate_transit_gateway_route_table(
        self,
        body: ActionAssociateTransitGatewayRouteTableRequest | ActionAssociateTransitGatewayRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the specified attachment with the specified transit gateway route table. You can associate only
        one route table with an attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.associate_transit_gateway_route_table(body, request_options=request_options)
        )

    def create_transit_gateway_route_table(
        self,
        body: ActionCreateTransitGatewayRouteTableRequest | ActionCreateTransitGatewayRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a route table for the specified transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_transit_gateway_route_table(body, request_options=request_options))

    def delete_transit_gateway_route_table(
        self,
        body: ActionDeleteTransitGatewayRouteTableRequest | ActionDeleteTransitGatewayRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified transit gateway route table. Before you can delete a transit gateway route table, you
        must disassociate all attachments from it by using DisassociateTransitGatewayRouteTable and wait for the
        disassociations to complete. You can't delete a transit gateway route table that is the default association
        route table or default propagation route table for the transit gateway. To change the default route tables, use
        ModifyTransitGateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_transit_gateway_route_table(body, request_options=request_options))

    def describe_transit_gateway_route_tables(
        self,
        body: ActionDescribeTransitGatewayRouteTablesRequest | ActionDescribeTransitGatewayRouteTablesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more transit gateway route tables. By default, all transit gateway route tables are
        described. Alternatively, you can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_transit_gateway_route_tables(body, request_options=request_options)
        )

    def disassociate_transit_gateway_route_table(
        self,
        body: ActionDisassociateTransitGatewayRouteTableRequest | ActionDisassociateTransitGatewayRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a resource attachment from a transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_transit_gateway_route_table(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TransitGatewayRouteTableApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayRouteTableApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayRouteTableApiWithRawResponse(client, server, auth)

    async def associate_transit_gateway_route_table(
        self,
        body: ActionAssociateTransitGatewayRouteTableRequest | ActionAssociateTransitGatewayRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the specified attachment with the specified transit gateway route table. You can associate only
        one route table with an attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_transit_gateway_route_table(body, request_options=request_options)
        )

    async def create_transit_gateway_route_table(
        self,
        body: ActionCreateTransitGatewayRouteTableRequest | ActionCreateTransitGatewayRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a route table for the specified transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_transit_gateway_route_table(body, request_options=request_options)
        )

    async def delete_transit_gateway_route_table(
        self,
        body: ActionDeleteTransitGatewayRouteTableRequest | ActionDeleteTransitGatewayRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified transit gateway route table. Before you can delete a transit gateway route table, you
        must disassociate all attachments from it by using DisassociateTransitGatewayRouteTable and wait for the
        disassociations to complete. You can't delete a transit gateway route table that is the default association
        route table or default propagation route table for the transit gateway. To change the default route tables, use
        ModifyTransitGateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_transit_gateway_route_table(body, request_options=request_options)
        )

    async def describe_transit_gateway_route_tables(
        self,
        body: ActionDescribeTransitGatewayRouteTablesRequest | ActionDescribeTransitGatewayRouteTablesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more transit gateway route tables. By default, all transit gateway route tables are
        described. Alternatively, you can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_transit_gateway_route_tables(body, request_options=request_options)
        )

    async def disassociate_transit_gateway_route_table(
        self,
        body: ActionDisassociateTransitGatewayRouteTableRequest | ActionDisassociateTransitGatewayRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a resource attachment from a transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_transit_gateway_route_table(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayRouteTableApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayRouteTableApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_transit_gateway_route_table(
        self,
        body: ActionAssociateTransitGatewayRouteTableRequest | ActionAssociateTransitGatewayRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates the specified attachment with the specified transit gateway route table. You can associate only
        one route table with an attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateTransitGatewayRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionAssociateTransitGatewayRouteTableRequest | ActionAssociateTransitGatewayRouteTableRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_transit_gateway_route_table(
        self,
        body: ActionCreateTransitGatewayRouteTableRequest | ActionCreateTransitGatewayRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a route table for the specified transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTransitGatewayRouteTableRequest | ActionCreateTransitGatewayRouteTableRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_route_table(
        self,
        body: ActionDeleteTransitGatewayRouteTableRequest | ActionDeleteTransitGatewayRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified transit gateway route table. Before you can delete a transit gateway route table, you
        must disassociate all attachments from it by using DisassociateTransitGatewayRouteTable and wait for the
        disassociations to complete. You can't delete a transit gateway route table that is the default association
        route table or default propagation route table for the transit gateway. To change the default route tables, use
        ModifyTransitGateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTransitGatewayRouteTableRequest | ActionDeleteTransitGatewayRouteTableRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_transit_gateway_route_tables(
        self,
        body: ActionDescribeTransitGatewayRouteTablesRequest | ActionDescribeTransitGatewayRouteTablesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more transit gateway route tables. By default, all transit gateway route tables are
        described. Alternatively, you can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayRouteTables"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeTransitGatewayRouteTablesRequest | ActionDescribeTransitGatewayRouteTablesRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disassociate_transit_gateway_route_table(
        self,
        body: ActionDisassociateTransitGatewayRouteTableRequest | ActionDisassociateTransitGatewayRouteTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates a resource attachment from a transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateTransitGatewayRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisassociateTransitGatewayRouteTableRequest
                        | ActionDisassociateTransitGatewayRouteTableRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayRouteTableApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_transit_gateway_route_table(
        self,
        body: ActionAssociateTransitGatewayRouteTableRequest | ActionAssociateTransitGatewayRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates the specified attachment with the specified transit gateway route table. You can associate only
        one route table with an attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateTransitGatewayRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionAssociateTransitGatewayRouteTableRequest | ActionAssociateTransitGatewayRouteTableRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_transit_gateway_route_table(
        self,
        body: ActionCreateTransitGatewayRouteTableRequest | ActionCreateTransitGatewayRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a route table for the specified transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTransitGatewayRouteTableRequest | ActionCreateTransitGatewayRouteTableRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_route_table(
        self,
        body: ActionDeleteTransitGatewayRouteTableRequest | ActionDeleteTransitGatewayRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified transit gateway route table. Before you can delete a transit gateway route table, you
        must disassociate all attachments from it by using DisassociateTransitGatewayRouteTable and wait for the
        disassociations to complete. You can't delete a transit gateway route table that is the default association
        route table or default propagation route table for the transit gateway. To change the default route tables, use
        ModifyTransitGateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTransitGatewayRouteTableRequest | ActionDeleteTransitGatewayRouteTableRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_transit_gateway_route_tables(
        self,
        body: ActionDescribeTransitGatewayRouteTablesRequest | ActionDescribeTransitGatewayRouteTablesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more transit gateway route tables. By default, all transit gateway route tables are
        described. Alternatively, you can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayRouteTables"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeTransitGatewayRouteTablesRequest | ActionDescribeTransitGatewayRouteTablesRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disassociate_transit_gateway_route_table(
        self,
        body: ActionDisassociateTransitGatewayRouteTableRequest | ActionDisassociateTransitGatewayRouteTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates a resource attachment from a transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateTransitGatewayRouteTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisassociateTransitGatewayRouteTableRequest
                        | ActionDisassociateTransitGatewayRouteTableRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
