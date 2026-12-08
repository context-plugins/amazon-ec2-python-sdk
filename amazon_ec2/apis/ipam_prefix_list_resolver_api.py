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
from ..models.action_create_ipam_prefix_list_resolver_request import (
    ActionCreateIpamPrefixListResolverRequest,
    ActionCreateIpamPrefixListResolverRequestDict,
)
from ..models.action_delete_ipam_prefix_list_resolver_request import (
    ActionDeleteIpamPrefixListResolverRequest,
    ActionDeleteIpamPrefixListResolverRequestDict,
)
from ..models.action_describe_ipam_prefix_list_resolvers_request import (
    ActionDescribeIpamPrefixListResolversRequest,
    ActionDescribeIpamPrefixListResolversRequestDict,
)
from ..models.action_modify_ipam_prefix_list_resolver_request import (
    ActionModifyIpamPrefixListResolverRequest,
    ActionModifyIpamPrefixListResolverRequestDict,
)
from ..server.server import Server


class IpamPrefixListResolverApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IpamPrefixListResolverApiWithRawResponse(client, server, auth)

    def create_ipam_prefix_list_resolver(
        self,
        body: ActionCreateIpamPrefixListResolverRequest | ActionCreateIpamPrefixListResolverRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IPAM prefix list resolver. An IPAM prefix list resolver is a component that manages the
        synchronization between IPAM's CIDR selection rules and customer-managed prefix lists. It automates connectivity
        configurations by selecting CIDRs from IPAM's database based on your business logic and synchronizing them with
        prefix lists used in resources such as VPC route tables and security groups. For more information about IPAM
        prefix list resolver, see Automate prefix list updates with IPAM in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_ipam_prefix_list_resolver(body, request_options=request_options))

    def delete_ipam_prefix_list_resolver(
        self,
        body: ActionDeleteIpamPrefixListResolverRequest | ActionDeleteIpamPrefixListResolverRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an IPAM prefix list resolver. Before deleting a resolver, you must first delete all resolver targets
        associated with it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_ipam_prefix_list_resolver(body, request_options=request_options))

    def describe_ipam_prefix_list_resolvers(
        self,
        body: ActionDescribeIpamPrefixListResolversRequest | ActionDescribeIpamPrefixListResolversRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more IPAM prefix list resolvers. Use this operation to view the configuration, status, and
        properties of your resolvers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_ipam_prefix_list_resolvers(body, request_options=request_options)
        )

    def modify_ipam_prefix_list_resolver(
        self,
        body: ActionModifyIpamPrefixListResolverRequest | ActionModifyIpamPrefixListResolverRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an IPAM prefix list resolver. You can update the description and CIDR selection rules. Changes to
        rules will trigger re-evaluation and potential updates to associated prefix lists.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_ipam_prefix_list_resolver(body, request_options=request_options))

    @property
    def with_raw_response(self) -> IpamPrefixListResolverApiWithRawResponse:
        return self._with_raw_response


class AsyncIpamPrefixListResolverApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIpamPrefixListResolverApiWithRawResponse(client, server, auth)

    async def create_ipam_prefix_list_resolver(
        self,
        body: ActionCreateIpamPrefixListResolverRequest | ActionCreateIpamPrefixListResolverRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IPAM prefix list resolver. An IPAM prefix list resolver is a component that manages the
        synchronization between IPAM's CIDR selection rules and customer-managed prefix lists. It automates connectivity
        configurations by selecting CIDRs from IPAM's database based on your business logic and synchronizing them with
        prefix lists used in resources such as VPC route tables and security groups. For more information about IPAM
        prefix list resolver, see Automate prefix list updates with IPAM in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_ipam_prefix_list_resolver(body, request_options=request_options)
        )

    async def delete_ipam_prefix_list_resolver(
        self,
        body: ActionDeleteIpamPrefixListResolverRequest | ActionDeleteIpamPrefixListResolverRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an IPAM prefix list resolver. Before deleting a resolver, you must first delete all resolver targets
        associated with it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ipam_prefix_list_resolver(body, request_options=request_options)
        )

    async def describe_ipam_prefix_list_resolvers(
        self,
        body: ActionDescribeIpamPrefixListResolversRequest | ActionDescribeIpamPrefixListResolversRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more IPAM prefix list resolvers. Use this operation to view the configuration, status, and
        properties of your resolvers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_ipam_prefix_list_resolvers(body, request_options=request_options)
        )

    async def modify_ipam_prefix_list_resolver(
        self,
        body: ActionModifyIpamPrefixListResolverRequest | ActionModifyIpamPrefixListResolverRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an IPAM prefix list resolver. You can update the description and CIDR selection rules. Changes to
        rules will trigger re-evaluation and potential updates to associated prefix lists.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_ipam_prefix_list_resolver(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncIpamPrefixListResolverApiWithRawResponse:
        return self._with_raw_response


class IpamPrefixListResolverApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ipam_prefix_list_resolver(
        self,
        body: ActionCreateIpamPrefixListResolverRequest | ActionCreateIpamPrefixListResolverRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an IPAM prefix list resolver. An IPAM prefix list resolver is a component that manages the
        synchronization between IPAM's CIDR selection rules and customer-managed prefix lists. It automates connectivity
        configurations by selecting CIDRs from IPAM's database based on your business logic and synchronizing them with
        prefix lists used in resources such as VPC route tables and security groups. For more information about IPAM
        prefix list resolver, see Automate prefix list updates with IPAM in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamPrefixListResolver"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateIpamPrefixListResolverRequest | ActionCreateIpamPrefixListResolverRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_ipam_prefix_list_resolver(
        self,
        body: ActionDeleteIpamPrefixListResolverRequest | ActionDeleteIpamPrefixListResolverRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an IPAM prefix list resolver. Before deleting a resolver, you must first delete all resolver targets
        associated with it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamPrefixListResolver"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteIpamPrefixListResolverRequest | ActionDeleteIpamPrefixListResolverRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_ipam_prefix_list_resolvers(
        self,
        body: ActionDescribeIpamPrefixListResolversRequest | ActionDescribeIpamPrefixListResolversRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more IPAM prefix list resolvers. Use this operation to view the configuration, status, and
        properties of your resolvers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamPrefixListResolvers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeIpamPrefixListResolversRequest | ActionDescribeIpamPrefixListResolversRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_ipam_prefix_list_resolver(
        self,
        body: ActionModifyIpamPrefixListResolverRequest | ActionModifyIpamPrefixListResolverRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies an IPAM prefix list resolver. You can update the description and CIDR selection rules. Changes to
        rules will trigger re-evaluation and potential updates to associated prefix lists.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamPrefixListResolver"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyIpamPrefixListResolverRequest | ActionModifyIpamPrefixListResolverRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncIpamPrefixListResolverApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_ipam_prefix_list_resolver(
        self,
        body: ActionCreateIpamPrefixListResolverRequest | ActionCreateIpamPrefixListResolverRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an IPAM prefix list resolver. An IPAM prefix list resolver is a component that manages the
        synchronization between IPAM's CIDR selection rules and customer-managed prefix lists. It automates connectivity
        configurations by selecting CIDRs from IPAM's database based on your business logic and synchronizing them with
        prefix lists used in resources such as VPC route tables and security groups. For more information about IPAM
        prefix list resolver, see Automate prefix list updates with IPAM in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamPrefixListResolver"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateIpamPrefixListResolverRequest | ActionCreateIpamPrefixListResolverRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_ipam_prefix_list_resolver(
        self,
        body: ActionDeleteIpamPrefixListResolverRequest | ActionDeleteIpamPrefixListResolverRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an IPAM prefix list resolver. Before deleting a resolver, you must first delete all resolver targets
        associated with it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamPrefixListResolver"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteIpamPrefixListResolverRequest | ActionDeleteIpamPrefixListResolverRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_ipam_prefix_list_resolvers(
        self,
        body: ActionDescribeIpamPrefixListResolversRequest | ActionDescribeIpamPrefixListResolversRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more IPAM prefix list resolvers. Use this operation to view the configuration, status, and
        properties of your resolvers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamPrefixListResolvers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeIpamPrefixListResolversRequest | ActionDescribeIpamPrefixListResolversRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_ipam_prefix_list_resolver(
        self,
        body: ActionModifyIpamPrefixListResolverRequest | ActionModifyIpamPrefixListResolverRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies an IPAM prefix list resolver. You can update the description and CIDR selection rules. Changes to
        rules will trigger re-evaluation and potential updates to associated prefix lists.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamPrefixListResolver"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyIpamPrefixListResolverRequest | ActionModifyIpamPrefixListResolverRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
