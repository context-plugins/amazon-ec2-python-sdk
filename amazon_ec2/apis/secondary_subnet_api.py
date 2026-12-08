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
from ..models.action_create_secondary_subnet_request import (
    ActionCreateSecondarySubnetRequest,
    ActionCreateSecondarySubnetRequestDict,
)
from ..models.action_delete_secondary_subnet_request import (
    ActionDeleteSecondarySubnetRequest,
    ActionDeleteSecondarySubnetRequestDict,
)
from ..models.action_describe_secondary_subnets_request import (
    ActionDescribeSecondarySubnetsRequest,
    ActionDescribeSecondarySubnetsRequestDict,
)
from ..server.server import Server


class SecondarySubnetApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SecondarySubnetApiWithRawResponse(client, server, auth)

    def create_secondary_subnet(
        self,
        body: ActionCreateSecondarySubnetRequest | ActionCreateSecondarySubnetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a secondary subnet in a secondary network. A secondary subnet CIDR block must not overlap with the
        CIDR block of an existing secondary subnet in the secondary network. After you create a secondary subnet, you
        can't change its CIDR block. The allowed size for a secondary subnet CIDR block is between /28 netmask (16 IP
        addresses) and /12 netmask (1,048,576 IP addresses). Amazon reserves the first four IP addresses and the last IP
        address in each secondary subnet for internal use.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_secondary_subnet(body, request_options=request_options))

    def delete_secondary_subnet(
        self,
        body: ActionDeleteSecondarySubnetRequest | ActionDeleteSecondarySubnetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a secondary subnet. A secondary subnet must not contain any secondary interfaces prior to deletion.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_secondary_subnet(body, request_options=request_options))

    def describe_secondary_subnets(
        self,
        body: ActionDescribeSecondarySubnetsRequest | ActionDescribeSecondarySubnetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your secondary subnets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_secondary_subnets(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SecondarySubnetApiWithRawResponse:
        return self._with_raw_response


class AsyncSecondarySubnetApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSecondarySubnetApiWithRawResponse(client, server, auth)

    async def create_secondary_subnet(
        self,
        body: ActionCreateSecondarySubnetRequest | ActionCreateSecondarySubnetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a secondary subnet in a secondary network. A secondary subnet CIDR block must not overlap with the
        CIDR block of an existing secondary subnet in the secondary network. After you create a secondary subnet, you
        can't change its CIDR block. The allowed size for a secondary subnet CIDR block is between /28 netmask (16 IP
        addresses) and /12 netmask (1,048,576 IP addresses). Amazon reserves the first four IP addresses and the last IP
        address in each secondary subnet for internal use.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_secondary_subnet(body, request_options=request_options))

    async def delete_secondary_subnet(
        self,
        body: ActionDeleteSecondarySubnetRequest | ActionDeleteSecondarySubnetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a secondary subnet. A secondary subnet must not contain any secondary interfaces prior to deletion.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_secondary_subnet(body, request_options=request_options))

    async def describe_secondary_subnets(
        self,
        body: ActionDescribeSecondarySubnetsRequest | ActionDescribeSecondarySubnetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your secondary subnets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_secondary_subnets(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSecondarySubnetApiWithRawResponse:
        return self._with_raw_response


class SecondarySubnetApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_secondary_subnet(
        self,
        body: ActionCreateSecondarySubnetRequest | ActionCreateSecondarySubnetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a secondary subnet in a secondary network. A secondary subnet CIDR block must not overlap with the
        CIDR block of an existing secondary subnet in the secondary network. After you create a secondary subnet, you
        can't change its CIDR block. The allowed size for a secondary subnet CIDR block is between /28 netmask (16 IP
        addresses) and /12 netmask (1,048,576 IP addresses). Amazon reserves the first four IP addresses and the last IP
        address in each secondary subnet for internal use.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSecondarySubnet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateSecondarySubnetRequest | ActionCreateSecondarySubnetRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_secondary_subnet(
        self,
        body: ActionDeleteSecondarySubnetRequest | ActionDeleteSecondarySubnetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a secondary subnet. A secondary subnet must not contain any secondary interfaces prior to deletion.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSecondarySubnet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteSecondarySubnetRequest | ActionDeleteSecondarySubnetRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_secondary_subnets(
        self,
        body: ActionDescribeSecondarySubnetsRequest | ActionDescribeSecondarySubnetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your secondary subnets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSecondarySubnets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSecondarySubnetsRequest | ActionDescribeSecondarySubnetsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncSecondarySubnetApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_secondary_subnet(
        self,
        body: ActionCreateSecondarySubnetRequest | ActionCreateSecondarySubnetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a secondary subnet in a secondary network. A secondary subnet CIDR block must not overlap with the
        CIDR block of an existing secondary subnet in the secondary network. After you create a secondary subnet, you
        can't change its CIDR block. The allowed size for a secondary subnet CIDR block is between /28 netmask (16 IP
        addresses) and /12 netmask (1,048,576 IP addresses). Amazon reserves the first four IP addresses and the last IP
        address in each secondary subnet for internal use.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSecondarySubnet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateSecondarySubnetRequest | ActionCreateSecondarySubnetRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_secondary_subnet(
        self,
        body: ActionDeleteSecondarySubnetRequest | ActionDeleteSecondarySubnetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a secondary subnet. A secondary subnet must not contain any secondary interfaces prior to deletion.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSecondarySubnet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteSecondarySubnetRequest | ActionDeleteSecondarySubnetRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_secondary_subnets(
        self,
        body: ActionDescribeSecondarySubnetsRequest | ActionDescribeSecondarySubnetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your secondary subnets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSecondarySubnets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSecondarySubnetsRequest | ActionDescribeSecondarySubnetsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
