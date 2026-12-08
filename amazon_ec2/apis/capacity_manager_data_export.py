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
from ..models.action_create_capacity_manager_data_export_request import (
    ActionCreateCapacityManagerDataExportRequest,
    ActionCreateCapacityManagerDataExportRequestDict,
)
from ..models.action_delete_capacity_manager_data_export_request import (
    ActionDeleteCapacityManagerDataExportRequest,
    ActionDeleteCapacityManagerDataExportRequestDict,
)
from ..models.action_describe_capacity_manager_data_exports_request import (
    ActionDescribeCapacityManagerDataExportsRequest,
    ActionDescribeCapacityManagerDataExportsRequestDict,
)
from ..server.server import Server


class CapacityManagerDataExport:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CapacityManagerDataExportWithRawResponse(client, server, auth)

    def create_capacity_manager_data_export(
        self,
        body: ActionCreateCapacityManagerDataExportRequest | ActionCreateCapacityManagerDataExportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new data export configuration for EC2 Capacity Manager. This allows you to automatically export
        capacity usage data to an S3 bucket on a scheduled basis. The exported data includes metrics for On-Demand,
        Spot, and Capacity Reservations usage across your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_capacity_manager_data_export(body, request_options=request_options)
        )

    def delete_capacity_manager_data_export(
        self,
        body: ActionDeleteCapacityManagerDataExportRequest | ActionDeleteCapacityManagerDataExportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing Capacity Manager data export configuration. This stops future scheduled exports but does
        not delete previously exported files from S3.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_capacity_manager_data_export(body, request_options=request_options)
        )

    def describe_capacity_manager_data_exports(
        self,
        body: ActionDescribeCapacityManagerDataExportsRequest | ActionDescribeCapacityManagerDataExportsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Capacity Manager data export configurations. Returns information about export settings,
        delivery status, and recent export activity.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_capacity_manager_data_exports(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CapacityManagerDataExportWithRawResponse:
        return self._with_raw_response


class AsyncCapacityManagerDataExport:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCapacityManagerDataExportWithRawResponse(client, server, auth)

    async def create_capacity_manager_data_export(
        self,
        body: ActionCreateCapacityManagerDataExportRequest | ActionCreateCapacityManagerDataExportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new data export configuration for EC2 Capacity Manager. This allows you to automatically export
        capacity usage data to an S3 bucket on a scheduled basis. The exported data includes metrics for On-Demand,
        Spot, and Capacity Reservations usage across your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_capacity_manager_data_export(body, request_options=request_options)
        )

    async def delete_capacity_manager_data_export(
        self,
        body: ActionDeleteCapacityManagerDataExportRequest | ActionDeleteCapacityManagerDataExportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing Capacity Manager data export configuration. This stops future scheduled exports but does
        not delete previously exported files from S3.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_capacity_manager_data_export(body, request_options=request_options)
        )

    async def describe_capacity_manager_data_exports(
        self,
        body: ActionDescribeCapacityManagerDataExportsRequest | ActionDescribeCapacityManagerDataExportsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Capacity Manager data export configurations. Returns information about export settings,
        delivery status, and recent export activity.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_capacity_manager_data_exports(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCapacityManagerDataExportWithRawResponse:
        return self._with_raw_response


class CapacityManagerDataExportWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_capacity_manager_data_export(
        self,
        body: ActionCreateCapacityManagerDataExportRequest | ActionCreateCapacityManagerDataExportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a new data export configuration for EC2 Capacity Manager. This allows you to automatically export
        capacity usage data to an S3 bucket on a scheduled basis. The exported data includes metrics for On-Demand,
        Spot, and Capacity Reservations usage across your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCapacityManagerDataExport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCapacityManagerDataExportRequest | ActionCreateCapacityManagerDataExportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_capacity_manager_data_export(
        self,
        body: ActionDeleteCapacityManagerDataExportRequest | ActionDeleteCapacityManagerDataExportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an existing Capacity Manager data export configuration. This stops future scheduled exports but does
        not delete previously exported files from S3.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCapacityManagerDataExport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteCapacityManagerDataExportRequest | ActionDeleteCapacityManagerDataExportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_capacity_manager_data_exports(
        self,
        body: ActionDescribeCapacityManagerDataExportsRequest | ActionDescribeCapacityManagerDataExportsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Capacity Manager data export configurations. Returns information about export settings,
        delivery status, and recent export activity.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCapacityManagerDataExports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeCapacityManagerDataExportsRequest
                        | ActionDescribeCapacityManagerDataExportsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncCapacityManagerDataExportWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_capacity_manager_data_export(
        self,
        body: ActionCreateCapacityManagerDataExportRequest | ActionCreateCapacityManagerDataExportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a new data export configuration for EC2 Capacity Manager. This allows you to automatically export
        capacity usage data to an S3 bucket on a scheduled basis. The exported data includes metrics for On-Demand,
        Spot, and Capacity Reservations usage across your organization.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateCapacityManagerDataExport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateCapacityManagerDataExportRequest | ActionCreateCapacityManagerDataExportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_capacity_manager_data_export(
        self,
        body: ActionDeleteCapacityManagerDataExportRequest | ActionDeleteCapacityManagerDataExportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an existing Capacity Manager data export configuration. This stops future scheduled exports but does
        not delete previously exported files from S3.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteCapacityManagerDataExport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteCapacityManagerDataExportRequest | ActionDeleteCapacityManagerDataExportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_capacity_manager_data_exports(
        self,
        body: ActionDescribeCapacityManagerDataExportsRequest | ActionDescribeCapacityManagerDataExportsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Capacity Manager data export configurations. Returns information about export settings,
        delivery status, and recent export activity.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCapacityManagerDataExports"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeCapacityManagerDataExportsRequest
                        | ActionDescribeCapacityManagerDataExportsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
