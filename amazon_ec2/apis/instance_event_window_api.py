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
from ..models.action_associate_instance_event_window_request import (
    ActionAssociateInstanceEventWindowRequest,
    ActionAssociateInstanceEventWindowRequestDict,
)
from ..models.action_create_instance_event_window_request import (
    ActionCreateInstanceEventWindowRequest,
    ActionCreateInstanceEventWindowRequestDict,
)
from ..models.action_delete_instance_event_window_request import (
    ActionDeleteInstanceEventWindowRequest,
    ActionDeleteInstanceEventWindowRequestDict,
)
from ..models.action_describe_instance_event_windows_request import (
    ActionDescribeInstanceEventWindowsRequest,
    ActionDescribeInstanceEventWindowsRequestDict,
)
from ..models.action_disassociate_instance_event_window_request import (
    ActionDisassociateInstanceEventWindowRequest,
    ActionDisassociateInstanceEventWindowRequestDict,
)
from ..models.action_modify_instance_event_window_request import (
    ActionModifyInstanceEventWindowRequest,
    ActionModifyInstanceEventWindowRequestDict,
)
from ..server.server import Server


class InstanceEventWindowApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InstanceEventWindowApiWithRawResponse(client, server, auth)

    def associate_instance_event_window(
        self,
        body: ActionAssociateInstanceEventWindowRequest | ActionAssociateInstanceEventWindowRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates one or more targets with an event window. Only one type of target (instance IDs, Dedicated Host
        IDs, or tags) can be specified with an event window. For more information, see Define event windows for
        scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_instance_event_window(body, request_options=request_options))

    def create_instance_event_window(
        self,
        body: ActionCreateInstanceEventWindowRequest | ActionCreateInstanceEventWindowRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an event window in which scheduled events for the associated Amazon EC2 instances can run. You can
        define either a set of time ranges or a cron expression when creating the event window, but not both. All event
        window times are in UTC. You can create up to 200 event windows per Amazon Web Services Region. When you create
        the event window, targets (instance IDs, Dedicated Host IDs, or tags) are not yet associated with it. To ensure
        that the event window can be used, you must associate one or more targets with it by using the
        AssociateInstanceEventWindow API. Event windows are applicable only for scheduled events that stop, reboot, or
        terminate instances. Event windows are not applicable for: Expedited scheduled events and network maintenance
        events. Unscheduled maintenance such as AutoRecovery and unplanned reboots. For more information, see Define
        event windows for scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_instance_event_window(body, request_options=request_options))

    def delete_instance_event_window(
        self,
        body: ActionDeleteInstanceEventWindowRequest | ActionDeleteInstanceEventWindowRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified event window. For more information, see Define event windows for scheduled events in
        the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_instance_event_window(body, request_options=request_options))

    def describe_instance_event_windows(
        self,
        body: ActionDescribeInstanceEventWindowsRequest | ActionDescribeInstanceEventWindowsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified event windows or all event windows. If you specify event window IDs, the output
        includes information for only the specified event windows. If you specify filters, the output includes
        information for only those event windows that meet the filter criteria. If you do not specify event windows IDs
        or filters, the output includes information for all event windows, which can affect performance. We recommend
        that you use pagination to ensure that the operation returns quickly and successfully. For more information, see
        Define event windows for scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_instance_event_windows(body, request_options=request_options))

    def disassociate_instance_event_window(
        self,
        body: ActionDisassociateInstanceEventWindowRequest | ActionDisassociateInstanceEventWindowRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates one or more targets from an event window. For more information, see Define event windows for
        scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disassociate_instance_event_window(body, request_options=request_options))

    def modify_instance_event_window(
        self,
        body: ActionModifyInstanceEventWindowRequest | ActionModifyInstanceEventWindowRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified event window. You can define either a set of time ranges or a cron expression when
        modifying the event window, but not both. To modify the targets associated with the event window, use the
        AssociateInstanceEventWindow and DisassociateInstanceEventWindow API. If Amazon Web Services has already
        scheduled an event, modifying an event window won't change the time of the scheduled event. For more
        information, see Define event windows for scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_instance_event_window(body, request_options=request_options))

    @property
    def with_raw_response(self) -> InstanceEventWindowApiWithRawResponse:
        return self._with_raw_response


class AsyncInstanceEventWindowApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInstanceEventWindowApiWithRawResponse(client, server, auth)

    async def associate_instance_event_window(
        self,
        body: ActionAssociateInstanceEventWindowRequest | ActionAssociateInstanceEventWindowRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates one or more targets with an event window. Only one type of target (instance IDs, Dedicated Host
        IDs, or tags) can be specified with an event window. For more information, see Define event windows for
        scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_instance_event_window(body, request_options=request_options)
        )

    async def create_instance_event_window(
        self,
        body: ActionCreateInstanceEventWindowRequest | ActionCreateInstanceEventWindowRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an event window in which scheduled events for the associated Amazon EC2 instances can run. You can
        define either a set of time ranges or a cron expression when creating the event window, but not both. All event
        window times are in UTC. You can create up to 200 event windows per Amazon Web Services Region. When you create
        the event window, targets (instance IDs, Dedicated Host IDs, or tags) are not yet associated with it. To ensure
        that the event window can be used, you must associate one or more targets with it by using the
        AssociateInstanceEventWindow API. Event windows are applicable only for scheduled events that stop, reboot, or
        terminate instances. Event windows are not applicable for: Expedited scheduled events and network maintenance
        events. Unscheduled maintenance such as AutoRecovery and unplanned reboots. For more information, see Define
        event windows for scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_instance_event_window(body, request_options=request_options))

    async def delete_instance_event_window(
        self,
        body: ActionDeleteInstanceEventWindowRequest | ActionDeleteInstanceEventWindowRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified event window. For more information, see Define event windows for scheduled events in
        the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_instance_event_window(body, request_options=request_options))

    async def describe_instance_event_windows(
        self,
        body: ActionDescribeInstanceEventWindowsRequest | ActionDescribeInstanceEventWindowsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified event windows or all event windows. If you specify event window IDs, the output
        includes information for only the specified event windows. If you specify filters, the output includes
        information for only those event windows that meet the filter criteria. If you do not specify event windows IDs
        or filters, the output includes information for all event windows, which can affect performance. We recommend
        that you use pagination to ensure that the operation returns quickly and successfully. For more information, see
        Define event windows for scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_instance_event_windows(body, request_options=request_options)
        )

    async def disassociate_instance_event_window(
        self,
        body: ActionDisassociateInstanceEventWindowRequest | ActionDisassociateInstanceEventWindowRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates one or more targets from an event window. For more information, see Define event windows for
        scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_instance_event_window(body, request_options=request_options)
        )

    async def modify_instance_event_window(
        self,
        body: ActionModifyInstanceEventWindowRequest | ActionModifyInstanceEventWindowRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified event window. You can define either a set of time ranges or a cron expression when
        modifying the event window, but not both. To modify the targets associated with the event window, use the
        AssociateInstanceEventWindow and DisassociateInstanceEventWindow API. If Amazon Web Services has already
        scheduled an event, modifying an event window won't change the time of the scheduled event. For more
        information, see Define event windows for scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_instance_event_window(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncInstanceEventWindowApiWithRawResponse:
        return self._with_raw_response


class InstanceEventWindowApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_instance_event_window(
        self,
        body: ActionAssociateInstanceEventWindowRequest | ActionAssociateInstanceEventWindowRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates one or more targets with an event window. Only one type of target (instance IDs, Dedicated Host
        IDs, or tags) can be specified with an event window. For more information, see Define event windows for
        scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateInstanceEventWindow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateInstanceEventWindowRequest | ActionAssociateInstanceEventWindowRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_instance_event_window(
        self,
        body: ActionCreateInstanceEventWindowRequest | ActionCreateInstanceEventWindowRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an event window in which scheduled events for the associated Amazon EC2 instances can run. You can
        define either a set of time ranges or a cron expression when creating the event window, but not both. All event
        window times are in UTC. You can create up to 200 event windows per Amazon Web Services Region. When you create
        the event window, targets (instance IDs, Dedicated Host IDs, or tags) are not yet associated with it. To ensure
        that the event window can be used, you must associate one or more targets with it by using the
        AssociateInstanceEventWindow API. Event windows are applicable only for scheduled events that stop, reboot, or
        terminate instances. Event windows are not applicable for: Expedited scheduled events and network maintenance
        events. Unscheduled maintenance such as AutoRecovery and unplanned reboots. For more information, see Define
        event windows for scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateInstanceEventWindow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateInstanceEventWindowRequest | ActionCreateInstanceEventWindowRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_instance_event_window(
        self,
        body: ActionDeleteInstanceEventWindowRequest | ActionDeleteInstanceEventWindowRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified event window. For more information, see Define event windows for scheduled events in
        the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteInstanceEventWindow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteInstanceEventWindowRequest | ActionDeleteInstanceEventWindowRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_instance_event_windows(
        self,
        body: ActionDescribeInstanceEventWindowsRequest | ActionDescribeInstanceEventWindowsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified event windows or all event windows. If you specify event window IDs, the output
        includes information for only the specified event windows. If you specify filters, the output includes
        information for only those event windows that meet the filter criteria. If you do not specify event windows IDs
        or filters, the output includes information for all event windows, which can affect performance. We recommend
        that you use pagination to ensure that the operation returns quickly and successfully. For more information, see
        Define event windows for scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceEventWindows"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeInstanceEventWindowsRequest | ActionDescribeInstanceEventWindowsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disassociate_instance_event_window(
        self,
        body: ActionDisassociateInstanceEventWindowRequest | ActionDisassociateInstanceEventWindowRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates one or more targets from an event window. For more information, see Define event windows for
        scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateInstanceEventWindow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisassociateInstanceEventWindowRequest | ActionDisassociateInstanceEventWindowRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_instance_event_window(
        self,
        body: ActionModifyInstanceEventWindowRequest | ActionModifyInstanceEventWindowRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified event window. You can define either a set of time ranges or a cron expression when
        modifying the event window, but not both. To modify the targets associated with the event window, use the
        AssociateInstanceEventWindow and DisassociateInstanceEventWindow API. If Amazon Web Services has already
        scheduled an event, modifying an event window won't change the time of the scheduled event. For more
        information, see Define event windows for scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyInstanceEventWindow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyInstanceEventWindowRequest | ActionModifyInstanceEventWindowRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncInstanceEventWindowApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_instance_event_window(
        self,
        body: ActionAssociateInstanceEventWindowRequest | ActionAssociateInstanceEventWindowRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates one or more targets with an event window. Only one type of target (instance IDs, Dedicated Host
        IDs, or tags) can be specified with an event window. For more information, see Define event windows for
        scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateInstanceEventWindow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateInstanceEventWindowRequest | ActionAssociateInstanceEventWindowRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_instance_event_window(
        self,
        body: ActionCreateInstanceEventWindowRequest | ActionCreateInstanceEventWindowRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an event window in which scheduled events for the associated Amazon EC2 instances can run. You can
        define either a set of time ranges or a cron expression when creating the event window, but not both. All event
        window times are in UTC. You can create up to 200 event windows per Amazon Web Services Region. When you create
        the event window, targets (instance IDs, Dedicated Host IDs, or tags) are not yet associated with it. To ensure
        that the event window can be used, you must associate one or more targets with it by using the
        AssociateInstanceEventWindow API. Event windows are applicable only for scheduled events that stop, reboot, or
        terminate instances. Event windows are not applicable for: Expedited scheduled events and network maintenance
        events. Unscheduled maintenance such as AutoRecovery and unplanned reboots. For more information, see Define
        event windows for scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateInstanceEventWindow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateInstanceEventWindowRequest | ActionCreateInstanceEventWindowRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_instance_event_window(
        self,
        body: ActionDeleteInstanceEventWindowRequest | ActionDeleteInstanceEventWindowRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified event window. For more information, see Define event windows for scheduled events in
        the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteInstanceEventWindow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteInstanceEventWindowRequest | ActionDeleteInstanceEventWindowRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_instance_event_windows(
        self,
        body: ActionDescribeInstanceEventWindowsRequest | ActionDescribeInstanceEventWindowsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified event windows or all event windows. If you specify event window IDs, the output
        includes information for only the specified event windows. If you specify filters, the output includes
        information for only those event windows that meet the filter criteria. If you do not specify event windows IDs
        or filters, the output includes information for all event windows, which can affect performance. We recommend
        that you use pagination to ensure that the operation returns quickly and successfully. For more information, see
        Define event windows for scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceEventWindows"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeInstanceEventWindowsRequest | ActionDescribeInstanceEventWindowsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disassociate_instance_event_window(
        self,
        body: ActionDisassociateInstanceEventWindowRequest | ActionDisassociateInstanceEventWindowRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates one or more targets from an event window. For more information, see Define event windows for
        scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateInstanceEventWindow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisassociateInstanceEventWindowRequest | ActionDisassociateInstanceEventWindowRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_instance_event_window(
        self,
        body: ActionModifyInstanceEventWindowRequest | ActionModifyInstanceEventWindowRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified event window. You can define either a set of time ranges or a cron expression when
        modifying the event window, but not both. To modify the targets associated with the event window, use the
        AssociateInstanceEventWindow and DisassociateInstanceEventWindow API. If Amazon Web Services has already
        scheduled an event, modifying an event window won't change the time of the scheduled event. For more
        information, see Define event windows for scheduled events in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyInstanceEventWindow"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyInstanceEventWindowRequest | ActionModifyInstanceEventWindowRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
