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
from ..models.action_deregister_instance_event_notification_attributes_request import (
    ActionDeregisterInstanceEventNotificationAttributesRequest,
    ActionDeregisterInstanceEventNotificationAttributesRequestDict,
)
from ..models.action_describe_instance_event_notification_attributes_request import (
    ActionDescribeInstanceEventNotificationAttributesRequest,
    ActionDescribeInstanceEventNotificationAttributesRequestDict,
)
from ..models.action_register_instance_event_notification_attributes_request import (
    ActionRegisterInstanceEventNotificationAttributesRequest,
    ActionRegisterInstanceEventNotificationAttributesRequestDict,
)
from ..server.server import Server


class InstanceEventNotificationAttribute:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InstanceEventNotificationAttributeWithRawResponse(client, server, auth)

    def deregister_instance_event_notification_attributes(
        self,
        body: (
            ActionDeregisterInstanceEventNotificationAttributesRequest
            | ActionDeregisterInstanceEventNotificationAttributesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters tag keys to prevent tags that have the specified tag keys from being included in scheduled event
        notifications for resources in the Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.deregister_instance_event_notification_attributes(
                body, request_options=request_options
            ),
        )

    def describe_instance_event_notification_attributes(
        self,
        body: (
            ActionDescribeInstanceEventNotificationAttributesRequest
            | ActionDescribeInstanceEventNotificationAttributesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the tag keys that are registered to appear in scheduled event notifications for resources in the
        current Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_instance_event_notification_attributes(
                body, request_options=request_options
            ),
        )

    def register_instance_event_notification_attributes(
        self,
        body: (
            ActionRegisterInstanceEventNotificationAttributesRequest
            | ActionRegisterInstanceEventNotificationAttributesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Registers a set of tag keys to include in scheduled event notifications for your resources. To remove tags,
        use DeregisterInstanceEventNotificationAttributes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.register_instance_event_notification_attributes(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> InstanceEventNotificationAttributeWithRawResponse:
        return self._with_raw_response


class AsyncInstanceEventNotificationAttribute:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInstanceEventNotificationAttributeWithRawResponse(client, server, auth)

    async def deregister_instance_event_notification_attributes(
        self,
        body: (
            ActionDeregisterInstanceEventNotificationAttributesRequest
            | ActionDeregisterInstanceEventNotificationAttributesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters tag keys to prevent tags that have the specified tag keys from being included in scheduled event
        notifications for resources in the Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.deregister_instance_event_notification_attributes(
                body, request_options=request_options
            ),
        )

    async def describe_instance_event_notification_attributes(
        self,
        body: (
            ActionDescribeInstanceEventNotificationAttributesRequest
            | ActionDescribeInstanceEventNotificationAttributesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the tag keys that are registered to appear in scheduled event notifications for resources in the
        current Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_instance_event_notification_attributes(
                body, request_options=request_options
            ),
        )

    async def register_instance_event_notification_attributes(
        self,
        body: (
            ActionRegisterInstanceEventNotificationAttributesRequest
            | ActionRegisterInstanceEventNotificationAttributesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers a set of tag keys to include in scheduled event notifications for your resources. To remove tags,
        use DeregisterInstanceEventNotificationAttributes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.register_instance_event_notification_attributes(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInstanceEventNotificationAttributeWithRawResponse:
        return self._with_raw_response


class InstanceEventNotificationAttributeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def deregister_instance_event_notification_attributes(
        self,
        body: (
            ActionDeregisterInstanceEventNotificationAttributesRequest
            | ActionDeregisterInstanceEventNotificationAttributesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deregisters tag keys to prevent tags that have the specified tag keys from being included in scheduled event
        notifications for resources in the Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeregisterInstanceEventNotificationAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeregisterInstanceEventNotificationAttributesRequest
                        | ActionDeregisterInstanceEventNotificationAttributesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_instance_event_notification_attributes(
        self,
        body: (
            ActionDescribeInstanceEventNotificationAttributesRequest
            | ActionDescribeInstanceEventNotificationAttributesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the tag keys that are registered to appear in scheduled event notifications for resources in the
        current Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceEventNotificationAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeInstanceEventNotificationAttributesRequest
                        | ActionDescribeInstanceEventNotificationAttributesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def register_instance_event_notification_attributes(
        self,
        body: (
            ActionRegisterInstanceEventNotificationAttributesRequest
            | ActionRegisterInstanceEventNotificationAttributesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Registers a set of tag keys to include in scheduled event notifications for your resources. To remove tags,
        use DeregisterInstanceEventNotificationAttributes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RegisterInstanceEventNotificationAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRegisterInstanceEventNotificationAttributesRequest
                        | ActionRegisterInstanceEventNotificationAttributesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncInstanceEventNotificationAttributeWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def deregister_instance_event_notification_attributes(
        self,
        body: (
            ActionDeregisterInstanceEventNotificationAttributesRequest
            | ActionDeregisterInstanceEventNotificationAttributesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deregisters tag keys to prevent tags that have the specified tag keys from being included in scheduled event
        notifications for resources in the Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeregisterInstanceEventNotificationAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeregisterInstanceEventNotificationAttributesRequest
                        | ActionDeregisterInstanceEventNotificationAttributesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_instance_event_notification_attributes(
        self,
        body: (
            ActionDescribeInstanceEventNotificationAttributesRequest
            | ActionDescribeInstanceEventNotificationAttributesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the tag keys that are registered to appear in scheduled event notifications for resources in the
        current Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceEventNotificationAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeInstanceEventNotificationAttributesRequest
                        | ActionDescribeInstanceEventNotificationAttributesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def register_instance_event_notification_attributes(
        self,
        body: (
            ActionRegisterInstanceEventNotificationAttributesRequest
            | ActionRegisterInstanceEventNotificationAttributesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Registers a set of tag keys to include in scheduled event notifications for your resources. To remove tags,
        use DeregisterInstanceEventNotificationAttributes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RegisterInstanceEventNotificationAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRegisterInstanceEventNotificationAttributesRequest
                        | ActionRegisterInstanceEventNotificationAttributesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
