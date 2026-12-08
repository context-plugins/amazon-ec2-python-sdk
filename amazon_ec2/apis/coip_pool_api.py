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
from ..models.action_create_coip_pool_request import ActionCreateCoipPoolRequest, ActionCreateCoipPoolRequestDict
from ..models.action_delete_coip_pool_request import ActionDeleteCoipPoolRequest, ActionDeleteCoipPoolRequestDict
from ..models.action_describe_coip_pools_request import (
    ActionDescribeCoipPoolsRequest,
    ActionDescribeCoipPoolsRequestDict,
)
from ..server.server import Server


class CoipPoolApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CoipPoolApiWithRawResponse(client, server, auth)

    def create_coip_pool(
        self,
        body: ActionCreateCoipPoolRequest | ActionCreateCoipPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a pool of customer-owned IP (CoIP) addresses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_coip_pool(body, request_options=request_options))

    def delete_coip_pool(
        self,
        body: ActionDeleteCoipPoolRequest | ActionDeleteCoipPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a pool of customer-owned IP (CoIP) addresses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_coip_pool(body, request_options=request_options))

    def describe_coip_pools(
        self,
        body: ActionDescribeCoipPoolsRequest | ActionDescribeCoipPoolsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified customer-owned address pools or all of your customer-owned address pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_coip_pools(body, request_options=request_options))

    @property
    def with_raw_response(self) -> CoipPoolApiWithRawResponse:
        return self._with_raw_response


class AsyncCoipPoolApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCoipPoolApiWithRawResponse(client, server, auth)

    async def create_coip_pool(
        self,
        body: ActionCreateCoipPoolRequest | ActionCreateCoipPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a pool of customer-owned IP (CoIP) addresses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_coip_pool(body, request_options=request_options))

    async def delete_coip_pool(
        self,
        body: ActionDeleteCoipPoolRequest | ActionDeleteCoipPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a pool of customer-owned IP (CoIP) addresses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_coip_pool(body, request_options=request_options))

    async def describe_coip_pools(
        self,
        body: ActionDescribeCoipPoolsRequest | ActionDescribeCoipPoolsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified customer-owned address pools or all of your customer-owned address pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_coip_pools(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCoipPoolApiWithRawResponse:
        return self._with_raw_response


class CoipPoolApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_coip_pool(
        self,
        body: ActionCreateCoipPoolRequest | ActionCreateCoipPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a pool of customer-owned IP (CoIP) addresses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCoipPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateCoipPoolRequest | ActionCreateCoipPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_coip_pool(
        self,
        body: ActionDeleteCoipPoolRequest | ActionDeleteCoipPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a pool of customer-owned IP (CoIP) addresses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCoipPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteCoipPoolRequest | ActionDeleteCoipPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_coip_pools(
        self,
        body: ActionDescribeCoipPoolsRequest | ActionDescribeCoipPoolsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified customer-owned address pools or all of your customer-owned address pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCoipPools"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeCoipPoolsRequest | ActionDescribeCoipPoolsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncCoipPoolApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_coip_pool(
        self,
        body: ActionCreateCoipPoolRequest | ActionCreateCoipPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a pool of customer-owned IP (CoIP) addresses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCoipPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateCoipPoolRequest | ActionCreateCoipPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_coip_pool(
        self,
        body: ActionDeleteCoipPoolRequest | ActionDeleteCoipPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a pool of customer-owned IP (CoIP) addresses.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCoipPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteCoipPoolRequest | ActionDeleteCoipPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_coip_pools(
        self,
        body: ActionDescribeCoipPoolsRequest | ActionDescribeCoipPoolsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified customer-owned address pools or all of your customer-owned address pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCoipPools"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeCoipPoolsRequest | ActionDescribeCoipPoolsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
