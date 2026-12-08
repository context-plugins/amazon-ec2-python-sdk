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
from ..models.action_describe_snapshot_attribute_request import (
    ActionDescribeSnapshotAttributeRequest,
    ActionDescribeSnapshotAttributeRequestDict,
)
from ..models.action_modify_snapshot_attribute_request import (
    ActionModifySnapshotAttributeRequest,
    ActionModifySnapshotAttributeRequestDict,
)
from ..models.action_reset_snapshot_attribute_request import (
    ActionResetSnapshotAttributeRequest,
    ActionResetSnapshotAttributeRequestDict,
)
from ..server.server import Server


class SnapshotAttribute:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SnapshotAttributeWithRawResponse(client, server, auth)

    def describe_snapshot_attribute(
        self,
        body: ActionDescribeSnapshotAttributeRequest | ActionDescribeSnapshotAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified attribute of the specified snapshot. You can specify only one attribute at a time.
        For more information about EBS snapshots, see Amazon EBS snapshots in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_snapshot_attribute(body, request_options=request_options))

    def modify_snapshot_attribute(
        self,
        body: ActionModifySnapshotAttributeRequest | ActionModifySnapshotAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or removes permission settings for the specified snapshot. You may add or remove specified Amazon Web
        Services account IDs from a snapshot's list of create volume permissions, but you cannot do both in a single
        operation. If you need to both add and remove account IDs for a snapshot, you must use multiple operations. You
        can make up to 500 modifications to a snapshot in a single operation. Encrypted snapshots and snapshots with
        Amazon Web Services Marketplace product codes cannot be made public. Snapshots encrypted with your default KMS
        key cannot be shared with other accounts. For more information about modifying snapshot permissions, see Share a
        snapshot in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_snapshot_attribute(body, request_options=request_options))

    def reset_snapshot_attribute(
        self,
        body: ActionResetSnapshotAttributeRequest | ActionResetSnapshotAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Resets permission settings for the specified snapshot. For more information about modifying snapshot
        permissions, see Share a snapshot in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reset_snapshot_attribute(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SnapshotAttributeWithRawResponse:
        return self._with_raw_response


class AsyncSnapshotAttribute:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSnapshotAttributeWithRawResponse(client, server, auth)

    async def describe_snapshot_attribute(
        self,
        body: ActionDescribeSnapshotAttributeRequest | ActionDescribeSnapshotAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified attribute of the specified snapshot. You can specify only one attribute at a time.
        For more information about EBS snapshots, see Amazon EBS snapshots in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_snapshot_attribute(body, request_options=request_options))

    async def modify_snapshot_attribute(
        self,
        body: ActionModifySnapshotAttributeRequest | ActionModifySnapshotAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or removes permission settings for the specified snapshot. You may add or remove specified Amazon Web
        Services account IDs from a snapshot's list of create volume permissions, but you cannot do both in a single
        operation. If you need to both add and remove account IDs for a snapshot, you must use multiple operations. You
        can make up to 500 modifications to a snapshot in a single operation. Encrypted snapshots and snapshots with
        Amazon Web Services Marketplace product codes cannot be made public. Snapshots encrypted with your default KMS
        key cannot be shared with other accounts. For more information about modifying snapshot permissions, see Share a
        snapshot in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_snapshot_attribute(body, request_options=request_options))

    async def reset_snapshot_attribute(
        self,
        body: ActionResetSnapshotAttributeRequest | ActionResetSnapshotAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Resets permission settings for the specified snapshot. For more information about modifying snapshot
        permissions, see Share a snapshot in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reset_snapshot_attribute(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSnapshotAttributeWithRawResponse:
        return self._with_raw_response


class SnapshotAttributeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_snapshot_attribute(
        self,
        body: ActionDescribeSnapshotAttributeRequest | ActionDescribeSnapshotAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified attribute of the specified snapshot. You can specify only one attribute at a time.
        For more information about EBS snapshots, see Amazon EBS snapshots in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSnapshotAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSnapshotAttributeRequest | ActionDescribeSnapshotAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_snapshot_attribute(
        self,
        body: ActionModifySnapshotAttributeRequest | ActionModifySnapshotAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Adds or removes permission settings for the specified snapshot. You may add or remove specified Amazon Web
        Services account IDs from a snapshot's list of create volume permissions, but you cannot do both in a single
        operation. If you need to both add and remove account IDs for a snapshot, you must use multiple operations. You
        can make up to 500 modifications to a snapshot in a single operation. Encrypted snapshots and snapshots with
        Amazon Web Services Marketplace product codes cannot be made public. Snapshots encrypted with your default KMS
        key cannot be shared with other accounts. For more information about modifying snapshot permissions, see Share a
        snapshot in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifySnapshotAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifySnapshotAttributeRequest | ActionModifySnapshotAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reset_snapshot_attribute(
        self,
        body: ActionResetSnapshotAttributeRequest | ActionResetSnapshotAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Resets permission settings for the specified snapshot. For more information about modifying snapshot
        permissions, see Share a snapshot in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetSnapshotAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetSnapshotAttributeRequest | ActionResetSnapshotAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncSnapshotAttributeWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_snapshot_attribute(
        self,
        body: ActionDescribeSnapshotAttributeRequest | ActionDescribeSnapshotAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified attribute of the specified snapshot. You can specify only one attribute at a time.
        For more information about EBS snapshots, see Amazon EBS snapshots in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSnapshotAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSnapshotAttributeRequest | ActionDescribeSnapshotAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_snapshot_attribute(
        self,
        body: ActionModifySnapshotAttributeRequest | ActionModifySnapshotAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Adds or removes permission settings for the specified snapshot. You may add or remove specified Amazon Web
        Services account IDs from a snapshot's list of create volume permissions, but you cannot do both in a single
        operation. If you need to both add and remove account IDs for a snapshot, you must use multiple operations. You
        can make up to 500 modifications to a snapshot in a single operation. Encrypted snapshots and snapshots with
        Amazon Web Services Marketplace product codes cannot be made public. Snapshots encrypted with your default KMS
        key cannot be shared with other accounts. For more information about modifying snapshot permissions, see Share a
        snapshot in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifySnapshotAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifySnapshotAttributeRequest | ActionModifySnapshotAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reset_snapshot_attribute(
        self,
        body: ActionResetSnapshotAttributeRequest | ActionResetSnapshotAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Resets permission settings for the specified snapshot. For more information about modifying snapshot
        permissions, see Share a snapshot in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetSnapshotAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetSnapshotAttributeRequest | ActionResetSnapshotAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
