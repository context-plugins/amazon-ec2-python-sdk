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
from ..models.action_create_network_insights_path_request import (
    ActionCreateNetworkInsightsPathRequest,
    ActionCreateNetworkInsightsPathRequestDict,
)
from ..models.action_delete_network_insights_path_request import (
    ActionDeleteNetworkInsightsPathRequest,
    ActionDeleteNetworkInsightsPathRequestDict,
)
from ..models.action_describe_network_insights_paths_request import (
    ActionDescribeNetworkInsightsPathsRequest,
    ActionDescribeNetworkInsightsPathsRequestDict,
)
from ..server.server import Server


class NetworkInsightsPathApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NetworkInsightsPathApiWithRawResponse(client, server, auth)

    def create_network_insights_path(
        self,
        body: ActionCreateNetworkInsightsPathRequest | ActionCreateNetworkInsightsPathRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a path to analyze for reachability. Reachability Analyzer enables you to analyze and debug network
        reachability between two resources in your virtual private cloud (VPC). For more information, see the
        Reachability Analyzer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_network_insights_path(body, request_options=request_options))

    def delete_network_insights_path(
        self,
        body: ActionDeleteNetworkInsightsPathRequest | ActionDeleteNetworkInsightsPathRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified path.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_network_insights_path(body, request_options=request_options))

    def describe_network_insights_paths(
        self,
        body: ActionDescribeNetworkInsightsPathsRequest | ActionDescribeNetworkInsightsPathsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your paths.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_network_insights_paths(body, request_options=request_options))

    @property
    def with_raw_response(self) -> NetworkInsightsPathApiWithRawResponse:
        return self._with_raw_response


class AsyncNetworkInsightsPathApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNetworkInsightsPathApiWithRawResponse(client, server, auth)

    async def create_network_insights_path(
        self,
        body: ActionCreateNetworkInsightsPathRequest | ActionCreateNetworkInsightsPathRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a path to analyze for reachability. Reachability Analyzer enables you to analyze and debug network
        reachability between two resources in your virtual private cloud (VPC). For more information, see the
        Reachability Analyzer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_network_insights_path(body, request_options=request_options))

    async def delete_network_insights_path(
        self,
        body: ActionDeleteNetworkInsightsPathRequest | ActionDeleteNetworkInsightsPathRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified path.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_network_insights_path(body, request_options=request_options))

    async def describe_network_insights_paths(
        self,
        body: ActionDescribeNetworkInsightsPathsRequest | ActionDescribeNetworkInsightsPathsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more of your paths.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_network_insights_paths(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncNetworkInsightsPathApiWithRawResponse:
        return self._with_raw_response


class NetworkInsightsPathApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_network_insights_path(
        self,
        body: ActionCreateNetworkInsightsPathRequest | ActionCreateNetworkInsightsPathRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a path to analyze for reachability. Reachability Analyzer enables you to analyze and debug network
        reachability between two resources in your virtual private cloud (VPC). For more information, see the
        Reachability Analyzer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateNetworkInsightsPath"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateNetworkInsightsPathRequest | ActionCreateNetworkInsightsPathRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_network_insights_path(
        self,
        body: ActionDeleteNetworkInsightsPathRequest | ActionDeleteNetworkInsightsPathRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified path.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNetworkInsightsPath"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteNetworkInsightsPathRequest | ActionDeleteNetworkInsightsPathRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_network_insights_paths(
        self,
        body: ActionDescribeNetworkInsightsPathsRequest | ActionDescribeNetworkInsightsPathsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your paths.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNetworkInsightsPaths"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeNetworkInsightsPathsRequest | ActionDescribeNetworkInsightsPathsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncNetworkInsightsPathApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_network_insights_path(
        self,
        body: ActionCreateNetworkInsightsPathRequest | ActionCreateNetworkInsightsPathRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a path to analyze for reachability. Reachability Analyzer enables you to analyze and debug network
        reachability between two resources in your virtual private cloud (VPC). For more information, see the
        Reachability Analyzer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateNetworkInsightsPath"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateNetworkInsightsPathRequest | ActionCreateNetworkInsightsPathRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_network_insights_path(
        self,
        body: ActionDeleteNetworkInsightsPathRequest | ActionDeleteNetworkInsightsPathRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified path.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNetworkInsightsPath"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteNetworkInsightsPathRequest | ActionDeleteNetworkInsightsPathRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_network_insights_paths(
        self,
        body: ActionDescribeNetworkInsightsPathsRequest | ActionDescribeNetworkInsightsPathsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more of your paths.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNetworkInsightsPaths"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeNetworkInsightsPathsRequest | ActionDescribeNetworkInsightsPathsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
