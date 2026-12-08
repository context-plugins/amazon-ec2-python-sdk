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
from ..models.action_create_transit_gateway_metering_policy_entry_request import (
    ActionCreateTransitGatewayMeteringPolicyEntryRequest,
    ActionCreateTransitGatewayMeteringPolicyEntryRequestDict,
)
from ..models.action_delete_transit_gateway_metering_policy_entry_request import (
    ActionDeleteTransitGatewayMeteringPolicyEntryRequest,
    ActionDeleteTransitGatewayMeteringPolicyEntryRequestDict,
)
from ..models.action_get_transit_gateway_metering_policy_entries_request import (
    ActionGetTransitGatewayMeteringPolicyEntriesRequest,
    ActionGetTransitGatewayMeteringPolicyEntriesRequestDict,
)
from ..server.server import Server


class TransitGatewayMeteringPolicyEntryApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayMeteringPolicyEntryApiWithRawResponse(client, server, auth)

    def create_transit_gateway_metering_policy_entry(
        self,
        body: (
            ActionCreateTransitGatewayMeteringPolicyEntryRequest
            | ActionCreateTransitGatewayMeteringPolicyEntryRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an entry in a transit gateway metering policy to define traffic measurement rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_transit_gateway_metering_policy_entry(body, request_options=request_options)
        )

    def delete_transit_gateway_metering_policy_entry(
        self,
        body: (
            ActionDeleteTransitGatewayMeteringPolicyEntryRequest
            | ActionDeleteTransitGatewayMeteringPolicyEntryRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an entry from a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_transit_gateway_metering_policy_entry(body, request_options=request_options)
        )

    def get_transit_gateway_metering_policy_entries(
        self,
        body: (
            ActionGetTransitGatewayMeteringPolicyEntriesRequest
            | ActionGetTransitGatewayMeteringPolicyEntriesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the entries for a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_transit_gateway_metering_policy_entries(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TransitGatewayMeteringPolicyEntryApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayMeteringPolicyEntryApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayMeteringPolicyEntryApiWithRawResponse(client, server, auth)

    async def create_transit_gateway_metering_policy_entry(
        self,
        body: (
            ActionCreateTransitGatewayMeteringPolicyEntryRequest
            | ActionCreateTransitGatewayMeteringPolicyEntryRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an entry in a transit gateway metering policy to define traffic measurement rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_transit_gateway_metering_policy_entry(
                body, request_options=request_options
            ),
        )

    async def delete_transit_gateway_metering_policy_entry(
        self,
        body: (
            ActionDeleteTransitGatewayMeteringPolicyEntryRequest
            | ActionDeleteTransitGatewayMeteringPolicyEntryRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an entry from a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_transit_gateway_metering_policy_entry(
                body, request_options=request_options
            ),
        )

    async def get_transit_gateway_metering_policy_entries(
        self,
        body: (
            ActionGetTransitGatewayMeteringPolicyEntriesRequest
            | ActionGetTransitGatewayMeteringPolicyEntriesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the entries for a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_transit_gateway_metering_policy_entries(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayMeteringPolicyEntryApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayMeteringPolicyEntryApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_transit_gateway_metering_policy_entry(
        self,
        body: (
            ActionCreateTransitGatewayMeteringPolicyEntryRequest
            | ActionCreateTransitGatewayMeteringPolicyEntryRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an entry in a transit gateway metering policy to define traffic measurement rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayMeteringPolicyEntry"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayMeteringPolicyEntryRequest
                        | ActionCreateTransitGatewayMeteringPolicyEntryRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_metering_policy_entry(
        self,
        body: (
            ActionDeleteTransitGatewayMeteringPolicyEntryRequest
            | ActionDeleteTransitGatewayMeteringPolicyEntryRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an entry from a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayMeteringPolicyEntry"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayMeteringPolicyEntryRequest
                        | ActionDeleteTransitGatewayMeteringPolicyEntryRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_transit_gateway_metering_policy_entries(
        self,
        body: (
            ActionGetTransitGatewayMeteringPolicyEntriesRequest
            | ActionGetTransitGatewayMeteringPolicyEntriesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Retrieves the entries for a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTransitGatewayMeteringPolicyEntries"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetTransitGatewayMeteringPolicyEntriesRequest
                        | ActionGetTransitGatewayMeteringPolicyEntriesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayMeteringPolicyEntryApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_transit_gateway_metering_policy_entry(
        self,
        body: (
            ActionCreateTransitGatewayMeteringPolicyEntryRequest
            | ActionCreateTransitGatewayMeteringPolicyEntryRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an entry in a transit gateway metering policy to define traffic measurement rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayMeteringPolicyEntry"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayMeteringPolicyEntryRequest
                        | ActionCreateTransitGatewayMeteringPolicyEntryRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_metering_policy_entry(
        self,
        body: (
            ActionDeleteTransitGatewayMeteringPolicyEntryRequest
            | ActionDeleteTransitGatewayMeteringPolicyEntryRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an entry from a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayMeteringPolicyEntry"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayMeteringPolicyEntryRequest
                        | ActionDeleteTransitGatewayMeteringPolicyEntryRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_transit_gateway_metering_policy_entries(
        self,
        body: (
            ActionGetTransitGatewayMeteringPolicyEntriesRequest
            | ActionGetTransitGatewayMeteringPolicyEntriesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Retrieves the entries for a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTransitGatewayMeteringPolicyEntries"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetTransitGatewayMeteringPolicyEntriesRequest
                        | ActionGetTransitGatewayMeteringPolicyEntriesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
