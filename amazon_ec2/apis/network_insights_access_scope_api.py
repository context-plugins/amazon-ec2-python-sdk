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
from ..models.action_create_network_insights_access_scope_request import (
    ActionCreateNetworkInsightsAccessScopeRequest,
    ActionCreateNetworkInsightsAccessScopeRequestDict,
)
from ..models.action_delete_network_insights_access_scope_request import (
    ActionDeleteNetworkInsightsAccessScopeRequest,
    ActionDeleteNetworkInsightsAccessScopeRequestDict,
)
from ..models.action_describe_network_insights_access_scopes_request import (
    ActionDescribeNetworkInsightsAccessScopesRequest,
    ActionDescribeNetworkInsightsAccessScopesRequestDict,
)
from ..server.server import Server


class NetworkInsightsAccessScopeApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NetworkInsightsAccessScopeApiWithRawResponse(client, server, auth)

    def create_network_insights_access_scope(
        self,
        body: ActionCreateNetworkInsightsAccessScopeRequest | ActionCreateNetworkInsightsAccessScopeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Network Access Scope. Amazon Web Services Network Access Analyzer enables cloud networking and
        cloud operations teams to verify that their networks on Amazon Web Services conform to their network security
        and governance objectives. For more information, see the Amazon Web Services Network Access Analyzer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_network_insights_access_scope(body, request_options=request_options)
        )

    def delete_network_insights_access_scope(
        self,
        body: ActionDeleteNetworkInsightsAccessScopeRequest | ActionDeleteNetworkInsightsAccessScopeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Network Access Scope.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_network_insights_access_scope(body, request_options=request_options)
        )

    def describe_network_insights_access_scopes(
        self,
        body: ActionDescribeNetworkInsightsAccessScopesRequest | ActionDescribeNetworkInsightsAccessScopesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Network Access Scopes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_network_insights_access_scopes(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> NetworkInsightsAccessScopeApiWithRawResponse:
        return self._with_raw_response


class AsyncNetworkInsightsAccessScopeApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNetworkInsightsAccessScopeApiWithRawResponse(client, server, auth)

    async def create_network_insights_access_scope(
        self,
        body: ActionCreateNetworkInsightsAccessScopeRequest | ActionCreateNetworkInsightsAccessScopeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Network Access Scope. Amazon Web Services Network Access Analyzer enables cloud networking and
        cloud operations teams to verify that their networks on Amazon Web Services conform to their network security
        and governance objectives. For more information, see the Amazon Web Services Network Access Analyzer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_network_insights_access_scope(body, request_options=request_options)
        )

    async def delete_network_insights_access_scope(
        self,
        body: ActionDeleteNetworkInsightsAccessScopeRequest | ActionDeleteNetworkInsightsAccessScopeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Network Access Scope.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_network_insights_access_scope(body, request_options=request_options)
        )

    async def describe_network_insights_access_scopes(
        self,
        body: ActionDescribeNetworkInsightsAccessScopesRequest | ActionDescribeNetworkInsightsAccessScopesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Network Access Scopes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_network_insights_access_scopes(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncNetworkInsightsAccessScopeApiWithRawResponse:
        return self._with_raw_response


class NetworkInsightsAccessScopeApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_network_insights_access_scope(
        self,
        body: ActionCreateNetworkInsightsAccessScopeRequest | ActionCreateNetworkInsightsAccessScopeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Network Access Scope. Amazon Web Services Network Access Analyzer enables cloud networking and
        cloud operations teams to verify that their networks on Amazon Web Services conform to their network security
        and governance objectives. For more information, see the Amazon Web Services Network Access Analyzer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateNetworkInsightsAccessScope"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionCreateNetworkInsightsAccessScopeRequest | ActionCreateNetworkInsightsAccessScopeRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_network_insights_access_scope(
        self,
        body: ActionDeleteNetworkInsightsAccessScopeRequest | ActionDeleteNetworkInsightsAccessScopeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Network Access Scope.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNetworkInsightsAccessScope"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDeleteNetworkInsightsAccessScopeRequest | ActionDeleteNetworkInsightsAccessScopeRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_network_insights_access_scopes(
        self,
        body: ActionDescribeNetworkInsightsAccessScopesRequest | ActionDescribeNetworkInsightsAccessScopesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified Network Access Scopes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNetworkInsightsAccessScopes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeNetworkInsightsAccessScopesRequest
                        | ActionDescribeNetworkInsightsAccessScopesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncNetworkInsightsAccessScopeApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_network_insights_access_scope(
        self,
        body: ActionCreateNetworkInsightsAccessScopeRequest | ActionCreateNetworkInsightsAccessScopeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Network Access Scope. Amazon Web Services Network Access Analyzer enables cloud networking and
        cloud operations teams to verify that their networks on Amazon Web Services conform to their network security
        and governance objectives. For more information, see the Amazon Web Services Network Access Analyzer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateNetworkInsightsAccessScope"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionCreateNetworkInsightsAccessScopeRequest | ActionCreateNetworkInsightsAccessScopeRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_network_insights_access_scope(
        self,
        body: ActionDeleteNetworkInsightsAccessScopeRequest | ActionDeleteNetworkInsightsAccessScopeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Network Access Scope.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNetworkInsightsAccessScope"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDeleteNetworkInsightsAccessScopeRequest | ActionDeleteNetworkInsightsAccessScopeRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_network_insights_access_scopes(
        self,
        body: ActionDescribeNetworkInsightsAccessScopesRequest | ActionDescribeNetworkInsightsAccessScopesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified Network Access Scopes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNetworkInsightsAccessScopes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeNetworkInsightsAccessScopesRequest
                        | ActionDescribeNetworkInsightsAccessScopesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
