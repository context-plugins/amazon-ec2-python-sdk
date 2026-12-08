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
from ..models.action_create_transit_gateway_prefix_list_reference_request import (
    ActionCreateTransitGatewayPrefixListReferenceRequest,
    ActionCreateTransitGatewayPrefixListReferenceRequestDict,
)
from ..models.action_delete_transit_gateway_prefix_list_reference_request import (
    ActionDeleteTransitGatewayPrefixListReferenceRequest,
    ActionDeleteTransitGatewayPrefixListReferenceRequestDict,
)
from ..models.action_get_transit_gateway_prefix_list_references_request import (
    ActionGetTransitGatewayPrefixListReferencesRequest,
    ActionGetTransitGatewayPrefixListReferencesRequestDict,
)
from ..models.action_modify_transit_gateway_prefix_list_reference_request import (
    ActionModifyTransitGatewayPrefixListReferenceRequest,
    ActionModifyTransitGatewayPrefixListReferenceRequestDict,
)
from ..server.server import Server


class TransitGatewayPrefixListReferenceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayPrefixListReferenceApiWithRawResponse(client, server, auth)

    def create_transit_gateway_prefix_list_reference(
        self,
        body: (
            ActionCreateTransitGatewayPrefixListReferenceRequest
            | ActionCreateTransitGatewayPrefixListReferenceRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a reference (route) to a prefix list in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_transit_gateway_prefix_list_reference(body, request_options=request_options)
        )

    def delete_transit_gateway_prefix_list_reference(
        self,
        body: (
            ActionDeleteTransitGatewayPrefixListReferenceRequest
            | ActionDeleteTransitGatewayPrefixListReferenceRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a reference (route) to a prefix list in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_transit_gateway_prefix_list_reference(body, request_options=request_options)
        )

    def get_transit_gateway_prefix_list_references(
        self,
        body: (
            ActionGetTransitGatewayPrefixListReferencesRequest | ActionGetTransitGatewayPrefixListReferencesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the prefix list references in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_transit_gateway_prefix_list_references(body, request_options=request_options)
        )

    def modify_transit_gateway_prefix_list_reference(
        self,
        body: (
            ActionModifyTransitGatewayPrefixListReferenceRequest
            | ActionModifyTransitGatewayPrefixListReferenceRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a reference (route) to a prefix list in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_transit_gateway_prefix_list_reference(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TransitGatewayPrefixListReferenceApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayPrefixListReferenceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayPrefixListReferenceApiWithRawResponse(client, server, auth)

    async def create_transit_gateway_prefix_list_reference(
        self,
        body: (
            ActionCreateTransitGatewayPrefixListReferenceRequest
            | ActionCreateTransitGatewayPrefixListReferenceRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a reference (route) to a prefix list in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_transit_gateway_prefix_list_reference(
                body, request_options=request_options
            ),
        )

    async def delete_transit_gateway_prefix_list_reference(
        self,
        body: (
            ActionDeleteTransitGatewayPrefixListReferenceRequest
            | ActionDeleteTransitGatewayPrefixListReferenceRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a reference (route) to a prefix list in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_transit_gateway_prefix_list_reference(
                body, request_options=request_options
            ),
        )

    async def get_transit_gateway_prefix_list_references(
        self,
        body: (
            ActionGetTransitGatewayPrefixListReferencesRequest | ActionGetTransitGatewayPrefixListReferencesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the prefix list references in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_transit_gateway_prefix_list_references(
                body, request_options=request_options
            ),
        )

    async def modify_transit_gateway_prefix_list_reference(
        self,
        body: (
            ActionModifyTransitGatewayPrefixListReferenceRequest
            | ActionModifyTransitGatewayPrefixListReferenceRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a reference (route) to a prefix list in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_transit_gateway_prefix_list_reference(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayPrefixListReferenceApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayPrefixListReferenceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_transit_gateway_prefix_list_reference(
        self,
        body: (
            ActionCreateTransitGatewayPrefixListReferenceRequest
            | ActionCreateTransitGatewayPrefixListReferenceRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a reference (route) to a prefix list in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayPrefixListReference"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayPrefixListReferenceRequest
                        | ActionCreateTransitGatewayPrefixListReferenceRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_prefix_list_reference(
        self,
        body: (
            ActionDeleteTransitGatewayPrefixListReferenceRequest
            | ActionDeleteTransitGatewayPrefixListReferenceRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a reference (route) to a prefix list in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayPrefixListReference"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayPrefixListReferenceRequest
                        | ActionDeleteTransitGatewayPrefixListReferenceRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_transit_gateway_prefix_list_references(
        self,
        body: (
            ActionGetTransitGatewayPrefixListReferencesRequest | ActionGetTransitGatewayPrefixListReferencesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets information about the prefix list references in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTransitGatewayPrefixListReferences"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetTransitGatewayPrefixListReferencesRequest
                        | ActionGetTransitGatewayPrefixListReferencesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_transit_gateway_prefix_list_reference(
        self,
        body: (
            ActionModifyTransitGatewayPrefixListReferenceRequest
            | ActionModifyTransitGatewayPrefixListReferenceRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a reference (route) to a prefix list in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTransitGatewayPrefixListReference"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyTransitGatewayPrefixListReferenceRequest
                        | ActionModifyTransitGatewayPrefixListReferenceRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayPrefixListReferenceApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_transit_gateway_prefix_list_reference(
        self,
        body: (
            ActionCreateTransitGatewayPrefixListReferenceRequest
            | ActionCreateTransitGatewayPrefixListReferenceRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a reference (route) to a prefix list in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayPrefixListReference"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayPrefixListReferenceRequest
                        | ActionCreateTransitGatewayPrefixListReferenceRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_prefix_list_reference(
        self,
        body: (
            ActionDeleteTransitGatewayPrefixListReferenceRequest
            | ActionDeleteTransitGatewayPrefixListReferenceRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a reference (route) to a prefix list in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayPrefixListReference"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayPrefixListReferenceRequest
                        | ActionDeleteTransitGatewayPrefixListReferenceRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_transit_gateway_prefix_list_references(
        self,
        body: (
            ActionGetTransitGatewayPrefixListReferencesRequest | ActionGetTransitGatewayPrefixListReferencesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets information about the prefix list references in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTransitGatewayPrefixListReferences"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetTransitGatewayPrefixListReferencesRequest
                        | ActionGetTransitGatewayPrefixListReferencesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_transit_gateway_prefix_list_reference(
        self,
        body: (
            ActionModifyTransitGatewayPrefixListReferenceRequest
            | ActionModifyTransitGatewayPrefixListReferenceRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a reference (route) to a prefix list in a specified transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTransitGatewayPrefixListReference"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyTransitGatewayPrefixListReferenceRequest
                        | ActionModifyTransitGatewayPrefixListReferenceRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
