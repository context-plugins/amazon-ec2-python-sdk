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
from ..models.action_create_verified_access_instance_request import (
    ActionCreateVerifiedAccessInstanceRequest,
    ActionCreateVerifiedAccessInstanceRequestDict,
)
from ..models.action_delete_verified_access_instance_request import (
    ActionDeleteVerifiedAccessInstanceRequest,
    ActionDeleteVerifiedAccessInstanceRequestDict,
)
from ..models.action_describe_verified_access_instances_request import (
    ActionDescribeVerifiedAccessInstancesRequest,
    ActionDescribeVerifiedAccessInstancesRequestDict,
)
from ..models.action_modify_verified_access_instance_request import (
    ActionModifyVerifiedAccessInstanceRequest,
    ActionModifyVerifiedAccessInstanceRequestDict,
)
from ..server.server import Server


class VerifiedAccessInstanceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VerifiedAccessInstanceApiWithRawResponse(client, server, auth)

    def create_verified_access_instance(
        self,
        body: ActionCreateVerifiedAccessInstanceRequest | ActionCreateVerifiedAccessInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """An Amazon Web Services Verified Access instance is a regional entity that evaluates application requests and
        grants access only when your security requirements are met.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_verified_access_instance(body, request_options=request_options))

    def delete_verified_access_instance(
        self,
        body: ActionDeleteVerifiedAccessInstanceRequest | ActionDeleteVerifiedAccessInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an Amazon Web Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_verified_access_instance(body, request_options=request_options))

    def describe_verified_access_instances(
        self,
        body: ActionDescribeVerifiedAccessInstancesRequest | ActionDescribeVerifiedAccessInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Amazon Web Services Verified Access instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_verified_access_instances(body, request_options=request_options))

    def modify_verified_access_instance(
        self,
        body: ActionModifyVerifiedAccessInstanceRequest | ActionModifyVerifiedAccessInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the configuration of the specified Amazon Web Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_verified_access_instance(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VerifiedAccessInstanceApiWithRawResponse:
        return self._with_raw_response


class AsyncVerifiedAccessInstanceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVerifiedAccessInstanceApiWithRawResponse(client, server, auth)

    async def create_verified_access_instance(
        self,
        body: ActionCreateVerifiedAccessInstanceRequest | ActionCreateVerifiedAccessInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """An Amazon Web Services Verified Access instance is a regional entity that evaluates application requests and
        grants access only when your security requirements are met.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_verified_access_instance(body, request_options=request_options)
        )

    async def delete_verified_access_instance(
        self,
        body: ActionDeleteVerifiedAccessInstanceRequest | ActionDeleteVerifiedAccessInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an Amazon Web Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_verified_access_instance(body, request_options=request_options)
        )

    async def describe_verified_access_instances(
        self,
        body: ActionDescribeVerifiedAccessInstancesRequest | ActionDescribeVerifiedAccessInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Amazon Web Services Verified Access instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_verified_access_instances(body, request_options=request_options)
        )

    async def modify_verified_access_instance(
        self,
        body: ActionModifyVerifiedAccessInstanceRequest | ActionModifyVerifiedAccessInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the configuration of the specified Amazon Web Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_verified_access_instance(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVerifiedAccessInstanceApiWithRawResponse:
        return self._with_raw_response


class VerifiedAccessInstanceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_verified_access_instance(
        self,
        body: ActionCreateVerifiedAccessInstanceRequest | ActionCreateVerifiedAccessInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """An Amazon Web Services Verified Access instance is a regional entity that evaluates application requests and
        grants access only when your security requirements are met.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVerifiedAccessInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVerifiedAccessInstanceRequest | ActionCreateVerifiedAccessInstanceRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_verified_access_instance(
        self,
        body: ActionDeleteVerifiedAccessInstanceRequest | ActionDeleteVerifiedAccessInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete an Amazon Web Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVerifiedAccessInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVerifiedAccessInstanceRequest | ActionDeleteVerifiedAccessInstanceRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_verified_access_instances(
        self,
        body: ActionDescribeVerifiedAccessInstancesRequest | ActionDescribeVerifiedAccessInstancesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified Amazon Web Services Verified Access instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVerifiedAccessInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVerifiedAccessInstancesRequest | ActionDescribeVerifiedAccessInstancesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_verified_access_instance(
        self,
        body: ActionModifyVerifiedAccessInstanceRequest | ActionModifyVerifiedAccessInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the configuration of the specified Amazon Web Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVerifiedAccessInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyVerifiedAccessInstanceRequest | ActionModifyVerifiedAccessInstanceRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVerifiedAccessInstanceApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_verified_access_instance(
        self,
        body: ActionCreateVerifiedAccessInstanceRequest | ActionCreateVerifiedAccessInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """An Amazon Web Services Verified Access instance is a regional entity that evaluates application requests and
        grants access only when your security requirements are met.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVerifiedAccessInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVerifiedAccessInstanceRequest | ActionCreateVerifiedAccessInstanceRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_verified_access_instance(
        self,
        body: ActionDeleteVerifiedAccessInstanceRequest | ActionDeleteVerifiedAccessInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete an Amazon Web Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVerifiedAccessInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVerifiedAccessInstanceRequest | ActionDeleteVerifiedAccessInstanceRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_verified_access_instances(
        self,
        body: ActionDescribeVerifiedAccessInstancesRequest | ActionDescribeVerifiedAccessInstancesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified Amazon Web Services Verified Access instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVerifiedAccessInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVerifiedAccessInstancesRequest | ActionDescribeVerifiedAccessInstancesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_verified_access_instance(
        self,
        body: ActionModifyVerifiedAccessInstanceRequest | ActionModifyVerifiedAccessInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the configuration of the specified Amazon Web Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVerifiedAccessInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyVerifiedAccessInstanceRequest | ActionModifyVerifiedAccessInstanceRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
