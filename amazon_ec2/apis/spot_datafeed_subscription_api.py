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
from ..models.action_create_spot_datafeed_subscription_request import (
    ActionCreateSpotDatafeedSubscriptionRequest,
    ActionCreateSpotDatafeedSubscriptionRequestDict,
)
from ..models.action_delete_spot_datafeed_subscription_request import (
    ActionDeleteSpotDatafeedSubscriptionRequest,
    ActionDeleteSpotDatafeedSubscriptionRequestDict,
)
from ..models.action_describe_spot_datafeed_subscription_request import (
    ActionDescribeSpotDatafeedSubscriptionRequest,
    ActionDescribeSpotDatafeedSubscriptionRequestDict,
)
from ..server.server import Server


class SpotDatafeedSubscriptionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SpotDatafeedSubscriptionApiWithRawResponse(client, server, auth)

    def create_spot_datafeed_subscription(
        self,
        body: ActionCreateSpotDatafeedSubscriptionRequest | ActionCreateSpotDatafeedSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a data feed for Spot Instances, enabling you to view Spot Instance usage logs. You can create one
        data feed per Amazon Web Services account. For more information, see Spot Instance data feed in the Amazon EC2
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_spot_datafeed_subscription(body, request_options=request_options))

    def delete_spot_datafeed_subscription(
        self,
        body: ActionDeleteSpotDatafeedSubscriptionRequest | ActionDeleteSpotDatafeedSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the data feed for Spot Instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_spot_datafeed_subscription(body, request_options=request_options))

    def describe_spot_datafeed_subscription(
        self,
        body: ActionDescribeSpotDatafeedSubscriptionRequest | ActionDescribeSpotDatafeedSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the data feed for Spot Instances. For more information, see Spot Instance data feed in the Amazon
        EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_spot_datafeed_subscription(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SpotDatafeedSubscriptionApiWithRawResponse:
        return self._with_raw_response


class AsyncSpotDatafeedSubscriptionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSpotDatafeedSubscriptionApiWithRawResponse(client, server, auth)

    async def create_spot_datafeed_subscription(
        self,
        body: ActionCreateSpotDatafeedSubscriptionRequest | ActionCreateSpotDatafeedSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a data feed for Spot Instances, enabling you to view Spot Instance usage logs. You can create one
        data feed per Amazon Web Services account. For more information, see Spot Instance data feed in the Amazon EC2
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_spot_datafeed_subscription(body, request_options=request_options)
        )

    async def delete_spot_datafeed_subscription(
        self,
        body: ActionDeleteSpotDatafeedSubscriptionRequest | ActionDeleteSpotDatafeedSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the data feed for Spot Instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_spot_datafeed_subscription(body, request_options=request_options)
        )

    async def describe_spot_datafeed_subscription(
        self,
        body: ActionDescribeSpotDatafeedSubscriptionRequest | ActionDescribeSpotDatafeedSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the data feed for Spot Instances. For more information, see Spot Instance data feed in the Amazon
        EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_spot_datafeed_subscription(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSpotDatafeedSubscriptionApiWithRawResponse:
        return self._with_raw_response


class SpotDatafeedSubscriptionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_spot_datafeed_subscription(
        self,
        body: ActionCreateSpotDatafeedSubscriptionRequest | ActionCreateSpotDatafeedSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a data feed for Spot Instances, enabling you to view Spot Instance usage logs. You can create one
        data feed per Amazon Web Services account. For more information, see Spot Instance data feed in the Amazon EC2
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSpotDatafeedSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateSpotDatafeedSubscriptionRequest | ActionCreateSpotDatafeedSubscriptionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_spot_datafeed_subscription(
        self,
        body: ActionDeleteSpotDatafeedSubscriptionRequest | ActionDeleteSpotDatafeedSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the data feed for Spot Instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSpotDatafeedSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteSpotDatafeedSubscriptionRequest | ActionDeleteSpotDatafeedSubscriptionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_spot_datafeed_subscription(
        self,
        body: ActionDescribeSpotDatafeedSubscriptionRequest | ActionDescribeSpotDatafeedSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the data feed for Spot Instances. For more information, see Spot Instance data feed in the Amazon
        EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSpotDatafeedSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeSpotDatafeedSubscriptionRequest | ActionDescribeSpotDatafeedSubscriptionRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncSpotDatafeedSubscriptionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_spot_datafeed_subscription(
        self,
        body: ActionCreateSpotDatafeedSubscriptionRequest | ActionCreateSpotDatafeedSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a data feed for Spot Instances, enabling you to view Spot Instance usage logs. You can create one
        data feed per Amazon Web Services account. For more information, see Spot Instance data feed in the Amazon EC2
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSpotDatafeedSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateSpotDatafeedSubscriptionRequest | ActionCreateSpotDatafeedSubscriptionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_spot_datafeed_subscription(
        self,
        body: ActionDeleteSpotDatafeedSubscriptionRequest | ActionDeleteSpotDatafeedSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the data feed for Spot Instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSpotDatafeedSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteSpotDatafeedSubscriptionRequest | ActionDeleteSpotDatafeedSubscriptionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_spot_datafeed_subscription(
        self,
        body: ActionDescribeSpotDatafeedSubscriptionRequest | ActionDescribeSpotDatafeedSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the data feed for Spot Instances. For more information, see Spot Instance data feed in the Amazon
        EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSpotDatafeedSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeSpotDatafeedSubscriptionRequest | ActionDescribeSpotDatafeedSubscriptionRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
