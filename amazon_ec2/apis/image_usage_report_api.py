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
from ..models.action_create_image_usage_report_request import (
    ActionCreateImageUsageReportRequest,
    ActionCreateImageUsageReportRequestDict,
)
from ..models.action_delete_image_usage_report_request import (
    ActionDeleteImageUsageReportRequest,
    ActionDeleteImageUsageReportRequestDict,
)
from ..models.action_describe_image_usage_reports_request import (
    ActionDescribeImageUsageReportsRequest,
    ActionDescribeImageUsageReportsRequestDict,
)
from ..server.server import Server


class ImageUsageReportApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ImageUsageReportApiWithRawResponse(client, server, auth)

    def create_image_usage_report(
        self,
        body: ActionCreateImageUsageReportRequest | ActionCreateImageUsageReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a report that shows how your image is used across other Amazon Web Services accounts. The report
        provides visibility into which accounts are using the specified image, and how many resources (EC2 instances or
        launch templates) are referencing it. For more information, see View your AMI usage in the Amazon EC2 User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_image_usage_report(body, request_options=request_options))

    def delete_image_usage_report(
        self,
        body: ActionDeleteImageUsageReportRequest | ActionDeleteImageUsageReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified image usage report. For more information, see View your AMI usage in the Amazon EC2
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_image_usage_report(body, request_options=request_options))

    def describe_image_usage_reports(
        self,
        body: ActionDescribeImageUsageReportsRequest | ActionDescribeImageUsageReportsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the configuration and status of image usage reports, filtered by report IDs or image IDs. For more
        information, see View your AMI usage in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_image_usage_reports(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ImageUsageReportApiWithRawResponse:
        return self._with_raw_response


class AsyncImageUsageReportApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncImageUsageReportApiWithRawResponse(client, server, auth)

    async def create_image_usage_report(
        self,
        body: ActionCreateImageUsageReportRequest | ActionCreateImageUsageReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a report that shows how your image is used across other Amazon Web Services accounts. The report
        provides visibility into which accounts are using the specified image, and how many resources (EC2 instances or
        launch templates) are referencing it. For more information, see View your AMI usage in the Amazon EC2 User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_image_usage_report(body, request_options=request_options))

    async def delete_image_usage_report(
        self,
        body: ActionDeleteImageUsageReportRequest | ActionDeleteImageUsageReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified image usage report. For more information, see View your AMI usage in the Amazon EC2
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_image_usage_report(body, request_options=request_options))

    async def describe_image_usage_reports(
        self,
        body: ActionDescribeImageUsageReportsRequest | ActionDescribeImageUsageReportsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the configuration and status of image usage reports, filtered by report IDs or image IDs. For more
        information, see View your AMI usage in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_image_usage_reports(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncImageUsageReportApiWithRawResponse:
        return self._with_raw_response


class ImageUsageReportApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_image_usage_report(
        self,
        body: ActionCreateImageUsageReportRequest | ActionCreateImageUsageReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a report that shows how your image is used across other Amazon Web Services accounts. The report
        provides visibility into which accounts are using the specified image, and how many resources (EC2 instances or
        launch templates) are referencing it. For more information, see View your AMI usage in the Amazon EC2 User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateImageUsageReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateImageUsageReportRequest | ActionCreateImageUsageReportRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_image_usage_report(
        self,
        body: ActionDeleteImageUsageReportRequest | ActionDeleteImageUsageReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified image usage report. For more information, see View your AMI usage in the Amazon EC2
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteImageUsageReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteImageUsageReportRequest | ActionDeleteImageUsageReportRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_image_usage_reports(
        self,
        body: ActionDescribeImageUsageReportsRequest | ActionDescribeImageUsageReportsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the configuration and status of image usage reports, filtered by report IDs or image IDs. For more
        information, see View your AMI usage in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeImageUsageReports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeImageUsageReportsRequest | ActionDescribeImageUsageReportsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncImageUsageReportApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_image_usage_report(
        self,
        body: ActionCreateImageUsageReportRequest | ActionCreateImageUsageReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a report that shows how your image is used across other Amazon Web Services accounts. The report
        provides visibility into which accounts are using the specified image, and how many resources (EC2 instances or
        launch templates) are referencing it. For more information, see View your AMI usage in the Amazon EC2 User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateImageUsageReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateImageUsageReportRequest | ActionCreateImageUsageReportRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_image_usage_report(
        self,
        body: ActionDeleteImageUsageReportRequest | ActionDeleteImageUsageReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified image usage report. For more information, see View your AMI usage in the Amazon EC2
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteImageUsageReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteImageUsageReportRequest | ActionDeleteImageUsageReportRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_image_usage_reports(
        self,
        body: ActionDescribeImageUsageReportsRequest | ActionDescribeImageUsageReportsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the configuration and status of image usage reports, filtered by report IDs or image IDs. For more
        information, see View your AMI usage in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeImageUsageReports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeImageUsageReportsRequest | ActionDescribeImageUsageReportsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
