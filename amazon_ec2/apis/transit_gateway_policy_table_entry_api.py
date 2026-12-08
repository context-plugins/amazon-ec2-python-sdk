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
from ..models.action_create_transit_gateway_policy_table_entry_request import (
    ActionCreateTransitGatewayPolicyTableEntryRequest,
    ActionCreateTransitGatewayPolicyTableEntryRequestDict,
)
from ..models.action_delete_transit_gateway_policy_table_entry_request import (
    ActionDeleteTransitGatewayPolicyTableEntryRequest,
    ActionDeleteTransitGatewayPolicyTableEntryRequestDict,
)
from ..models.action_get_transit_gateway_policy_table_entries_request import (
    ActionGetTransitGatewayPolicyTableEntriesRequest,
    ActionGetTransitGatewayPolicyTableEntriesRequestDict,
)
from ..models.action_modify_transit_gateway_policy_table_entry_request import (
    ActionModifyTransitGatewayPolicyTableEntryRequest,
    ActionModifyTransitGatewayPolicyTableEntryRequestDict,
)
from ..server.server import Server


class TransitGatewayPolicyTableEntryApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayPolicyTableEntryApiWithRawResponse(client, server, auth)

    def create_transit_gateway_policy_table_entry(
        self,
        body: ActionCreateTransitGatewayPolicyTableEntryRequest | ActionCreateTransitGatewayPolicyTableEntryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an entry in a transit gateway policy table to route matching traffic to a specified route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_transit_gateway_policy_table_entry(body, request_options=request_options)
        )

    def delete_transit_gateway_policy_table_entry(
        self,
        body: ActionDeleteTransitGatewayPolicyTableEntryRequest | ActionDeleteTransitGatewayPolicyTableEntryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified transit gateway policy table entry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_transit_gateway_policy_table_entry(body, request_options=request_options)
        )

    def get_transit_gateway_policy_table_entries(
        self,
        body: ActionGetTransitGatewayPolicyTableEntriesRequest | ActionGetTransitGatewayPolicyTableEntriesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of transit gateway policy table entries.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_transit_gateway_policy_table_entries(body, request_options=request_options)
        )

    def modify_transit_gateway_policy_table_entry(
        self,
        body: ActionModifyTransitGatewayPolicyTableEntryRequest | ActionModifyTransitGatewayPolicyTableEntryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified transit gateway policy table entry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_transit_gateway_policy_table_entry(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TransitGatewayPolicyTableEntryApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayPolicyTableEntryApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayPolicyTableEntryApiWithRawResponse(client, server, auth)

    async def create_transit_gateway_policy_table_entry(
        self,
        body: ActionCreateTransitGatewayPolicyTableEntryRequest | ActionCreateTransitGatewayPolicyTableEntryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an entry in a transit gateway policy table to route matching traffic to a specified route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_transit_gateway_policy_table_entry(
                body, request_options=request_options
            ),
        )

    async def delete_transit_gateway_policy_table_entry(
        self,
        body: ActionDeleteTransitGatewayPolicyTableEntryRequest | ActionDeleteTransitGatewayPolicyTableEntryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified transit gateway policy table entry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_transit_gateway_policy_table_entry(
                body, request_options=request_options
            ),
        )

    async def get_transit_gateway_policy_table_entries(
        self,
        body: ActionGetTransitGatewayPolicyTableEntriesRequest | ActionGetTransitGatewayPolicyTableEntriesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of transit gateway policy table entries.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_transit_gateway_policy_table_entries(
                body, request_options=request_options
            ),
        )

    async def modify_transit_gateway_policy_table_entry(
        self,
        body: ActionModifyTransitGatewayPolicyTableEntryRequest | ActionModifyTransitGatewayPolicyTableEntryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified transit gateway policy table entry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_transit_gateway_policy_table_entry(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayPolicyTableEntryApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayPolicyTableEntryApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_transit_gateway_policy_table_entry(
        self,
        body: ActionCreateTransitGatewayPolicyTableEntryRequest | ActionCreateTransitGatewayPolicyTableEntryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an entry in a transit gateway policy table to route matching traffic to a specified route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayPolicyTableEntry"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayPolicyTableEntryRequest
                        | ActionCreateTransitGatewayPolicyTableEntryRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_policy_table_entry(
        self,
        body: ActionDeleteTransitGatewayPolicyTableEntryRequest | ActionDeleteTransitGatewayPolicyTableEntryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified transit gateway policy table entry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayPolicyTableEntry"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayPolicyTableEntryRequest
                        | ActionDeleteTransitGatewayPolicyTableEntryRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_transit_gateway_policy_table_entries(
        self,
        body: ActionGetTransitGatewayPolicyTableEntriesRequest | ActionGetTransitGatewayPolicyTableEntriesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a list of transit gateway policy table entries.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTransitGatewayPolicyTableEntries"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetTransitGatewayPolicyTableEntriesRequest
                        | ActionGetTransitGatewayPolicyTableEntriesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_transit_gateway_policy_table_entry(
        self,
        body: ActionModifyTransitGatewayPolicyTableEntryRequest | ActionModifyTransitGatewayPolicyTableEntryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified transit gateway policy table entry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTransitGatewayPolicyTableEntry"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyTransitGatewayPolicyTableEntryRequest
                        | ActionModifyTransitGatewayPolicyTableEntryRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayPolicyTableEntryApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_transit_gateway_policy_table_entry(
        self,
        body: ActionCreateTransitGatewayPolicyTableEntryRequest | ActionCreateTransitGatewayPolicyTableEntryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an entry in a transit gateway policy table to route matching traffic to a specified route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayPolicyTableEntry"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayPolicyTableEntryRequest
                        | ActionCreateTransitGatewayPolicyTableEntryRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_policy_table_entry(
        self,
        body: ActionDeleteTransitGatewayPolicyTableEntryRequest | ActionDeleteTransitGatewayPolicyTableEntryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified transit gateway policy table entry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayPolicyTableEntry"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayPolicyTableEntryRequest
                        | ActionDeleteTransitGatewayPolicyTableEntryRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_transit_gateway_policy_table_entries(
        self,
        body: ActionGetTransitGatewayPolicyTableEntriesRequest | ActionGetTransitGatewayPolicyTableEntriesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a list of transit gateway policy table entries.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTransitGatewayPolicyTableEntries"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetTransitGatewayPolicyTableEntriesRequest
                        | ActionGetTransitGatewayPolicyTableEntriesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_transit_gateway_policy_table_entry(
        self,
        body: ActionModifyTransitGatewayPolicyTableEntryRequest | ActionModifyTransitGatewayPolicyTableEntryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified transit gateway policy table entry.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTransitGatewayPolicyTableEntry"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyTransitGatewayPolicyTableEntryRequest
                        | ActionModifyTransitGatewayPolicyTableEntryRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
