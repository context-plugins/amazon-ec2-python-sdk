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
from ..models.action_create_ipam_pool_request import ActionCreateIpamPoolRequest, ActionCreateIpamPoolRequestDict
from ..models.action_delete_ipam_pool_request import ActionDeleteIpamPoolRequest, ActionDeleteIpamPoolRequestDict
from ..models.action_describe_ipam_pools_request import (
    ActionDescribeIpamPoolsRequest,
    ActionDescribeIpamPoolsRequestDict,
)
from ..models.action_modify_ipam_pool_request import ActionModifyIpamPoolRequest, ActionModifyIpamPoolRequestDict
from ..server.server import Server


class IpamPoolApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IpamPoolApiWithRawResponse(client, server, auth)

    def create_ipam_pool(
        self,
        body: ActionCreateIpamPoolRequest | ActionCreateIpamPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Create an IP address pool for Amazon VPC IP Address Manager (IPAM). In IPAM, a pool is a collection of
        contiguous IP addresses CIDRs. Pools enable you to organize your IP addresses according to your routing and
        security needs. For example, if you have separate routing and security needs for development and production
        applications, you can create a pool for each. For more information, see Create a top-level pool in the Amazon
        VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_ipam_pool(body, request_options=request_options))

    def delete_ipam_pool(
        self,
        body: ActionDeleteIpamPoolRequest | ActionDeleteIpamPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an IPAM pool. You cannot delete an IPAM pool if there are allocations in it or CIDRs provisioned to
        it. To release allocations, see ReleaseIpamPoolAllocation. To deprovision pool CIDRs, see
        DeprovisionIpamPoolCidr. For more information, see Delete a pool in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_ipam_pool(body, request_options=request_options))

    def describe_ipam_pools(
        self,
        body: ActionDescribeIpamPoolsRequest | ActionDescribeIpamPoolsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Get information about your IPAM pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_ipam_pools(body, request_options=request_options))

    def modify_ipam_pool(
        self,
        body: ActionModifyIpamPoolRequest | ActionModifyIpamPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modify the configurations of an IPAM pool. For more information, see Modify a pool in the Amazon VPC IPAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_ipam_pool(body, request_options=request_options))

    @property
    def with_raw_response(self) -> IpamPoolApiWithRawResponse:
        return self._with_raw_response


class AsyncIpamPoolApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIpamPoolApiWithRawResponse(client, server, auth)

    async def create_ipam_pool(
        self,
        body: ActionCreateIpamPoolRequest | ActionCreateIpamPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Create an IP address pool for Amazon VPC IP Address Manager (IPAM). In IPAM, a pool is a collection of
        contiguous IP addresses CIDRs. Pools enable you to organize your IP addresses according to your routing and
        security needs. For example, if you have separate routing and security needs for development and production
        applications, you can create a pool for each. For more information, see Create a top-level pool in the Amazon
        VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_ipam_pool(body, request_options=request_options))

    async def delete_ipam_pool(
        self,
        body: ActionDeleteIpamPoolRequest | ActionDeleteIpamPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an IPAM pool. You cannot delete an IPAM pool if there are allocations in it or CIDRs provisioned to
        it. To release allocations, see ReleaseIpamPoolAllocation. To deprovision pool CIDRs, see
        DeprovisionIpamPoolCidr. For more information, see Delete a pool in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_ipam_pool(body, request_options=request_options))

    async def describe_ipam_pools(
        self,
        body: ActionDescribeIpamPoolsRequest | ActionDescribeIpamPoolsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Get information about your IPAM pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_ipam_pools(body, request_options=request_options))

    async def modify_ipam_pool(
        self,
        body: ActionModifyIpamPoolRequest | ActionModifyIpamPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modify the configurations of an IPAM pool. For more information, see Modify a pool in the Amazon VPC IPAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_ipam_pool(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncIpamPoolApiWithRawResponse:
        return self._with_raw_response


class IpamPoolApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ipam_pool(
        self,
        body: ActionCreateIpamPoolRequest | ActionCreateIpamPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create an IP address pool for Amazon VPC IP Address Manager (IPAM). In IPAM, a pool is a collection of
        contiguous IP addresses CIDRs. Pools enable you to organize your IP addresses according to your routing and
        security needs. For example, if you have separate routing and security needs for development and production
        applications, you can create a pool for each. For more information, see Create a top-level pool in the Amazon
        VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateIpamPoolRequest | ActionCreateIpamPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_ipam_pool(
        self,
        body: ActionDeleteIpamPoolRequest | ActionDeleteIpamPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete an IPAM pool. You cannot delete an IPAM pool if there are allocations in it or CIDRs provisioned to
        it. To release allocations, see ReleaseIpamPoolAllocation. To deprovision pool CIDRs, see
        DeprovisionIpamPoolCidr. For more information, see Delete a pool in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteIpamPoolRequest | ActionDeleteIpamPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_ipam_pools(
        self,
        body: ActionDescribeIpamPoolsRequest | ActionDescribeIpamPoolsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Get information about your IPAM pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamPools"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeIpamPoolsRequest | ActionDescribeIpamPoolsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_ipam_pool(
        self,
        body: ActionModifyIpamPoolRequest | ActionModifyIpamPoolRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modify the configurations of an IPAM pool. For more information, see Modify a pool in the Amazon VPC IPAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyIpamPoolRequest | ActionModifyIpamPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncIpamPoolApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_ipam_pool(
        self,
        body: ActionCreateIpamPoolRequest | ActionCreateIpamPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create an IP address pool for Amazon VPC IP Address Manager (IPAM). In IPAM, a pool is a collection of
        contiguous IP addresses CIDRs. Pools enable you to organize your IP addresses according to your routing and
        security needs. For example, if you have separate routing and security needs for development and production
        applications, you can create a pool for each. For more information, see Create a top-level pool in the Amazon
        VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateIpamPoolRequest | ActionCreateIpamPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_ipam_pool(
        self,
        body: ActionDeleteIpamPoolRequest | ActionDeleteIpamPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete an IPAM pool. You cannot delete an IPAM pool if there are allocations in it or CIDRs provisioned to
        it. To release allocations, see ReleaseIpamPoolAllocation. To deprovision pool CIDRs, see
        DeprovisionIpamPoolCidr. For more information, see Delete a pool in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteIpamPoolRequest | ActionDeleteIpamPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_ipam_pools(
        self,
        body: ActionDescribeIpamPoolsRequest | ActionDescribeIpamPoolsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Get information about your IPAM pools.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamPools"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeIpamPoolsRequest | ActionDescribeIpamPoolsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_ipam_pool(
        self,
        body: ActionModifyIpamPoolRequest | ActionModifyIpamPoolRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modify the configurations of an IPAM pool. For more information, see Modify a pool in the Amazon VPC IPAM
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamPool"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyIpamPoolRequest | ActionModifyIpamPoolRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
