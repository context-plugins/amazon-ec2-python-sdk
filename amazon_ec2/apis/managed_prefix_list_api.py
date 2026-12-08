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
from ..models.action_create_managed_prefix_list_request import (
    ActionCreateManagedPrefixListRequest,
    ActionCreateManagedPrefixListRequestDict,
)
from ..models.action_delete_managed_prefix_list_request import (
    ActionDeleteManagedPrefixListRequest,
    ActionDeleteManagedPrefixListRequestDict,
)
from ..models.action_describe_managed_prefix_lists_request import (
    ActionDescribeManagedPrefixListsRequest,
    ActionDescribeManagedPrefixListsRequestDict,
)
from ..models.action_modify_managed_prefix_list_request import (
    ActionModifyManagedPrefixListRequest,
    ActionModifyManagedPrefixListRequestDict,
)
from ..server.server import Server


class ManagedPrefixListApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ManagedPrefixListApiWithRawResponse(client, server, auth)

    def create_managed_prefix_list(
        self,
        body: ActionCreateManagedPrefixListRequest | ActionCreateManagedPrefixListRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a managed prefix list. You can specify entries for the prefix list. Each entry consists of a CIDR
        block and an optional description.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_managed_prefix_list(body, request_options=request_options))

    def delete_managed_prefix_list(
        self,
        body: ActionDeleteManagedPrefixListRequest | ActionDeleteManagedPrefixListRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified managed prefix list. You must first remove all references to the prefix list in your
        resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_managed_prefix_list(body, request_options=request_options))

    def describe_managed_prefix_lists(
        self,
        body: ActionDescribeManagedPrefixListsRequest | ActionDescribeManagedPrefixListsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your managed prefix lists and any Amazon Web Services-managed prefix lists.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_managed_prefix_lists(body, request_options=request_options))

    def modify_managed_prefix_list(
        self,
        body: ActionModifyManagedPrefixListRequest | ActionModifyManagedPrefixListRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified managed prefix list. Adding or removing entries in a prefix list creates a new version
        of the prefix list. Changing the name of the prefix list does not affect the version. If you specify a current
        version number that does not match the true current version number, the request fails.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_managed_prefix_list(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ManagedPrefixListApiWithRawResponse:
        return self._with_raw_response


class AsyncManagedPrefixListApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncManagedPrefixListApiWithRawResponse(client, server, auth)

    async def create_managed_prefix_list(
        self,
        body: ActionCreateManagedPrefixListRequest | ActionCreateManagedPrefixListRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a managed prefix list. You can specify entries for the prefix list. Each entry consists of a CIDR
        block and an optional description.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_managed_prefix_list(body, request_options=request_options))

    async def delete_managed_prefix_list(
        self,
        body: ActionDeleteManagedPrefixListRequest | ActionDeleteManagedPrefixListRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified managed prefix list. You must first remove all references to the prefix list in your
        resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_managed_prefix_list(body, request_options=request_options))

    async def describe_managed_prefix_lists(
        self,
        body: ActionDescribeManagedPrefixListsRequest | ActionDescribeManagedPrefixListsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your managed prefix lists and any Amazon Web Services-managed prefix lists.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_managed_prefix_lists(body, request_options=request_options)
        )

    async def modify_managed_prefix_list(
        self,
        body: ActionModifyManagedPrefixListRequest | ActionModifyManagedPrefixListRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified managed prefix list. Adding or removing entries in a prefix list creates a new version
        of the prefix list. Changing the name of the prefix list does not affect the version. If you specify a current
        version number that does not match the true current version number, the request fails.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_managed_prefix_list(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncManagedPrefixListApiWithRawResponse:
        return self._with_raw_response


class ManagedPrefixListApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_managed_prefix_list(
        self,
        body: ActionCreateManagedPrefixListRequest | ActionCreateManagedPrefixListRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a managed prefix list. You can specify entries for the prefix list. Each entry consists of a CIDR
        block and an optional description.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateManagedPrefixList"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateManagedPrefixListRequest | ActionCreateManagedPrefixListRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_managed_prefix_list(
        self,
        body: ActionDeleteManagedPrefixListRequest | ActionDeleteManagedPrefixListRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified managed prefix list. You must first remove all references to the prefix list in your
        resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteManagedPrefixList"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteManagedPrefixListRequest | ActionDeleteManagedPrefixListRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_managed_prefix_lists(
        self,
        body: ActionDescribeManagedPrefixListsRequest | ActionDescribeManagedPrefixListsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your managed prefix lists and any Amazon Web Services-managed prefix lists.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeManagedPrefixLists"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeManagedPrefixListsRequest | ActionDescribeManagedPrefixListsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_managed_prefix_list(
        self,
        body: ActionModifyManagedPrefixListRequest | ActionModifyManagedPrefixListRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified managed prefix list. Adding or removing entries in a prefix list creates a new version
        of the prefix list. Changing the name of the prefix list does not affect the version. If you specify a current
        version number that does not match the true current version number, the request fails.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyManagedPrefixList"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyManagedPrefixListRequest | ActionModifyManagedPrefixListRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncManagedPrefixListApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_managed_prefix_list(
        self,
        body: ActionCreateManagedPrefixListRequest | ActionCreateManagedPrefixListRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a managed prefix list. You can specify entries for the prefix list. Each entry consists of a CIDR
        block and an optional description.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateManagedPrefixList"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateManagedPrefixListRequest | ActionCreateManagedPrefixListRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_managed_prefix_list(
        self,
        body: ActionDeleteManagedPrefixListRequest | ActionDeleteManagedPrefixListRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified managed prefix list. You must first remove all references to the prefix list in your
        resources.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteManagedPrefixList"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteManagedPrefixListRequest | ActionDeleteManagedPrefixListRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_managed_prefix_lists(
        self,
        body: ActionDescribeManagedPrefixListsRequest | ActionDescribeManagedPrefixListsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your managed prefix lists and any Amazon Web Services-managed prefix lists.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeManagedPrefixLists"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeManagedPrefixListsRequest | ActionDescribeManagedPrefixListsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_managed_prefix_list(
        self,
        body: ActionModifyManagedPrefixListRequest | ActionModifyManagedPrefixListRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified managed prefix list. Adding or removing entries in a prefix list creates a new version
        of the prefix list. Changing the name of the prefix list does not affect the version. If you specify a current
        version number that does not match the true current version number, the request fails.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyManagedPrefixList"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyManagedPrefixListRequest | ActionModifyManagedPrefixListRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
