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
from ..models.action_describe_fast_snapshot_restores_request import (
    ActionDescribeFastSnapshotRestoresRequest,
    ActionDescribeFastSnapshotRestoresRequestDict,
)
from ..models.action_disable_fast_snapshot_restores_request import (
    ActionDisableFastSnapshotRestoresRequest,
    ActionDisableFastSnapshotRestoresRequestDict,
)
from ..models.action_enable_fast_snapshot_restores_request import (
    ActionEnableFastSnapshotRestoresRequest,
    ActionEnableFastSnapshotRestoresRequestDict,
)
from ..server.server import Server


class FastSnapshotRestore:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FastSnapshotRestoreWithRawResponse(client, server, auth)

    def describe_fast_snapshot_restores(
        self,
        body: ActionDescribeFastSnapshotRestoresRequest | ActionDescribeFastSnapshotRestoresRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the state of fast snapshot restores for your snapshots.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_fast_snapshot_restores(body, request_options=request_options))

    def disable_fast_snapshot_restores(
        self,
        body: ActionDisableFastSnapshotRestoresRequest | ActionDisableFastSnapshotRestoresRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables fast snapshot restores for the specified snapshots in the specified Availability Zones.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_fast_snapshot_restores(body, request_options=request_options))

    def enable_fast_snapshot_restores(
        self,
        body: ActionEnableFastSnapshotRestoresRequest | ActionEnableFastSnapshotRestoresRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables fast snapshot restores for the specified snapshots in the specified Availability Zones. You get the
        full benefit of fast snapshot restores after they enter the enabled state. For more information, see Amazon EBS
        fast snapshot restore in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_fast_snapshot_restores(body, request_options=request_options))

    @property
    def with_raw_response(self) -> FastSnapshotRestoreWithRawResponse:
        return self._with_raw_response


class AsyncFastSnapshotRestore:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFastSnapshotRestoreWithRawResponse(client, server, auth)

    async def describe_fast_snapshot_restores(
        self,
        body: ActionDescribeFastSnapshotRestoresRequest | ActionDescribeFastSnapshotRestoresRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the state of fast snapshot restores for your snapshots.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_fast_snapshot_restores(body, request_options=request_options)
        )

    async def disable_fast_snapshot_restores(
        self,
        body: ActionDisableFastSnapshotRestoresRequest | ActionDisableFastSnapshotRestoresRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables fast snapshot restores for the specified snapshots in the specified Availability Zones.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_fast_snapshot_restores(body, request_options=request_options)
        )

    async def enable_fast_snapshot_restores(
        self,
        body: ActionEnableFastSnapshotRestoresRequest | ActionEnableFastSnapshotRestoresRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables fast snapshot restores for the specified snapshots in the specified Availability Zones. You get the
        full benefit of fast snapshot restores after they enter the enabled state. For more information, see Amazon EBS
        fast snapshot restore in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_fast_snapshot_restores(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncFastSnapshotRestoreWithRawResponse:
        return self._with_raw_response


class FastSnapshotRestoreWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_fast_snapshot_restores(
        self,
        body: ActionDescribeFastSnapshotRestoresRequest | ActionDescribeFastSnapshotRestoresRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the state of fast snapshot restores for your snapshots.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeFastSnapshotRestores"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeFastSnapshotRestoresRequest | ActionDescribeFastSnapshotRestoresRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disable_fast_snapshot_restores(
        self,
        body: ActionDisableFastSnapshotRestoresRequest | ActionDisableFastSnapshotRestoresRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables fast snapshot restores for the specified snapshots in the specified Availability Zones.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableFastSnapshotRestores"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableFastSnapshotRestoresRequest | ActionDisableFastSnapshotRestoresRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def enable_fast_snapshot_restores(
        self,
        body: ActionEnableFastSnapshotRestoresRequest | ActionEnableFastSnapshotRestoresRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables fast snapshot restores for the specified snapshots in the specified Availability Zones. You get the
        full benefit of fast snapshot restores after they enter the enabled state. For more information, see Amazon EBS
        fast snapshot restore in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableFastSnapshotRestores"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableFastSnapshotRestoresRequest | ActionEnableFastSnapshotRestoresRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncFastSnapshotRestoreWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_fast_snapshot_restores(
        self,
        body: ActionDescribeFastSnapshotRestoresRequest | ActionDescribeFastSnapshotRestoresRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the state of fast snapshot restores for your snapshots.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeFastSnapshotRestores"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeFastSnapshotRestoresRequest | ActionDescribeFastSnapshotRestoresRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disable_fast_snapshot_restores(
        self,
        body: ActionDisableFastSnapshotRestoresRequest | ActionDisableFastSnapshotRestoresRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables fast snapshot restores for the specified snapshots in the specified Availability Zones.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableFastSnapshotRestores"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableFastSnapshotRestoresRequest | ActionDisableFastSnapshotRestoresRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def enable_fast_snapshot_restores(
        self,
        body: ActionEnableFastSnapshotRestoresRequest | ActionEnableFastSnapshotRestoresRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables fast snapshot restores for the specified snapshots in the specified Availability Zones. You get the
        full benefit of fast snapshot restores after they enter the enabled state. For more information, see Amazon EBS
        fast snapshot restore in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableFastSnapshotRestores"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableFastSnapshotRestoresRequest | ActionEnableFastSnapshotRestoresRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
