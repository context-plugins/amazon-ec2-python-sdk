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
from ..models.action_associate_transit_gateway_policy_table_request import (
    ActionAssociateTransitGatewayPolicyTableRequest,
    ActionAssociateTransitGatewayPolicyTableRequestDict,
)
from ..models.action_create_transit_gateway_policy_table_request import (
    ActionCreateTransitGatewayPolicyTableRequest,
    ActionCreateTransitGatewayPolicyTableRequestDict,
)
from ..models.action_delete_transit_gateway_policy_table_request import (
    ActionDeleteTransitGatewayPolicyTableRequest,
    ActionDeleteTransitGatewayPolicyTableRequestDict,
)
from ..models.action_describe_transit_gateway_policy_tables_request import (
    ActionDescribeTransitGatewayPolicyTablesRequest,
    ActionDescribeTransitGatewayPolicyTablesRequestDict,
)
from ..models.action_disassociate_transit_gateway_policy_table_request import (
    ActionDisassociateTransitGatewayPolicyTableRequest,
    ActionDisassociateTransitGatewayPolicyTableRequestDict,
)
from ..server.server import Server


class TransitGatewayPolicyTableApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayPolicyTableApiWithRawResponse(client, server, auth)

    def associate_transit_gateway_policy_table(
        self,
        body: ActionAssociateTransitGatewayPolicyTableRequest | ActionAssociateTransitGatewayPolicyTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the specified transit gateway attachment with a transit gateway policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.associate_transit_gateway_policy_table(body, request_options=request_options)
        )

    def create_transit_gateway_policy_table(
        self,
        body: ActionCreateTransitGatewayPolicyTableRequest | ActionCreateTransitGatewayPolicyTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transit gateway policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_transit_gateway_policy_table(body, request_options=request_options)
        )

    def delete_transit_gateway_policy_table(
        self,
        body: ActionDeleteTransitGatewayPolicyTableRequest | ActionDeleteTransitGatewayPolicyTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified transit gateway policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_transit_gateway_policy_table(body, request_options=request_options)
        )

    def describe_transit_gateway_policy_tables(
        self,
        body: ActionDescribeTransitGatewayPolicyTablesRequest | ActionDescribeTransitGatewayPolicyTablesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more transit gateway route policy tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_transit_gateway_policy_tables(body, request_options=request_options)
        )

    def disassociate_transit_gateway_policy_table(
        self,
        body: (
            ActionDisassociateTransitGatewayPolicyTableRequest | ActionDisassociateTransitGatewayPolicyTableRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the association between an an attachment and a policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_transit_gateway_policy_table(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TransitGatewayPolicyTableApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayPolicyTableApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayPolicyTableApiWithRawResponse(client, server, auth)

    async def associate_transit_gateway_policy_table(
        self,
        body: ActionAssociateTransitGatewayPolicyTableRequest | ActionAssociateTransitGatewayPolicyTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the specified transit gateway attachment with a transit gateway policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_transit_gateway_policy_table(body, request_options=request_options)
        )

    async def create_transit_gateway_policy_table(
        self,
        body: ActionCreateTransitGatewayPolicyTableRequest | ActionCreateTransitGatewayPolicyTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a transit gateway policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_transit_gateway_policy_table(body, request_options=request_options)
        )

    async def delete_transit_gateway_policy_table(
        self,
        body: ActionDeleteTransitGatewayPolicyTableRequest | ActionDeleteTransitGatewayPolicyTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified transit gateway policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_transit_gateway_policy_table(body, request_options=request_options)
        )

    async def describe_transit_gateway_policy_tables(
        self,
        body: ActionDescribeTransitGatewayPolicyTablesRequest | ActionDescribeTransitGatewayPolicyTablesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more transit gateway route policy tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_transit_gateway_policy_tables(body, request_options=request_options)
        )

    async def disassociate_transit_gateway_policy_table(
        self,
        body: (
            ActionDisassociateTransitGatewayPolicyTableRequest | ActionDisassociateTransitGatewayPolicyTableRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the association between an an attachment and a policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_transit_gateway_policy_table(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayPolicyTableApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayPolicyTableApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_transit_gateway_policy_table(
        self,
        body: ActionAssociateTransitGatewayPolicyTableRequest | ActionAssociateTransitGatewayPolicyTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates the specified transit gateway attachment with a transit gateway policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateTransitGatewayPolicyTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAssociateTransitGatewayPolicyTableRequest
                        | ActionAssociateTransitGatewayPolicyTableRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_transit_gateway_policy_table(
        self,
        body: ActionCreateTransitGatewayPolicyTableRequest | ActionCreateTransitGatewayPolicyTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a transit gateway policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayPolicyTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTransitGatewayPolicyTableRequest | ActionCreateTransitGatewayPolicyTableRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_policy_table(
        self,
        body: ActionDeleteTransitGatewayPolicyTableRequest | ActionDeleteTransitGatewayPolicyTableRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified transit gateway policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayPolicyTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTransitGatewayPolicyTableRequest | ActionDeleteTransitGatewayPolicyTableRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_transit_gateway_policy_tables(
        self,
        body: ActionDescribeTransitGatewayPolicyTablesRequest | ActionDescribeTransitGatewayPolicyTablesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more transit gateway route policy tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayPolicyTables"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayPolicyTablesRequest
                        | ActionDescribeTransitGatewayPolicyTablesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disassociate_transit_gateway_policy_table(
        self,
        body: (
            ActionDisassociateTransitGatewayPolicyTableRequest | ActionDisassociateTransitGatewayPolicyTableRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Removes the association between an an attachment and a policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateTransitGatewayPolicyTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisassociateTransitGatewayPolicyTableRequest
                        | ActionDisassociateTransitGatewayPolicyTableRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayPolicyTableApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_transit_gateway_policy_table(
        self,
        body: ActionAssociateTransitGatewayPolicyTableRequest | ActionAssociateTransitGatewayPolicyTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates the specified transit gateway attachment with a transit gateway policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateTransitGatewayPolicyTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAssociateTransitGatewayPolicyTableRequest
                        | ActionAssociateTransitGatewayPolicyTableRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_transit_gateway_policy_table(
        self,
        body: ActionCreateTransitGatewayPolicyTableRequest | ActionCreateTransitGatewayPolicyTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a transit gateway policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayPolicyTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTransitGatewayPolicyTableRequest | ActionCreateTransitGatewayPolicyTableRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_policy_table(
        self,
        body: ActionDeleteTransitGatewayPolicyTableRequest | ActionDeleteTransitGatewayPolicyTableRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified transit gateway policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayPolicyTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTransitGatewayPolicyTableRequest | ActionDeleteTransitGatewayPolicyTableRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_transit_gateway_policy_tables(
        self,
        body: ActionDescribeTransitGatewayPolicyTablesRequest | ActionDescribeTransitGatewayPolicyTablesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more transit gateway route policy tables.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayPolicyTables"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayPolicyTablesRequest
                        | ActionDescribeTransitGatewayPolicyTablesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disassociate_transit_gateway_policy_table(
        self,
        body: (
            ActionDisassociateTransitGatewayPolicyTableRequest | ActionDisassociateTransitGatewayPolicyTableRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Removes the association between an an attachment and a policy table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateTransitGatewayPolicyTable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisassociateTransitGatewayPolicyTableRequest
                        | ActionDisassociateTransitGatewayPolicyTableRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
