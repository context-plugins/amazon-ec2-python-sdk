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
from ..models.action_create_verified_access_group_request import (
    ActionCreateVerifiedAccessGroupRequest,
    ActionCreateVerifiedAccessGroupRequestDict,
)
from ..models.action_delete_verified_access_group_request import (
    ActionDeleteVerifiedAccessGroupRequest,
    ActionDeleteVerifiedAccessGroupRequestDict,
)
from ..models.action_describe_verified_access_groups_request import (
    ActionDescribeVerifiedAccessGroupsRequest,
    ActionDescribeVerifiedAccessGroupsRequestDict,
)
from ..models.action_modify_verified_access_group_request import (
    ActionModifyVerifiedAccessGroupRequest,
    ActionModifyVerifiedAccessGroupRequestDict,
)
from ..server.server import Server


class VerifiedAccessGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VerifiedAccessGroupApiWithRawResponse(client, server, auth)

    def create_verified_access_group(
        self,
        body: ActionCreateVerifiedAccessGroupRequest | ActionCreateVerifiedAccessGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """An Amazon Web Services Verified Access group is a collection of Amazon Web Services Verified Access endpoints
        who's associated applications have similar security requirements. Each instance within a Verified Access group
        shares an Verified Access policy. For example, you can group all Verified Access instances associated with
        "sales" applications together and use one common Verified Access policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_verified_access_group(body, request_options=request_options))

    def delete_verified_access_group(
        self,
        body: ActionDeleteVerifiedAccessGroupRequest | ActionDeleteVerifiedAccessGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an Amazon Web Services Verified Access group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_verified_access_group(body, request_options=request_options))

    def describe_verified_access_groups(
        self,
        body: ActionDescribeVerifiedAccessGroupsRequest | ActionDescribeVerifiedAccessGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Verified Access groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_verified_access_groups(body, request_options=request_options))

    def modify_verified_access_group(
        self,
        body: ActionModifyVerifiedAccessGroupRequest | ActionModifyVerifiedAccessGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified Amazon Web Services Verified Access group configuration.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_verified_access_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VerifiedAccessGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncVerifiedAccessGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVerifiedAccessGroupApiWithRawResponse(client, server, auth)

    async def create_verified_access_group(
        self,
        body: ActionCreateVerifiedAccessGroupRequest | ActionCreateVerifiedAccessGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """An Amazon Web Services Verified Access group is a collection of Amazon Web Services Verified Access endpoints
        who's associated applications have similar security requirements. Each instance within a Verified Access group
        shares an Verified Access policy. For example, you can group all Verified Access instances associated with
        "sales" applications together and use one common Verified Access policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_verified_access_group(body, request_options=request_options))

    async def delete_verified_access_group(
        self,
        body: ActionDeleteVerifiedAccessGroupRequest | ActionDeleteVerifiedAccessGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an Amazon Web Services Verified Access group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_verified_access_group(body, request_options=request_options))

    async def describe_verified_access_groups(
        self,
        body: ActionDescribeVerifiedAccessGroupsRequest | ActionDescribeVerifiedAccessGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Verified Access groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_verified_access_groups(body, request_options=request_options)
        )

    async def modify_verified_access_group(
        self,
        body: ActionModifyVerifiedAccessGroupRequest | ActionModifyVerifiedAccessGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified Amazon Web Services Verified Access group configuration.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_verified_access_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncVerifiedAccessGroupApiWithRawResponse:
        return self._with_raw_response


class VerifiedAccessGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_verified_access_group(
        self,
        body: ActionCreateVerifiedAccessGroupRequest | ActionCreateVerifiedAccessGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """An Amazon Web Services Verified Access group is a collection of Amazon Web Services Verified Access endpoints
        who's associated applications have similar security requirements. Each instance within a Verified Access group
        shares an Verified Access policy. For example, you can group all Verified Access instances associated with
        "sales" applications together and use one common Verified Access policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVerifiedAccessGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVerifiedAccessGroupRequest | ActionCreateVerifiedAccessGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_verified_access_group(
        self,
        body: ActionDeleteVerifiedAccessGroupRequest | ActionDeleteVerifiedAccessGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete an Amazon Web Services Verified Access group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVerifiedAccessGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVerifiedAccessGroupRequest | ActionDeleteVerifiedAccessGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_verified_access_groups(
        self,
        body: ActionDescribeVerifiedAccessGroupsRequest | ActionDescribeVerifiedAccessGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified Verified Access groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVerifiedAccessGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVerifiedAccessGroupsRequest | ActionDescribeVerifiedAccessGroupsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_verified_access_group(
        self,
        body: ActionModifyVerifiedAccessGroupRequest | ActionModifyVerifiedAccessGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified Amazon Web Services Verified Access group configuration.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVerifiedAccessGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyVerifiedAccessGroupRequest | ActionModifyVerifiedAccessGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVerifiedAccessGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_verified_access_group(
        self,
        body: ActionCreateVerifiedAccessGroupRequest | ActionCreateVerifiedAccessGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """An Amazon Web Services Verified Access group is a collection of Amazon Web Services Verified Access endpoints
        who's associated applications have similar security requirements. Each instance within a Verified Access group
        shares an Verified Access policy. For example, you can group all Verified Access instances associated with
        "sales" applications together and use one common Verified Access policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVerifiedAccessGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVerifiedAccessGroupRequest | ActionCreateVerifiedAccessGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_verified_access_group(
        self,
        body: ActionDeleteVerifiedAccessGroupRequest | ActionDeleteVerifiedAccessGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete an Amazon Web Services Verified Access group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVerifiedAccessGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVerifiedAccessGroupRequest | ActionDeleteVerifiedAccessGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_verified_access_groups(
        self,
        body: ActionDescribeVerifiedAccessGroupsRequest | ActionDescribeVerifiedAccessGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified Verified Access groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVerifiedAccessGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVerifiedAccessGroupsRequest | ActionDescribeVerifiedAccessGroupsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_verified_access_group(
        self,
        body: ActionModifyVerifiedAccessGroupRequest | ActionModifyVerifiedAccessGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified Amazon Web Services Verified Access group configuration.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVerifiedAccessGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyVerifiedAccessGroupRequest | ActionModifyVerifiedAccessGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
