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
from ..models.action_create_verified_access_endpoint_request import (
    ActionCreateVerifiedAccessEndpointRequest,
    ActionCreateVerifiedAccessEndpointRequestDict,
)
from ..models.action_delete_verified_access_endpoint_request import (
    ActionDeleteVerifiedAccessEndpointRequest,
    ActionDeleteVerifiedAccessEndpointRequestDict,
)
from ..models.action_describe_verified_access_endpoints_request import (
    ActionDescribeVerifiedAccessEndpointsRequest,
    ActionDescribeVerifiedAccessEndpointsRequestDict,
)
from ..models.action_modify_verified_access_endpoint_request import (
    ActionModifyVerifiedAccessEndpointRequest,
    ActionModifyVerifiedAccessEndpointRequestDict,
)
from ..server.server import Server


class VerifiedAccessEndpointApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VerifiedAccessEndpointApiWithRawResponse(client, server, auth)

    def create_verified_access_endpoint(
        self,
        body: ActionCreateVerifiedAccessEndpointRequest | ActionCreateVerifiedAccessEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """An Amazon Web Services Verified Access endpoint is where you define your application along with an optional
        endpoint-level access policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_verified_access_endpoint(body, request_options=request_options))

    def delete_verified_access_endpoint(
        self,
        body: ActionDeleteVerifiedAccessEndpointRequest | ActionDeleteVerifiedAccessEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an Amazon Web Services Verified Access endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_verified_access_endpoint(body, request_options=request_options))

    def describe_verified_access_endpoints(
        self,
        body: ActionDescribeVerifiedAccessEndpointsRequest | ActionDescribeVerifiedAccessEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Amazon Web Services Verified Access endpoints.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_verified_access_endpoints(body, request_options=request_options))

    def modify_verified_access_endpoint(
        self,
        body: ActionModifyVerifiedAccessEndpointRequest | ActionModifyVerifiedAccessEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the configuration of the specified Amazon Web Services Verified Access endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_verified_access_endpoint(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VerifiedAccessEndpointApiWithRawResponse:
        return self._with_raw_response


class AsyncVerifiedAccessEndpointApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVerifiedAccessEndpointApiWithRawResponse(client, server, auth)

    async def create_verified_access_endpoint(
        self,
        body: ActionCreateVerifiedAccessEndpointRequest | ActionCreateVerifiedAccessEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """An Amazon Web Services Verified Access endpoint is where you define your application along with an optional
        endpoint-level access policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_verified_access_endpoint(body, request_options=request_options)
        )

    async def delete_verified_access_endpoint(
        self,
        body: ActionDeleteVerifiedAccessEndpointRequest | ActionDeleteVerifiedAccessEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an Amazon Web Services Verified Access endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_verified_access_endpoint(body, request_options=request_options)
        )

    async def describe_verified_access_endpoints(
        self,
        body: ActionDescribeVerifiedAccessEndpointsRequest | ActionDescribeVerifiedAccessEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Amazon Web Services Verified Access endpoints.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_verified_access_endpoints(body, request_options=request_options)
        )

    async def modify_verified_access_endpoint(
        self,
        body: ActionModifyVerifiedAccessEndpointRequest | ActionModifyVerifiedAccessEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the configuration of the specified Amazon Web Services Verified Access endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_verified_access_endpoint(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVerifiedAccessEndpointApiWithRawResponse:
        return self._with_raw_response


class VerifiedAccessEndpointApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_verified_access_endpoint(
        self,
        body: ActionCreateVerifiedAccessEndpointRequest | ActionCreateVerifiedAccessEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """An Amazon Web Services Verified Access endpoint is where you define your application along with an optional
        endpoint-level access policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVerifiedAccessEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVerifiedAccessEndpointRequest | ActionCreateVerifiedAccessEndpointRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_verified_access_endpoint(
        self,
        body: ActionDeleteVerifiedAccessEndpointRequest | ActionDeleteVerifiedAccessEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete an Amazon Web Services Verified Access endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVerifiedAccessEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVerifiedAccessEndpointRequest | ActionDeleteVerifiedAccessEndpointRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_verified_access_endpoints(
        self,
        body: ActionDescribeVerifiedAccessEndpointsRequest | ActionDescribeVerifiedAccessEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified Amazon Web Services Verified Access endpoints.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVerifiedAccessEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVerifiedAccessEndpointsRequest | ActionDescribeVerifiedAccessEndpointsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_verified_access_endpoint(
        self,
        body: ActionModifyVerifiedAccessEndpointRequest | ActionModifyVerifiedAccessEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the configuration of the specified Amazon Web Services Verified Access endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVerifiedAccessEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyVerifiedAccessEndpointRequest | ActionModifyVerifiedAccessEndpointRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVerifiedAccessEndpointApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_verified_access_endpoint(
        self,
        body: ActionCreateVerifiedAccessEndpointRequest | ActionCreateVerifiedAccessEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """An Amazon Web Services Verified Access endpoint is where you define your application along with an optional
        endpoint-level access policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVerifiedAccessEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVerifiedAccessEndpointRequest | ActionCreateVerifiedAccessEndpointRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_verified_access_endpoint(
        self,
        body: ActionDeleteVerifiedAccessEndpointRequest | ActionDeleteVerifiedAccessEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete an Amazon Web Services Verified Access endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVerifiedAccessEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVerifiedAccessEndpointRequest | ActionDeleteVerifiedAccessEndpointRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_verified_access_endpoints(
        self,
        body: ActionDescribeVerifiedAccessEndpointsRequest | ActionDescribeVerifiedAccessEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified Amazon Web Services Verified Access endpoints.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVerifiedAccessEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVerifiedAccessEndpointsRequest | ActionDescribeVerifiedAccessEndpointsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_verified_access_endpoint(
        self,
        body: ActionModifyVerifiedAccessEndpointRequest | ActionModifyVerifiedAccessEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the configuration of the specified Amazon Web Services Verified Access endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVerifiedAccessEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyVerifiedAccessEndpointRequest | ActionModifyVerifiedAccessEndpointRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
