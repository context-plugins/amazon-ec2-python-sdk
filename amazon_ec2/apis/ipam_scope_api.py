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
from ..models.action_create_ipam_scope_request import ActionCreateIpamScopeRequest, ActionCreateIpamScopeRequestDict
from ..models.action_delete_ipam_scope_request import ActionDeleteIpamScopeRequest, ActionDeleteIpamScopeRequestDict
from ..models.action_describe_ipam_scopes_request import (
    ActionDescribeIpamScopesRequest,
    ActionDescribeIpamScopesRequestDict,
)
from ..models.action_modify_ipam_scope_request import ActionModifyIpamScopeRequest, ActionModifyIpamScopeRequestDict
from ..server.server import Server


class IpamScopeApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IpamScopeApiWithRawResponse(client, server, auth)

    def create_ipam_scope(
        self,
        body: ActionCreateIpamScopeRequest | ActionCreateIpamScopeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Create an IPAM scope. In IPAM, a scope is the highest-level container within IPAM. An IPAM contains two
        default scopes. Each scope represents the IP space for a single network. The private scope is intended for all
        private IP address space. The public scope is intended for all public IP address space. Scopes enable you to
        reuse IP addresses across multiple unconnected networks without causing IP address overlap or conflict. For more
        information, see Add a scope in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_ipam_scope(body, request_options=request_options))

    def delete_ipam_scope(
        self,
        body: ActionDeleteIpamScopeRequest | ActionDeleteIpamScopeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete the scope for an IPAM. You cannot delete the default scopes. For more information, see Delete a scope
        in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_ipam_scope(body, request_options=request_options))

    def describe_ipam_scopes(
        self,
        body: ActionDescribeIpamScopesRequest | ActionDescribeIpamScopesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Get information about your IPAM scopes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_ipam_scopes(body, request_options=request_options))

    def modify_ipam_scope(
        self,
        body: ActionModifyIpamScopeRequest | ActionModifyIpamScopeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modify an IPAM scope.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_ipam_scope(body, request_options=request_options))

    @property
    def with_raw_response(self) -> IpamScopeApiWithRawResponse:
        return self._with_raw_response


class AsyncIpamScopeApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIpamScopeApiWithRawResponse(client, server, auth)

    async def create_ipam_scope(
        self,
        body: ActionCreateIpamScopeRequest | ActionCreateIpamScopeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Create an IPAM scope. In IPAM, a scope is the highest-level container within IPAM. An IPAM contains two
        default scopes. Each scope represents the IP space for a single network. The private scope is intended for all
        private IP address space. The public scope is intended for all public IP address space. Scopes enable you to
        reuse IP addresses across multiple unconnected networks without causing IP address overlap or conflict. For more
        information, see Add a scope in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_ipam_scope(body, request_options=request_options))

    async def delete_ipam_scope(
        self,
        body: ActionDeleteIpamScopeRequest | ActionDeleteIpamScopeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete the scope for an IPAM. You cannot delete the default scopes. For more information, see Delete a scope
        in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_ipam_scope(body, request_options=request_options))

    async def describe_ipam_scopes(
        self,
        body: ActionDescribeIpamScopesRequest | ActionDescribeIpamScopesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Get information about your IPAM scopes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_ipam_scopes(body, request_options=request_options))

    async def modify_ipam_scope(
        self,
        body: ActionModifyIpamScopeRequest | ActionModifyIpamScopeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modify an IPAM scope.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_ipam_scope(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncIpamScopeApiWithRawResponse:
        return self._with_raw_response


class IpamScopeApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ipam_scope(
        self,
        body: ActionCreateIpamScopeRequest | ActionCreateIpamScopeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create an IPAM scope. In IPAM, a scope is the highest-level container within IPAM. An IPAM contains two
        default scopes. Each scope represents the IP space for a single network. The private scope is intended for all
        private IP address space. The public scope is intended for all public IP address space. Scopes enable you to
        reuse IP addresses across multiple unconnected networks without causing IP address overlap or conflict. For more
        information, see Add a scope in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamScope"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateIpamScopeRequest | ActionCreateIpamScopeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_ipam_scope(
        self,
        body: ActionDeleteIpamScopeRequest | ActionDeleteIpamScopeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete the scope for an IPAM. You cannot delete the default scopes. For more information, see Delete a scope
        in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamScope"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteIpamScopeRequest | ActionDeleteIpamScopeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_ipam_scopes(
        self,
        body: ActionDescribeIpamScopesRequest | ActionDescribeIpamScopesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Get information about your IPAM scopes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamScopes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeIpamScopesRequest | ActionDescribeIpamScopesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_ipam_scope(
        self,
        body: ActionModifyIpamScopeRequest | ActionModifyIpamScopeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modify an IPAM scope.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamScope"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyIpamScopeRequest | ActionModifyIpamScopeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncIpamScopeApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_ipam_scope(
        self,
        body: ActionCreateIpamScopeRequest | ActionCreateIpamScopeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create an IPAM scope. In IPAM, a scope is the highest-level container within IPAM. An IPAM contains two
        default scopes. Each scope represents the IP space for a single network. The private scope is intended for all
        private IP address space. The public scope is intended for all public IP address space. Scopes enable you to
        reuse IP addresses across multiple unconnected networks without causing IP address overlap or conflict. For more
        information, see Add a scope in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamScope"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateIpamScopeRequest | ActionCreateIpamScopeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_ipam_scope(
        self,
        body: ActionDeleteIpamScopeRequest | ActionDeleteIpamScopeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete the scope for an IPAM. You cannot delete the default scopes. For more information, see Delete a scope
        in the Amazon VPC IPAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamScope"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteIpamScopeRequest | ActionDeleteIpamScopeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_ipam_scopes(
        self,
        body: ActionDescribeIpamScopesRequest | ActionDescribeIpamScopesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Get information about your IPAM scopes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamScopes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeIpamScopesRequest | ActionDescribeIpamScopesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_ipam_scope(
        self,
        body: ActionModifyIpamScopeRequest | ActionModifyIpamScopeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modify an IPAM scope.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamScope"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyIpamScopeRequest | ActionModifyIpamScopeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
