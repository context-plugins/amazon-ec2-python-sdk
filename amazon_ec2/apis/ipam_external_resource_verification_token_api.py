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
from ..models.action_create_ipam_external_resource_verification_token_request import (
    ActionCreateIpamExternalResourceVerificationTokenRequest,
    ActionCreateIpamExternalResourceVerificationTokenRequestDict,
)
from ..models.action_delete_ipam_external_resource_verification_token_request import (
    ActionDeleteIpamExternalResourceVerificationTokenRequest,
    ActionDeleteIpamExternalResourceVerificationTokenRequestDict,
)
from ..models.action_describe_ipam_external_resource_verification_tokens_request import (
    ActionDescribeIpamExternalResourceVerificationTokensRequest,
    ActionDescribeIpamExternalResourceVerificationTokensRequestDict,
)
from ..server.server import Server


class IpamExternalResourceVerificationTokenApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IpamExternalResourceVerificationTokenApiWithRawResponse(client, server, auth)

    def create_ipam_external_resource_verification_token(
        self,
        body: (
            ActionCreateIpamExternalResourceVerificationTokenRequest
            | ActionCreateIpamExternalResourceVerificationTokenRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Create a verification token. A verification token is an Amazon Web Services-generated random value that you
        can use to prove ownership of an external resource. For example, you can use a verification token to validate
        that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_ipam_external_resource_verification_token(
                body, request_options=request_options
            ),
        )

    def delete_ipam_external_resource_verification_token(
        self,
        body: (
            ActionDeleteIpamExternalResourceVerificationTokenRequest
            | ActionDeleteIpamExternalResourceVerificationTokenRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a verification token. A verification token is an Amazon Web Services-generated random value that you
        can use to prove ownership of an external resource. For example, you can use a verification token to validate
        that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_ipam_external_resource_verification_token(
                body, request_options=request_options
            ),
        )

    def describe_ipam_external_resource_verification_tokens(
        self,
        body: (
            ActionDescribeIpamExternalResourceVerificationTokensRequest
            | ActionDescribeIpamExternalResourceVerificationTokensRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describe verification tokens. A verification token is an Amazon Web Services-generated random value that you
        can use to prove ownership of an external resource. For example, you can use a verification token to validate
        that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_ipam_external_resource_verification_tokens(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> IpamExternalResourceVerificationTokenApiWithRawResponse:
        return self._with_raw_response


class AsyncIpamExternalResourceVerificationTokenApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIpamExternalResourceVerificationTokenApiWithRawResponse(client, server, auth)

    async def create_ipam_external_resource_verification_token(
        self,
        body: (
            ActionCreateIpamExternalResourceVerificationTokenRequest
            | ActionCreateIpamExternalResourceVerificationTokenRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Create a verification token. A verification token is an Amazon Web Services-generated random value that you
        can use to prove ownership of an external resource. For example, you can use a verification token to validate
        that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_ipam_external_resource_verification_token(
                body, request_options=request_options
            ),
        )

    async def delete_ipam_external_resource_verification_token(
        self,
        body: (
            ActionDeleteIpamExternalResourceVerificationTokenRequest
            | ActionDeleteIpamExternalResourceVerificationTokenRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a verification token. A verification token is an Amazon Web Services-generated random value that you
        can use to prove ownership of an external resource. For example, you can use a verification token to validate
        that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ipam_external_resource_verification_token(
                body, request_options=request_options
            ),
        )

    async def describe_ipam_external_resource_verification_tokens(
        self,
        body: (
            ActionDescribeIpamExternalResourceVerificationTokensRequest
            | ActionDescribeIpamExternalResourceVerificationTokensRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describe verification tokens. A verification token is an Amazon Web Services-generated random value that you
        can use to prove ownership of an external resource. For example, you can use a verification token to validate
        that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_ipam_external_resource_verification_tokens(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIpamExternalResourceVerificationTokenApiWithRawResponse:
        return self._with_raw_response


class IpamExternalResourceVerificationTokenApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ipam_external_resource_verification_token(
        self,
        body: (
            ActionCreateIpamExternalResourceVerificationTokenRequest
            | ActionCreateIpamExternalResourceVerificationTokenRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create a verification token. A verification token is an Amazon Web Services-generated random value that you
        can use to prove ownership of an external resource. For example, you can use a verification token to validate
        that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamExternalResourceVerificationToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateIpamExternalResourceVerificationTokenRequest
                        | ActionCreateIpamExternalResourceVerificationTokenRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_ipam_external_resource_verification_token(
        self,
        body: (
            ActionDeleteIpamExternalResourceVerificationTokenRequest
            | ActionDeleteIpamExternalResourceVerificationTokenRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete a verification token. A verification token is an Amazon Web Services-generated random value that you
        can use to prove ownership of an external resource. For example, you can use a verification token to validate
        that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamExternalResourceVerificationToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteIpamExternalResourceVerificationTokenRequest
                        | ActionDeleteIpamExternalResourceVerificationTokenRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_ipam_external_resource_verification_tokens(
        self,
        body: (
            ActionDescribeIpamExternalResourceVerificationTokensRequest
            | ActionDescribeIpamExternalResourceVerificationTokensRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describe verification tokens. A verification token is an Amazon Web Services-generated random value that you
        can use to prove ownership of an external resource. For example, you can use a verification token to validate
        that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamExternalResourceVerificationTokens"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeIpamExternalResourceVerificationTokensRequest
                        | ActionDescribeIpamExternalResourceVerificationTokensRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncIpamExternalResourceVerificationTokenApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_ipam_external_resource_verification_token(
        self,
        body: (
            ActionCreateIpamExternalResourceVerificationTokenRequest
            | ActionCreateIpamExternalResourceVerificationTokenRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create a verification token. A verification token is an Amazon Web Services-generated random value that you
        can use to prove ownership of an external resource. For example, you can use a verification token to validate
        that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamExternalResourceVerificationToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateIpamExternalResourceVerificationTokenRequest
                        | ActionCreateIpamExternalResourceVerificationTokenRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_ipam_external_resource_verification_token(
        self,
        body: (
            ActionDeleteIpamExternalResourceVerificationTokenRequest
            | ActionDeleteIpamExternalResourceVerificationTokenRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete a verification token. A verification token is an Amazon Web Services-generated random value that you
        can use to prove ownership of an external resource. For example, you can use a verification token to validate
        that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamExternalResourceVerificationToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteIpamExternalResourceVerificationTokenRequest
                        | ActionDeleteIpamExternalResourceVerificationTokenRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_ipam_external_resource_verification_tokens(
        self,
        body: (
            ActionDescribeIpamExternalResourceVerificationTokensRequest
            | ActionDescribeIpamExternalResourceVerificationTokensRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describe verification tokens. A verification token is an Amazon Web Services-generated random value that you
        can use to prove ownership of an external resource. For example, you can use a verification token to validate
        that you control a public IP address range when you bring an IP address range to Amazon Web Services (BYOIP).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamExternalResourceVerificationTokens"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeIpamExternalResourceVerificationTokensRequest
                        | ActionDescribeIpamExternalResourceVerificationTokensRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
