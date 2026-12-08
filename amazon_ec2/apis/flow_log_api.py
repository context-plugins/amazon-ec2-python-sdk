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
from ..models.action_create_flow_logs_request import ActionCreateFlowLogsRequest, ActionCreateFlowLogsRequestDict
from ..models.action_delete_flow_logs_request import ActionDeleteFlowLogsRequest, ActionDeleteFlowLogsRequestDict
from ..models.action_describe_flow_logs_request import ActionDescribeFlowLogsRequest, ActionDescribeFlowLogsRequestDict
from ..server.server import Server


class FlowLogApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FlowLogApiWithRawResponse(client, server, auth)

    def create_flow_logs(
        self,
        body: ActionCreateFlowLogsRequest | ActionCreateFlowLogsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates one or more flow logs to capture information about IP traffic for a specific network interface,
        subnet, or VPC. Flow log data for a monitored network interface is recorded as flow log records, which are log
        events consisting of fields that describe the traffic flow. For more information, see Flow log records in the
        Amazon VPC User Guide. When publishing to CloudWatch Logs, flow log records are published to a log group, and
        each network interface has a unique log stream in the log group. When publishing to Amazon S3, flow log records
        for all of the monitored network interfaces are published to a single log file object that is stored in the
        specified bucket. For more information, see VPC Flow Logs in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_flow_logs(body, request_options=request_options))

    def delete_flow_logs(
        self,
        body: ActionDeleteFlowLogsRequest | ActionDeleteFlowLogsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes one or more flow logs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_flow_logs(body, request_options=request_options))

    def describe_flow_logs(
        self,
        body: ActionDescribeFlowLogsRequest | ActionDescribeFlowLogsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more flow logs. To view the published flow log records, you must view the log destination.
        For example, the CloudWatch Logs log group, the Amazon S3 bucket, or the Kinesis Data Firehose delivery stream.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_flow_logs(body, request_options=request_options))

    @property
    def with_raw_response(self) -> FlowLogApiWithRawResponse:
        return self._with_raw_response


class AsyncFlowLogApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFlowLogApiWithRawResponse(client, server, auth)

    async def create_flow_logs(
        self,
        body: ActionCreateFlowLogsRequest | ActionCreateFlowLogsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates one or more flow logs to capture information about IP traffic for a specific network interface,
        subnet, or VPC. Flow log data for a monitored network interface is recorded as flow log records, which are log
        events consisting of fields that describe the traffic flow. For more information, see Flow log records in the
        Amazon VPC User Guide. When publishing to CloudWatch Logs, flow log records are published to a log group, and
        each network interface has a unique log stream in the log group. When publishing to Amazon S3, flow log records
        for all of the monitored network interfaces are published to a single log file object that is stored in the
        specified bucket. For more information, see VPC Flow Logs in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_flow_logs(body, request_options=request_options))

    async def delete_flow_logs(
        self,
        body: ActionDeleteFlowLogsRequest | ActionDeleteFlowLogsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes one or more flow logs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_flow_logs(body, request_options=request_options))

    async def describe_flow_logs(
        self,
        body: ActionDescribeFlowLogsRequest | ActionDescribeFlowLogsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more flow logs. To view the published flow log records, you must view the log destination.
        For example, the CloudWatch Logs log group, the Amazon S3 bucket, or the Kinesis Data Firehose delivery stream.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_flow_logs(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFlowLogApiWithRawResponse:
        return self._with_raw_response


class FlowLogApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_flow_logs(
        self,
        body: ActionCreateFlowLogsRequest | ActionCreateFlowLogsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates one or more flow logs to capture information about IP traffic for a specific network interface,
        subnet, or VPC. Flow log data for a monitored network interface is recorded as flow log records, which are log
        events consisting of fields that describe the traffic flow. For more information, see Flow log records in the
        Amazon VPC User Guide. When publishing to CloudWatch Logs, flow log records are published to a log group, and
        each network interface has a unique log stream in the log group. When publishing to Amazon S3, flow log records
        for all of the monitored network interfaces are published to a single log file object that is stored in the
        specified bucket. For more information, see VPC Flow Logs in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateFlowLogs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateFlowLogsRequest | ActionCreateFlowLogsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_flow_logs(
        self,
        body: ActionDeleteFlowLogsRequest | ActionDeleteFlowLogsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes one or more flow logs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteFlowLogs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteFlowLogsRequest | ActionDeleteFlowLogsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_flow_logs(
        self,
        body: ActionDescribeFlowLogsRequest | ActionDescribeFlowLogsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more flow logs. To view the published flow log records, you must view the log destination.
        For example, the CloudWatch Logs log group, the Amazon S3 bucket, or the Kinesis Data Firehose delivery stream.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeFlowLogs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeFlowLogsRequest | ActionDescribeFlowLogsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncFlowLogApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_flow_logs(
        self,
        body: ActionCreateFlowLogsRequest | ActionCreateFlowLogsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates one or more flow logs to capture information about IP traffic for a specific network interface,
        subnet, or VPC. Flow log data for a monitored network interface is recorded as flow log records, which are log
        events consisting of fields that describe the traffic flow. For more information, see Flow log records in the
        Amazon VPC User Guide. When publishing to CloudWatch Logs, flow log records are published to a log group, and
        each network interface has a unique log stream in the log group. When publishing to Amazon S3, flow log records
        for all of the monitored network interfaces are published to a single log file object that is stored in the
        specified bucket. For more information, see VPC Flow Logs in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateFlowLogs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateFlowLogsRequest | ActionCreateFlowLogsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_flow_logs(
        self,
        body: ActionDeleteFlowLogsRequest | ActionDeleteFlowLogsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes one or more flow logs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteFlowLogs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteFlowLogsRequest | ActionDeleteFlowLogsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_flow_logs(
        self,
        body: ActionDescribeFlowLogsRequest | ActionDescribeFlowLogsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more flow logs. To view the published flow log records, you must view the log destination.
        For example, the CloudWatch Logs log group, the Amazon S3 bucket, or the Kinesis Data Firehose delivery stream.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeFlowLogs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeFlowLogsRequest | ActionDescribeFlowLogsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
