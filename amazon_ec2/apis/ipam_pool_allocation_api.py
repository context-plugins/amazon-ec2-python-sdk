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
from ..models.action_describe_ipam_pool_allocations_request import (
    ActionDescribeIpamPoolAllocationsRequest,
    ActionDescribeIpamPoolAllocationsRequestDict,
)
from ..models.action_get_ipam_pool_allocations_request import (
    ActionGetIpamPoolAllocationsRequest,
    ActionGetIpamPoolAllocationsRequestDict,
)
from ..models.action_modify_ipam_pool_allocation_request import (
    ActionModifyIpamPoolAllocationRequest,
    ActionModifyIpamPoolAllocationRequestDict,
)
from ..server.server import Server


class IpamPoolAllocationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IpamPoolAllocationApiWithRawResponse(client, server, auth)

    def describe_ipam_pool_allocations(
        self,
        body: ActionDescribeIpamPoolAllocationsRequest | ActionDescribeIpamPoolAllocationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes IPAM pool allocations. You can describe all allocations owned by you across all pools, or you can
        describe specific allocations by ID. If you specify IpamPoolAllocationIds, the results include only the
        specified allocations. If you do not specify IpamPoolAllocationIds, the results include all allocations owned by
        you. You can use Filters to narrow the results. This action returns only allocations directly owned by you. To
        view all allocations in a pool you own or that has been shared with you, including allocations owned by other
        accounts, use GetIpamPoolAllocations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_ipam_pool_allocations(body, request_options=request_options))

    def get_ipam_pool_allocations(
        self,
        body: ActionGetIpamPoolAllocationsRequest | ActionGetIpamPoolAllocationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Get a list of all the CIDR allocations in an IPAM pool. The Region you use should be the IPAM pool locale.
        The locale is the Amazon Web Services Region where this IPAM pool is available for allocations. If you use this
        action after AllocateIpamPoolCidr or ReleaseIpamPoolAllocation, note that all EC2 API actions follow an eventual
        consistency model.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_ipam_pool_allocations(body, request_options=request_options))

    def modify_ipam_pool_allocation(
        self,
        body: ActionModifyIpamPoolAllocationRequest | ActionModifyIpamPoolAllocationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the description of an IPAM pool allocation. For more information, see Modify an IPAM pool allocation
        in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_ipam_pool_allocation(body, request_options=request_options))

    @property
    def with_raw_response(self) -> IpamPoolAllocationApiWithRawResponse:
        return self._with_raw_response


class AsyncIpamPoolAllocationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIpamPoolAllocationApiWithRawResponse(client, server, auth)

    async def describe_ipam_pool_allocations(
        self,
        body: ActionDescribeIpamPoolAllocationsRequest | ActionDescribeIpamPoolAllocationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes IPAM pool allocations. You can describe all allocations owned by you across all pools, or you can
        describe specific allocations by ID. If you specify IpamPoolAllocationIds, the results include only the
        specified allocations. If you do not specify IpamPoolAllocationIds, the results include all allocations owned by
        you. You can use Filters to narrow the results. This action returns only allocations directly owned by you. To
        view all allocations in a pool you own or that has been shared with you, including allocations owned by other
        accounts, use GetIpamPoolAllocations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_ipam_pool_allocations(body, request_options=request_options)
        )

    async def get_ipam_pool_allocations(
        self,
        body: ActionGetIpamPoolAllocationsRequest | ActionGetIpamPoolAllocationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Get a list of all the CIDR allocations in an IPAM pool. The Region you use should be the IPAM pool locale.
        The locale is the Amazon Web Services Region where this IPAM pool is available for allocations. If you use this
        action after AllocateIpamPoolCidr or ReleaseIpamPoolAllocation, note that all EC2 API actions follow an eventual
        consistency model.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_ipam_pool_allocations(body, request_options=request_options))

    async def modify_ipam_pool_allocation(
        self,
        body: ActionModifyIpamPoolAllocationRequest | ActionModifyIpamPoolAllocationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the description of an IPAM pool allocation. For more information, see Modify an IPAM pool allocation
        in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_ipam_pool_allocation(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncIpamPoolAllocationApiWithRawResponse:
        return self._with_raw_response


class IpamPoolAllocationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_ipam_pool_allocations(
        self,
        body: ActionDescribeIpamPoolAllocationsRequest | ActionDescribeIpamPoolAllocationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes IPAM pool allocations. You can describe all allocations owned by you across all pools, or you can
        describe specific allocations by ID. If you specify IpamPoolAllocationIds, the results include only the
        specified allocations. If you do not specify IpamPoolAllocationIds, the results include all allocations owned by
        you. You can use Filters to narrow the results. This action returns only allocations directly owned by you. To
        view all allocations in a pool you own or that has been shared with you, including allocations owned by other
        accounts, use GetIpamPoolAllocations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamPoolAllocations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeIpamPoolAllocationsRequest | ActionDescribeIpamPoolAllocationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_ipam_pool_allocations(
        self,
        body: ActionGetIpamPoolAllocationsRequest | ActionGetIpamPoolAllocationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Get a list of all the CIDR allocations in an IPAM pool. The Region you use should be the IPAM pool locale.
        The locale is the Amazon Web Services Region where this IPAM pool is available for allocations. If you use this
        action after AllocateIpamPoolCidr or ReleaseIpamPoolAllocation, note that all EC2 API actions follow an eventual
        consistency model.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetIpamPoolAllocations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetIpamPoolAllocationsRequest | ActionGetIpamPoolAllocationsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_ipam_pool_allocation(
        self,
        body: ActionModifyIpamPoolAllocationRequest | ActionModifyIpamPoolAllocationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the description of an IPAM pool allocation. For more information, see Modify an IPAM pool allocation
        in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamPoolAllocation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyIpamPoolAllocationRequest | ActionModifyIpamPoolAllocationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncIpamPoolAllocationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_ipam_pool_allocations(
        self,
        body: ActionDescribeIpamPoolAllocationsRequest | ActionDescribeIpamPoolAllocationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes IPAM pool allocations. You can describe all allocations owned by you across all pools, or you can
        describe specific allocations by ID. If you specify IpamPoolAllocationIds, the results include only the
        specified allocations. If you do not specify IpamPoolAllocationIds, the results include all allocations owned by
        you. You can use Filters to narrow the results. This action returns only allocations directly owned by you. To
        view all allocations in a pool you own or that has been shared with you, including allocations owned by other
        accounts, use GetIpamPoolAllocations.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamPoolAllocations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeIpamPoolAllocationsRequest | ActionDescribeIpamPoolAllocationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_ipam_pool_allocations(
        self,
        body: ActionGetIpamPoolAllocationsRequest | ActionGetIpamPoolAllocationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Get a list of all the CIDR allocations in an IPAM pool. The Region you use should be the IPAM pool locale.
        The locale is the Amazon Web Services Region where this IPAM pool is available for allocations. If you use this
        action after AllocateIpamPoolCidr or ReleaseIpamPoolAllocation, note that all EC2 API actions follow an eventual
        consistency model.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetIpamPoolAllocations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetIpamPoolAllocationsRequest | ActionGetIpamPoolAllocationsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_ipam_pool_allocation(
        self,
        body: ActionModifyIpamPoolAllocationRequest | ActionModifyIpamPoolAllocationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the description of an IPAM pool allocation. For more information, see Modify an IPAM pool allocation
        in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamPoolAllocation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyIpamPoolAllocationRequest | ActionModifyIpamPoolAllocationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
