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
from ..models.action_cancel_declarative_policies_report_request import (
    ActionCancelDeclarativePoliciesReportRequest,
    ActionCancelDeclarativePoliciesReportRequestDict,
)
from ..models.action_describe_declarative_policies_reports_request import (
    ActionDescribeDeclarativePoliciesReportsRequest,
    ActionDescribeDeclarativePoliciesReportsRequestDict,
)
from ..models.action_start_declarative_policies_report_request import (
    ActionStartDeclarativePoliciesReportRequest,
    ActionStartDeclarativePoliciesReportRequestDict,
)
from ..server.server import Server


class DeclarativePoliciesReportApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeclarativePoliciesReportApiWithRawResponse(client, server, auth)

    def cancel_declarative_policies_report(
        self,
        body: ActionCancelDeclarativePoliciesReportRequest | ActionCancelDeclarativePoliciesReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the generation of an account status report. You can only cancel a report while it has the running
        status. Reports with other statuses (complete, cancelled, or error) can't be canceled. For more information, see
        Generating the account status report for declarative policies in the Amazon Web Services Organizations User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_declarative_policies_report(body, request_options=request_options))

    def describe_declarative_policies_reports(
        self,
        body: ActionDescribeDeclarativePoliciesReportsRequest | ActionDescribeDeclarativePoliciesReportsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the metadata of an account status report, including the status of the report. To view the full
        report, download it from the Amazon S3 bucket where it was saved. Reports are accessible only when they have the
        complete status. Reports with other statuses (running, cancelled, or error) are not available in the S3 bucket.
        For more information about downloading objects from an S3 bucket, see Downloading objects in the Amazon Simple
        Storage Service User Guide. For more information, see Generating the account status report for declarative
        policies in the Amazon Web Services Organizations User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_declarative_policies_reports(body, request_options=request_options)
        )

    def start_declarative_policies_report(
        self,
        body: ActionStartDeclarativePoliciesReportRequest | ActionStartDeclarativePoliciesReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Generates an account status report. The report is generated asynchronously, and can take several hours to
        complete. The report provides the current status of all attributes supported by declarative policies for the
        accounts within the specified scope. The scope is determined by the specified TargetId, which can represent an
        individual account, or all the accounts that fall under the specified organizational unit (OU) or root (the
        entire Amazon Web Services Organization). The report is saved to your specified S3 bucket, using the following
        path structure (with the capitalized placeholders representing your specific values):
        s3://AMZN-S3-DEMO-BUCKET/YOUR-OPTIONAL-S3-PREFIX/ec2_TARGETID_REPORTID_YYYYMMDDTHHMMZ.csv Prerequisites for
        generating a report The StartDeclarativePoliciesReport API can only be called by the management account or
        delegated administrators for the organization. An S3 bucket must be available before generating the report (you
        can create a new one or use an existing one), it must be in the same Region where the report generation request
        is made, and it must have an appropriate bucket policy. For a sample S3 policy, see Sample Amazon S3 policy
        under Examples. Truste

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_declarative_policies_report(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DeclarativePoliciesReportApiWithRawResponse:
        return self._with_raw_response


class AsyncDeclarativePoliciesReportApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeclarativePoliciesReportApiWithRawResponse(client, server, auth)

    async def cancel_declarative_policies_report(
        self,
        body: ActionCancelDeclarativePoliciesReportRequest | ActionCancelDeclarativePoliciesReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the generation of an account status report. You can only cancel a report while it has the running
        status. Reports with other statuses (complete, cancelled, or error) can't be canceled. For more information, see
        Generating the account status report for declarative policies in the Amazon Web Services Organizations User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_declarative_policies_report(body, request_options=request_options)
        )

    async def describe_declarative_policies_reports(
        self,
        body: ActionDescribeDeclarativePoliciesReportsRequest | ActionDescribeDeclarativePoliciesReportsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the metadata of an account status report, including the status of the report. To view the full
        report, download it from the Amazon S3 bucket where it was saved. Reports are accessible only when they have the
        complete status. Reports with other statuses (running, cancelled, or error) are not available in the S3 bucket.
        For more information about downloading objects from an S3 bucket, see Downloading objects in the Amazon Simple
        Storage Service User Guide. For more information, see Generating the account status report for declarative
        policies in the Amazon Web Services Organizations User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_declarative_policies_reports(body, request_options=request_options)
        )

    async def start_declarative_policies_report(
        self,
        body: ActionStartDeclarativePoliciesReportRequest | ActionStartDeclarativePoliciesReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Generates an account status report. The report is generated asynchronously, and can take several hours to
        complete. The report provides the current status of all attributes supported by declarative policies for the
        accounts within the specified scope. The scope is determined by the specified TargetId, which can represent an
        individual account, or all the accounts that fall under the specified organizational unit (OU) or root (the
        entire Amazon Web Services Organization). The report is saved to your specified S3 bucket, using the following
        path structure (with the capitalized placeholders representing your specific values):
        s3://AMZN-S3-DEMO-BUCKET/YOUR-OPTIONAL-S3-PREFIX/ec2_TARGETID_REPORTID_YYYYMMDDTHHMMZ.csv Prerequisites for
        generating a report The StartDeclarativePoliciesReport API can only be called by the management account or
        delegated administrators for the organization. An S3 bucket must be available before generating the report (you
        can create a new one or use an existing one), it must be in the same Region where the report generation request
        is made, and it must have an appropriate bucket policy. For a sample S3 policy, see Sample Amazon S3 policy
        under Examples. Truste

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_declarative_policies_report(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDeclarativePoliciesReportApiWithRawResponse:
        return self._with_raw_response


class DeclarativePoliciesReportApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_declarative_policies_report(
        self,
        body: ActionCancelDeclarativePoliciesReportRequest | ActionCancelDeclarativePoliciesReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Cancels the generation of an account status report. You can only cancel a report while it has the running
        status. Reports with other statuses (complete, cancelled, or error) can't be canceled. For more information, see
        Generating the account status report for declarative policies in the Amazon Web Services Organizations User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelDeclarativePoliciesReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCancelDeclarativePoliciesReportRequest | ActionCancelDeclarativePoliciesReportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_declarative_policies_reports(
        self,
        body: ActionDescribeDeclarativePoliciesReportsRequest | ActionDescribeDeclarativePoliciesReportsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the metadata of an account status report, including the status of the report. To view the full
        report, download it from the Amazon S3 bucket where it was saved. Reports are accessible only when they have the
        complete status. Reports with other statuses (running, cancelled, or error) are not available in the S3 bucket.
        For more information about downloading objects from an S3 bucket, see Downloading objects in the Amazon Simple
        Storage Service User Guide. For more information, see Generating the account status report for declarative
        policies in the Amazon Web Services Organizations User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDeclarativePoliciesReports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeDeclarativePoliciesReportsRequest
                        | ActionDescribeDeclarativePoliciesReportsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def start_declarative_policies_report(
        self,
        body: ActionStartDeclarativePoliciesReportRequest | ActionStartDeclarativePoliciesReportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Generates an account status report. The report is generated asynchronously, and can take several hours to
        complete. The report provides the current status of all attributes supported by declarative policies for the
        accounts within the specified scope. The scope is determined by the specified TargetId, which can represent an
        individual account, or all the accounts that fall under the specified organizational unit (OU) or root (the
        entire Amazon Web Services Organization). The report is saved to your specified S3 bucket, using the following
        path structure (with the capitalized placeholders representing your specific values):
        s3://AMZN-S3-DEMO-BUCKET/YOUR-OPTIONAL-S3-PREFIX/ec2_TARGETID_REPORTID_YYYYMMDDTHHMMZ.csv Prerequisites for
        generating a report The StartDeclarativePoliciesReport API can only be called by the management account or
        delegated administrators for the organization. An S3 bucket must be available before generating the report (you
        can create a new one or use an existing one), it must be in the same Region where the report generation request
        is made, and it must have an appropriate bucket policy. For a sample S3 policy, see Sample Amazon S3 policy
        under Examples. Truste

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartDeclarativePoliciesReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionStartDeclarativePoliciesReportRequest | ActionStartDeclarativePoliciesReportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncDeclarativePoliciesReportApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_declarative_policies_report(
        self,
        body: ActionCancelDeclarativePoliciesReportRequest | ActionCancelDeclarativePoliciesReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Cancels the generation of an account status report. You can only cancel a report while it has the running
        status. Reports with other statuses (complete, cancelled, or error) can't be canceled. For more information, see
        Generating the account status report for declarative policies in the Amazon Web Services Organizations User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CancelDeclarativePoliciesReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCancelDeclarativePoliciesReportRequest | ActionCancelDeclarativePoliciesReportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_declarative_policies_reports(
        self,
        body: ActionDescribeDeclarativePoliciesReportsRequest | ActionDescribeDeclarativePoliciesReportsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the metadata of an account status report, including the status of the report. To view the full
        report, download it from the Amazon S3 bucket where it was saved. Reports are accessible only when they have the
        complete status. Reports with other statuses (running, cancelled, or error) are not available in the S3 bucket.
        For more information about downloading objects from an S3 bucket, see Downloading objects in the Amazon Simple
        Storage Service User Guide. For more information, see Generating the account status report for declarative
        policies in the Amazon Web Services Organizations User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDeclarativePoliciesReports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeDeclarativePoliciesReportsRequest
                        | ActionDescribeDeclarativePoliciesReportsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def start_declarative_policies_report(
        self,
        body: ActionStartDeclarativePoliciesReportRequest | ActionStartDeclarativePoliciesReportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Generates an account status report. The report is generated asynchronously, and can take several hours to
        complete. The report provides the current status of all attributes supported by declarative policies for the
        accounts within the specified scope. The scope is determined by the specified TargetId, which can represent an
        individual account, or all the accounts that fall under the specified organizational unit (OU) or root (the
        entire Amazon Web Services Organization). The report is saved to your specified S3 bucket, using the following
        path structure (with the capitalized placeholders representing your specific values):
        s3://AMZN-S3-DEMO-BUCKET/YOUR-OPTIONAL-S3-PREFIX/ec2_TARGETID_REPORTID_YYYYMMDDTHHMMZ.csv Prerequisites for
        generating a report The StartDeclarativePoliciesReport API can only be called by the management account or
        delegated administrators for the organization. An S3 bucket must be available before generating the report (you
        can create a new one or use an existing one), it must be in the same Region where the report generation request
        is made, and it must have an appropriate bucket policy. For a sample S3 policy, see Sample Amazon S3 policy
        under Examples. Truste

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=StartDeclarativePoliciesReport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionStartDeclarativePoliciesReportRequest | ActionStartDeclarativePoliciesReportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
