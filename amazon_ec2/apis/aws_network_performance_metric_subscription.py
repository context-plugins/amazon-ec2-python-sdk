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
from ..models.action_describe_aws_network_performance_metric_subscriptions_request import (
    ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequest,
    ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequestDict,
)
from ..models.action_disable_aws_network_performance_metric_subscription_request import (
    ActionDisableAwsNetworkPerformanceMetricSubscriptionRequest,
    ActionDisableAwsNetworkPerformanceMetricSubscriptionRequestDict,
)
from ..models.action_enable_aws_network_performance_metric_subscription_request import (
    ActionEnableAwsNetworkPerformanceMetricSubscriptionRequest,
    ActionEnableAwsNetworkPerformanceMetricSubscriptionRequestDict,
)
from ..server.server import Server


class AwsNetworkPerformanceMetricSubscription:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AwsNetworkPerformanceMetricSubscriptionWithRawResponse(client, server, auth)

    def describe_aws_network_performance_metric_subscriptions(
        self,
        body: (
            ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequest
            | ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the current Infrastructure Performance metric subscriptions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_aws_network_performance_metric_subscriptions(
                body, request_options=request_options
            ),
        )

    def disable_aws_network_performance_metric_subscription(
        self,
        body: (
            ActionDisableAwsNetworkPerformanceMetricSubscriptionRequest
            | ActionDisableAwsNetworkPerformanceMetricSubscriptionRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables Infrastructure Performance metric subscriptions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disable_aws_network_performance_metric_subscription(
                body, request_options=request_options
            ),
        )

    def enable_aws_network_performance_metric_subscription(
        self,
        body: (
            ActionEnableAwsNetworkPerformanceMetricSubscriptionRequest
            | ActionEnableAwsNetworkPerformanceMetricSubscriptionRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables Infrastructure Performance subscriptions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.enable_aws_network_performance_metric_subscription(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AwsNetworkPerformanceMetricSubscriptionWithRawResponse:
        return self._with_raw_response


class AsyncAwsNetworkPerformanceMetricSubscription:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAwsNetworkPerformanceMetricSubscriptionWithRawResponse(client, server, auth)

    async def describe_aws_network_performance_metric_subscriptions(
        self,
        body: (
            ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequest
            | ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the current Infrastructure Performance metric subscriptions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_aws_network_performance_metric_subscriptions(
                body, request_options=request_options
            ),
        )

    async def disable_aws_network_performance_metric_subscription(
        self,
        body: (
            ActionDisableAwsNetworkPerformanceMetricSubscriptionRequest
            | ActionDisableAwsNetworkPerformanceMetricSubscriptionRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables Infrastructure Performance metric subscriptions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_aws_network_performance_metric_subscription(
                body, request_options=request_options
            ),
        )

    async def enable_aws_network_performance_metric_subscription(
        self,
        body: (
            ActionEnableAwsNetworkPerformanceMetricSubscriptionRequest
            | ActionEnableAwsNetworkPerformanceMetricSubscriptionRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables Infrastructure Performance subscriptions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_aws_network_performance_metric_subscription(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAwsNetworkPerformanceMetricSubscriptionWithRawResponse:
        return self._with_raw_response


class AwsNetworkPerformanceMetricSubscriptionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_aws_network_performance_metric_subscriptions(
        self,
        body: (
            ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequest
            | ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the current Infrastructure Performance metric subscriptions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAwsNetworkPerformanceMetricSubscriptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequest
                        | ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disable_aws_network_performance_metric_subscription(
        self,
        body: (
            ActionDisableAwsNetworkPerformanceMetricSubscriptionRequest
            | ActionDisableAwsNetworkPerformanceMetricSubscriptionRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables Infrastructure Performance metric subscriptions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableAwsNetworkPerformanceMetricSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisableAwsNetworkPerformanceMetricSubscriptionRequest
                        | ActionDisableAwsNetworkPerformanceMetricSubscriptionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def enable_aws_network_performance_metric_subscription(
        self,
        body: (
            ActionEnableAwsNetworkPerformanceMetricSubscriptionRequest
            | ActionEnableAwsNetworkPerformanceMetricSubscriptionRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables Infrastructure Performance subscriptions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableAwsNetworkPerformanceMetricSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionEnableAwsNetworkPerformanceMetricSubscriptionRequest
                        | ActionEnableAwsNetworkPerformanceMetricSubscriptionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncAwsNetworkPerformanceMetricSubscriptionWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def describe_aws_network_performance_metric_subscriptions(
        self,
        body: (
            ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequest
            | ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the current Infrastructure Performance metric subscriptions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAwsNetworkPerformanceMetricSubscriptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequest
                        | ActionDescribeAwsNetworkPerformanceMetricSubscriptionsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disable_aws_network_performance_metric_subscription(
        self,
        body: (
            ActionDisableAwsNetworkPerformanceMetricSubscriptionRequest
            | ActionDisableAwsNetworkPerformanceMetricSubscriptionRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables Infrastructure Performance metric subscriptions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableAwsNetworkPerformanceMetricSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisableAwsNetworkPerformanceMetricSubscriptionRequest
                        | ActionDisableAwsNetworkPerformanceMetricSubscriptionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def enable_aws_network_performance_metric_subscription(
        self,
        body: (
            ActionEnableAwsNetworkPerformanceMetricSubscriptionRequest
            | ActionEnableAwsNetworkPerformanceMetricSubscriptionRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables Infrastructure Performance subscriptions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableAwsNetworkPerformanceMetricSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionEnableAwsNetworkPerformanceMetricSubscriptionRequest
                        | ActionEnableAwsNetworkPerformanceMetricSubscriptionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
