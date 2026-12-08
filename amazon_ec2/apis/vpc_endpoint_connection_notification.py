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
from ..models.action_create_vpc_endpoint_connection_notification_request import (
    ActionCreateVpcEndpointConnectionNotificationRequest,
    ActionCreateVpcEndpointConnectionNotificationRequestDict,
)
from ..models.action_delete_vpc_endpoint_connection_notifications_request import (
    ActionDeleteVpcEndpointConnectionNotificationsRequest,
    ActionDeleteVpcEndpointConnectionNotificationsRequestDict,
)
from ..models.action_describe_vpc_endpoint_connection_notifications_request import (
    ActionDescribeVpcEndpointConnectionNotificationsRequest,
    ActionDescribeVpcEndpointConnectionNotificationsRequestDict,
)
from ..models.action_modify_vpc_endpoint_connection_notification_request import (
    ActionModifyVpcEndpointConnectionNotificationRequest,
    ActionModifyVpcEndpointConnectionNotificationRequestDict,
)
from ..server.server import Server


class VpcEndpointConnectionNotification:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpcEndpointConnectionNotificationWithRawResponse(client, server, auth)

    def create_vpc_endpoint_connection_notification(
        self,
        body: (
            ActionCreateVpcEndpointConnectionNotificationRequest
            | ActionCreateVpcEndpointConnectionNotificationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a connection notification for a specified VPC endpoint or VPC endpoint service. A connection
        notification notifies you of specific endpoint events. You must create an SNS topic to receive notifications.
        For more information, see Creating an Amazon SNS topic in the Amazon SNS Developer Guide. You can create a
        connection notification for interface endpoints only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_vpc_endpoint_connection_notification(body, request_options=request_options)
        )

    def delete_vpc_endpoint_connection_notifications(
        self,
        body: (
            ActionDeleteVpcEndpointConnectionNotificationsRequest
            | ActionDeleteVpcEndpointConnectionNotificationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPC endpoint connection notifications.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_vpc_endpoint_connection_notifications(body, request_options=request_options)
        )

    def describe_vpc_endpoint_connection_notifications(
        self,
        body: (
            ActionDescribeVpcEndpointConnectionNotificationsRequest
            | ActionDescribeVpcEndpointConnectionNotificationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the connection notifications for VPC endpoints and VPC endpoint services.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_vpc_endpoint_connection_notifications(
                body, request_options=request_options
            ),
        )

    def modify_vpc_endpoint_connection_notification(
        self,
        body: (
            ActionModifyVpcEndpointConnectionNotificationRequest
            | ActionModifyVpcEndpointConnectionNotificationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a connection notification for VPC endpoint or VPC endpoint service. You can change the SNS topic for
        the notification, or the events for which to be notified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_vpc_endpoint_connection_notification(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> VpcEndpointConnectionNotificationWithRawResponse:
        return self._with_raw_response


class AsyncVpcEndpointConnectionNotification:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpcEndpointConnectionNotificationWithRawResponse(client, server, auth)

    async def create_vpc_endpoint_connection_notification(
        self,
        body: (
            ActionCreateVpcEndpointConnectionNotificationRequest
            | ActionCreateVpcEndpointConnectionNotificationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a connection notification for a specified VPC endpoint or VPC endpoint service. A connection
        notification notifies you of specific endpoint events. You must create an SNS topic to receive notifications.
        For more information, see Creating an Amazon SNS topic in the Amazon SNS Developer Guide. You can create a
        connection notification for interface endpoints only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_vpc_endpoint_connection_notification(
                body, request_options=request_options
            ),
        )

    async def delete_vpc_endpoint_connection_notifications(
        self,
        body: (
            ActionDeleteVpcEndpointConnectionNotificationsRequest
            | ActionDeleteVpcEndpointConnectionNotificationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPC endpoint connection notifications.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_vpc_endpoint_connection_notifications(
                body, request_options=request_options
            ),
        )

    async def describe_vpc_endpoint_connection_notifications(
        self,
        body: (
            ActionDescribeVpcEndpointConnectionNotificationsRequest
            | ActionDescribeVpcEndpointConnectionNotificationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the connection notifications for VPC endpoints and VPC endpoint services.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_vpc_endpoint_connection_notifications(
                body, request_options=request_options
            ),
        )

    async def modify_vpc_endpoint_connection_notification(
        self,
        body: (
            ActionModifyVpcEndpointConnectionNotificationRequest
            | ActionModifyVpcEndpointConnectionNotificationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a connection notification for VPC endpoint or VPC endpoint service. You can change the SNS topic for
        the notification, or the events for which to be notified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_vpc_endpoint_connection_notification(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncVpcEndpointConnectionNotificationWithRawResponse:
        return self._with_raw_response


class VpcEndpointConnectionNotificationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_vpc_endpoint_connection_notification(
        self,
        body: (
            ActionCreateVpcEndpointConnectionNotificationRequest
            | ActionCreateVpcEndpointConnectionNotificationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a connection notification for a specified VPC endpoint or VPC endpoint service. A connection
        notification notifies you of specific endpoint events. You must create an SNS topic to receive notifications.
        For more information, see Creating an Amazon SNS topic in the Amazon SNS Developer Guide. You can create a
        connection notification for interface endpoints only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpcEndpointConnectionNotification"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateVpcEndpointConnectionNotificationRequest
                        | ActionCreateVpcEndpointConnectionNotificationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_vpc_endpoint_connection_notifications(
        self,
        body: (
            ActionDeleteVpcEndpointConnectionNotificationsRequest
            | ActionDeleteVpcEndpointConnectionNotificationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPC endpoint connection notifications.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpcEndpointConnectionNotifications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteVpcEndpointConnectionNotificationsRequest
                        | ActionDeleteVpcEndpointConnectionNotificationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_vpc_endpoint_connection_notifications(
        self,
        body: (
            ActionDescribeVpcEndpointConnectionNotificationsRequest
            | ActionDescribeVpcEndpointConnectionNotificationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the connection notifications for VPC endpoints and VPC endpoint services.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcEndpointConnectionNotifications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeVpcEndpointConnectionNotificationsRequest
                        | ActionDescribeVpcEndpointConnectionNotificationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_vpc_endpoint_connection_notification(
        self,
        body: (
            ActionModifyVpcEndpointConnectionNotificationRequest
            | ActionModifyVpcEndpointConnectionNotificationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a connection notification for VPC endpoint or VPC endpoint service. You can change the SNS topic for
        the notification, or the events for which to be notified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVpcEndpointConnectionNotification"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyVpcEndpointConnectionNotificationRequest
                        | ActionModifyVpcEndpointConnectionNotificationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVpcEndpointConnectionNotificationWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_vpc_endpoint_connection_notification(
        self,
        body: (
            ActionCreateVpcEndpointConnectionNotificationRequest
            | ActionCreateVpcEndpointConnectionNotificationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a connection notification for a specified VPC endpoint or VPC endpoint service. A connection
        notification notifies you of specific endpoint events. You must create an SNS topic to receive notifications.
        For more information, see Creating an Amazon SNS topic in the Amazon SNS Developer Guide. You can create a
        connection notification for interface endpoints only.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpcEndpointConnectionNotification"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateVpcEndpointConnectionNotificationRequest
                        | ActionCreateVpcEndpointConnectionNotificationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_vpc_endpoint_connection_notifications(
        self,
        body: (
            ActionDeleteVpcEndpointConnectionNotificationsRequest
            | ActionDeleteVpcEndpointConnectionNotificationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPC endpoint connection notifications.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpcEndpointConnectionNotifications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteVpcEndpointConnectionNotificationsRequest
                        | ActionDeleteVpcEndpointConnectionNotificationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_vpc_endpoint_connection_notifications(
        self,
        body: (
            ActionDescribeVpcEndpointConnectionNotificationsRequest
            | ActionDescribeVpcEndpointConnectionNotificationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the connection notifications for VPC endpoints and VPC endpoint services.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcEndpointConnectionNotifications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeVpcEndpointConnectionNotificationsRequest
                        | ActionDescribeVpcEndpointConnectionNotificationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_vpc_endpoint_connection_notification(
        self,
        body: (
            ActionModifyVpcEndpointConnectionNotificationRequest
            | ActionModifyVpcEndpointConnectionNotificationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a connection notification for VPC endpoint or VPC endpoint service. You can change the SNS topic for
        the notification, or the events for which to be notified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVpcEndpointConnectionNotification"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyVpcEndpointConnectionNotificationRequest
                        | ActionModifyVpcEndpointConnectionNotificationRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
