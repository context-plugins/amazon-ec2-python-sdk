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
from ..models.action_create_public_ipv4_pool_request import (
    ActionCreatePublicIpv4PoolRequest,
    ActionCreatePublicIpv4PoolRequestDict,
)
from ..models.action_delete_public_ipv4_pool_request import (
    ActionDeletePublicIpv4PoolRequest,
    ActionDeletePublicIpv4PoolRequestDict,
)
from ..models.action_describe_public_ipv4_pools_request import (
    ActionDescribePublicIpv4PoolsRequest,
    ActionDescribePublicIpv4PoolsRequestDict,
)
from ..server.server import Server


class PublicIpv4PoolApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PublicIpv4PoolApiWithRawResponse(client, server, auth)

    def create_public_ipv4_pool(
        self,
        body: ActionCreatePublicIpv4PoolRequest | ActionCreatePublicIpv4PoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a public IPv4 address pool. A public IPv4 pool is an EC2 IP address pool required for the public IPv4
        CIDRs that you own and bring to Amazon Web Services to manage with IPAM. IPv6 addresses you bring to Amazon Web
        Services, however, use IPAM pools only. To monitor the status of pool creation, use DescribePublicIpv4Pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_public_ipv4_pool(body, request_options=request_options))

    def delete_public_ipv4_pool(
        self,
        body: ActionDeletePublicIpv4PoolRequest | ActionDeletePublicIpv4PoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a public IPv4 pool. A public IPv4 pool is an EC2 IP address pool required for the public IPv4 CIDRs
        that you own and bring to Amazon Web Services to manage with IPAM. IPv6 addresses you bring to Amazon Web
        Services, however, use IPAM pools only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_public_ipv4_pool(body, request_options=request_options))

    def describe_public_ipv4_pools(
        self,
        body: ActionDescribePublicIpv4PoolsRequest | ActionDescribePublicIpv4PoolsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified IPv4 address pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_public_ipv4_pools(body, request_options=request_options))

    @property
    def with_raw_response(self) -> PublicIpv4PoolApiWithRawResponse:
        return self._with_raw_response


class AsyncPublicIpv4PoolApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPublicIpv4PoolApiWithRawResponse(client, server, auth)

    async def create_public_ipv4_pool(
        self,
        body: ActionCreatePublicIpv4PoolRequest | ActionCreatePublicIpv4PoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a public IPv4 address pool. A public IPv4 pool is an EC2 IP address pool required for the public IPv4
        CIDRs that you own and bring to Amazon Web Services to manage with IPAM. IPv6 addresses you bring to Amazon Web
        Services, however, use IPAM pools only. To monitor the status of pool creation, use DescribePublicIpv4Pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_public_ipv4_pool(body, request_options=request_options))

    async def delete_public_ipv4_pool(
        self,
        body: ActionDeletePublicIpv4PoolRequest | ActionDeletePublicIpv4PoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a public IPv4 pool. A public IPv4 pool is an EC2 IP address pool required for the public IPv4 CIDRs
        that you own and bring to Amazon Web Services to manage with IPAM. IPv6 addresses you bring to Amazon Web
        Services, however, use IPAM pools only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_public_ipv4_pool(body, request_options=request_options))

    async def describe_public_ipv4_pools(
        self,
        body: ActionDescribePublicIpv4PoolsRequest | ActionDescribePublicIpv4PoolsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified IPv4 address pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_public_ipv4_pools(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPublicIpv4PoolApiWithRawResponse:
        return self._with_raw_response


class PublicIpv4PoolApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_public_ipv4_pool(
        self,
        body: ActionCreatePublicIpv4PoolRequest | ActionCreatePublicIpv4PoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a public IPv4 address pool. A public IPv4 pool is an EC2 IP address pool required for the public IPv4
        CIDRs that you own and bring to Amazon Web Services to manage with IPAM. IPv6 addresses you bring to Amazon Web
        Services, however, use IPAM pools only. To monitor the status of pool creation, use DescribePublicIpv4Pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreatePublicIpv4Pool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreatePublicIpv4PoolRequest | ActionCreatePublicIpv4PoolRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_public_ipv4_pool(
        self,
        body: ActionDeletePublicIpv4PoolRequest | ActionDeletePublicIpv4PoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete a public IPv4 pool. A public IPv4 pool is an EC2 IP address pool required for the public IPv4 CIDRs
        that you own and bring to Amazon Web Services to manage with IPAM. IPv6 addresses you bring to Amazon Web
        Services, however, use IPAM pools only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeletePublicIpv4Pool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeletePublicIpv4PoolRequest | ActionDeletePublicIpv4PoolRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_public_ipv4_pools(
        self,
        body: ActionDescribePublicIpv4PoolsRequest | ActionDescribePublicIpv4PoolsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified IPv4 address pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribePublicIpv4Pools"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribePublicIpv4PoolsRequest | ActionDescribePublicIpv4PoolsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncPublicIpv4PoolApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_public_ipv4_pool(
        self,
        body: ActionCreatePublicIpv4PoolRequest | ActionCreatePublicIpv4PoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a public IPv4 address pool. A public IPv4 pool is an EC2 IP address pool required for the public IPv4
        CIDRs that you own and bring to Amazon Web Services to manage with IPAM. IPv6 addresses you bring to Amazon Web
        Services, however, use IPAM pools only. To monitor the status of pool creation, use DescribePublicIpv4Pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreatePublicIpv4Pool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreatePublicIpv4PoolRequest | ActionCreatePublicIpv4PoolRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_public_ipv4_pool(
        self,
        body: ActionDeletePublicIpv4PoolRequest | ActionDeletePublicIpv4PoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete a public IPv4 pool. A public IPv4 pool is an EC2 IP address pool required for the public IPv4 CIDRs
        that you own and bring to Amazon Web Services to manage with IPAM. IPv6 addresses you bring to Amazon Web
        Services, however, use IPAM pools only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeletePublicIpv4Pool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeletePublicIpv4PoolRequest | ActionDeletePublicIpv4PoolRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_public_ipv4_pools(
        self,
        body: ActionDescribePublicIpv4PoolsRequest | ActionDescribePublicIpv4PoolsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified IPv4 address pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribePublicIpv4Pools"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribePublicIpv4PoolsRequest | ActionDescribePublicIpv4PoolsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
