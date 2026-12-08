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
from ..models.action_create_ipam_prefix_list_resolver_target_request import (
    ActionCreateIpamPrefixListResolverTargetRequest,
    ActionCreateIpamPrefixListResolverTargetRequestDict,
)
from ..models.action_delete_ipam_prefix_list_resolver_target_request import (
    ActionDeleteIpamPrefixListResolverTargetRequest,
    ActionDeleteIpamPrefixListResolverTargetRequestDict,
)
from ..models.action_describe_ipam_prefix_list_resolver_targets_request import (
    ActionDescribeIpamPrefixListResolverTargetsRequest,
    ActionDescribeIpamPrefixListResolverTargetsRequestDict,
)
from ..models.action_modify_ipam_prefix_list_resolver_target_request import (
    ActionModifyIpamPrefixListResolverTargetRequest,
    ActionModifyIpamPrefixListResolverTargetRequestDict,
)
from ..server.server import Server


class IpamPrefixListResolverTargetApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IpamPrefixListResolverTargetApiWithRawResponse(client, server, auth)

    def create_ipam_prefix_list_resolver_target(
        self,
        body: ActionCreateIpamPrefixListResolverTargetRequest | ActionCreateIpamPrefixListResolverTargetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IPAM prefix list resolver target. An IPAM prefix list resolver target is an association between a
        specific customer-managed prefix list and an IPAM prefix list resolver. The target enables the resolver to
        synchronize CIDRs selected by its rules into the specified prefix list, which can then be referenced in Amazon
        Web Services resources. For more information about IPAM prefix list resolver, see Automate prefix list updates
        with IPAM in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_ipam_prefix_list_resolver_target(body, request_options=request_options)
        )

    def delete_ipam_prefix_list_resolver_target(
        self,
        body: ActionDeleteIpamPrefixListResolverTargetRequest | ActionDeleteIpamPrefixListResolverTargetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an IPAM prefix list resolver target. This removes the association between the resolver and the
        managed prefix list, stopping automatic CIDR synchronization. For more information about IPAM prefix list
        resolver, see Automate prefix list updates with IPAM in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_ipam_prefix_list_resolver_target(body, request_options=request_options)
        )

    def describe_ipam_prefix_list_resolver_targets(
        self,
        body: (
            ActionDescribeIpamPrefixListResolverTargetsRequest | ActionDescribeIpamPrefixListResolverTargetsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more IPAM prefix list resolver Targets. Use this operation to view the configuration and
        status of resolver targets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_ipam_prefix_list_resolver_targets(body, request_options=request_options)
        )

    def modify_ipam_prefix_list_resolver_target(
        self,
        body: ActionModifyIpamPrefixListResolverTargetRequest | ActionModifyIpamPrefixListResolverTargetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an IPAM prefix list resolver target. You can update version tracking settings and the desired
        version of the target prefix list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_ipam_prefix_list_resolver_target(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> IpamPrefixListResolverTargetApiWithRawResponse:
        return self._with_raw_response


class AsyncIpamPrefixListResolverTargetApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIpamPrefixListResolverTargetApiWithRawResponse(client, server, auth)

    async def create_ipam_prefix_list_resolver_target(
        self,
        body: ActionCreateIpamPrefixListResolverTargetRequest | ActionCreateIpamPrefixListResolverTargetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IPAM prefix list resolver target. An IPAM prefix list resolver target is an association between a
        specific customer-managed prefix list and an IPAM prefix list resolver. The target enables the resolver to
        synchronize CIDRs selected by its rules into the specified prefix list, which can then be referenced in Amazon
        Web Services resources. For more information about IPAM prefix list resolver, see Automate prefix list updates
        with IPAM in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_ipam_prefix_list_resolver_target(body, request_options=request_options)
        )

    async def delete_ipam_prefix_list_resolver_target(
        self,
        body: ActionDeleteIpamPrefixListResolverTargetRequest | ActionDeleteIpamPrefixListResolverTargetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an IPAM prefix list resolver target. This removes the association between the resolver and the
        managed prefix list, stopping automatic CIDR synchronization. For more information about IPAM prefix list
        resolver, see Automate prefix list updates with IPAM in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ipam_prefix_list_resolver_target(body, request_options=request_options)
        )

    async def describe_ipam_prefix_list_resolver_targets(
        self,
        body: (
            ActionDescribeIpamPrefixListResolverTargetsRequest | ActionDescribeIpamPrefixListResolverTargetsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more IPAM prefix list resolver Targets. Use this operation to view the configuration and
        status of resolver targets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_ipam_prefix_list_resolver_targets(
                body, request_options=request_options
            ),
        )

    async def modify_ipam_prefix_list_resolver_target(
        self,
        body: ActionModifyIpamPrefixListResolverTargetRequest | ActionModifyIpamPrefixListResolverTargetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an IPAM prefix list resolver target. You can update version tracking settings and the desired
        version of the target prefix list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_ipam_prefix_list_resolver_target(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncIpamPrefixListResolverTargetApiWithRawResponse:
        return self._with_raw_response


class IpamPrefixListResolverTargetApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ipam_prefix_list_resolver_target(
        self,
        body: ActionCreateIpamPrefixListResolverTargetRequest | ActionCreateIpamPrefixListResolverTargetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an IPAM prefix list resolver target. An IPAM prefix list resolver target is an association between a
        specific customer-managed prefix list and an IPAM prefix list resolver. The target enables the resolver to
        synchronize CIDRs selected by its rules into the specified prefix list, which can then be referenced in Amazon
        Web Services resources. For more information about IPAM prefix list resolver, see Automate prefix list updates
        with IPAM in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamPrefixListResolverTarget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateIpamPrefixListResolverTargetRequest
                        | ActionCreateIpamPrefixListResolverTargetRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_ipam_prefix_list_resolver_target(
        self,
        body: ActionDeleteIpamPrefixListResolverTargetRequest | ActionDeleteIpamPrefixListResolverTargetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an IPAM prefix list resolver target. This removes the association between the resolver and the
        managed prefix list, stopping automatic CIDR synchronization. For more information about IPAM prefix list
        resolver, see Automate prefix list updates with IPAM in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamPrefixListResolverTarget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteIpamPrefixListResolverTargetRequest
                        | ActionDeleteIpamPrefixListResolverTargetRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_ipam_prefix_list_resolver_targets(
        self,
        body: (
            ActionDescribeIpamPrefixListResolverTargetsRequest | ActionDescribeIpamPrefixListResolverTargetsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more IPAM prefix list resolver Targets. Use this operation to view the configuration and
        status of resolver targets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamPrefixListResolverTargets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeIpamPrefixListResolverTargetsRequest
                        | ActionDescribeIpamPrefixListResolverTargetsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_ipam_prefix_list_resolver_target(
        self,
        body: ActionModifyIpamPrefixListResolverTargetRequest | ActionModifyIpamPrefixListResolverTargetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies an IPAM prefix list resolver target. You can update version tracking settings and the desired
        version of the target prefix list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamPrefixListResolverTarget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyIpamPrefixListResolverTargetRequest
                        | ActionModifyIpamPrefixListResolverTargetRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncIpamPrefixListResolverTargetApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_ipam_prefix_list_resolver_target(
        self,
        body: ActionCreateIpamPrefixListResolverTargetRequest | ActionCreateIpamPrefixListResolverTargetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an IPAM prefix list resolver target. An IPAM prefix list resolver target is an association between a
        specific customer-managed prefix list and an IPAM prefix list resolver. The target enables the resolver to
        synchronize CIDRs selected by its rules into the specified prefix list, which can then be referenced in Amazon
        Web Services resources. For more information about IPAM prefix list resolver, see Automate prefix list updates
        with IPAM in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamPrefixListResolverTarget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateIpamPrefixListResolverTargetRequest
                        | ActionCreateIpamPrefixListResolverTargetRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_ipam_prefix_list_resolver_target(
        self,
        body: ActionDeleteIpamPrefixListResolverTargetRequest | ActionDeleteIpamPrefixListResolverTargetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an IPAM prefix list resolver target. This removes the association between the resolver and the
        managed prefix list, stopping automatic CIDR synchronization. For more information about IPAM prefix list
        resolver, see Automate prefix list updates with IPAM in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamPrefixListResolverTarget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteIpamPrefixListResolverTargetRequest
                        | ActionDeleteIpamPrefixListResolverTargetRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_ipam_prefix_list_resolver_targets(
        self,
        body: (
            ActionDescribeIpamPrefixListResolverTargetsRequest | ActionDescribeIpamPrefixListResolverTargetsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more IPAM prefix list resolver Targets. Use this operation to view the configuration and
        status of resolver targets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamPrefixListResolverTargets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeIpamPrefixListResolverTargetsRequest
                        | ActionDescribeIpamPrefixListResolverTargetsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_ipam_prefix_list_resolver_target(
        self,
        body: ActionModifyIpamPrefixListResolverTargetRequest | ActionModifyIpamPrefixListResolverTargetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies an IPAM prefix list resolver target. You can update version tracking settings and the desired
        version of the target prefix list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamPrefixListResolverTarget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyIpamPrefixListResolverTargetRequest
                        | ActionModifyIpamPrefixListResolverTargetRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
