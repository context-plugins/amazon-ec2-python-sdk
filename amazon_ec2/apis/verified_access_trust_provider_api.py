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
from ..models.action_attach_verified_access_trust_provider_request import (
    ActionAttachVerifiedAccessTrustProviderRequest,
    ActionAttachVerifiedAccessTrustProviderRequestDict,
)
from ..models.action_create_verified_access_trust_provider_request import (
    ActionCreateVerifiedAccessTrustProviderRequest,
    ActionCreateVerifiedAccessTrustProviderRequestDict,
)
from ..models.action_delete_verified_access_trust_provider_request import (
    ActionDeleteVerifiedAccessTrustProviderRequest,
    ActionDeleteVerifiedAccessTrustProviderRequestDict,
)
from ..models.action_describe_verified_access_trust_providers_request import (
    ActionDescribeVerifiedAccessTrustProvidersRequest,
    ActionDescribeVerifiedAccessTrustProvidersRequestDict,
)
from ..models.action_detach_verified_access_trust_provider_request import (
    ActionDetachVerifiedAccessTrustProviderRequest,
    ActionDetachVerifiedAccessTrustProviderRequestDict,
)
from ..models.action_modify_verified_access_trust_provider_request import (
    ActionModifyVerifiedAccessTrustProviderRequest,
    ActionModifyVerifiedAccessTrustProviderRequestDict,
)
from ..server.server import Server


class VerifiedAccessTrustProviderApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VerifiedAccessTrustProviderApiWithRawResponse(client, server, auth)

    def attach_verified_access_trust_provider(
        self,
        body: ActionAttachVerifiedAccessTrustProviderRequest | ActionAttachVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified Amazon Web Services Verified Access trust provider to the specified Amazon Web
        Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.attach_verified_access_trust_provider(body, request_options=request_options)
        )

    def create_verified_access_trust_provider(
        self,
        body: ActionCreateVerifiedAccessTrustProviderRequest | ActionCreateVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """A trust provider is a third-party entity that creates, maintains, and manages identity information for users
        and devices. When an application request is made, the identity information sent by the trust provider is
        evaluated by Verified Access before allowing or denying the application request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_verified_access_trust_provider(body, request_options=request_options)
        )

    def delete_verified_access_trust_provider(
        self,
        body: ActionDeleteVerifiedAccessTrustProviderRequest | ActionDeleteVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an Amazon Web Services Verified Access trust provider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_verified_access_trust_provider(body, request_options=request_options)
        )

    def describe_verified_access_trust_providers(
        self,
        body: ActionDescribeVerifiedAccessTrustProvidersRequest | ActionDescribeVerifiedAccessTrustProvidersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Amazon Web Services Verified Access trust providers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_verified_access_trust_providers(body, request_options=request_options)
        )

    def detach_verified_access_trust_provider(
        self,
        body: ActionDetachVerifiedAccessTrustProviderRequest | ActionDetachVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches the specified Amazon Web Services Verified Access trust provider from the specified Amazon Web
        Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.detach_verified_access_trust_provider(body, request_options=request_options)
        )

    def modify_verified_access_trust_provider(
        self,
        body: ActionModifyVerifiedAccessTrustProviderRequest | ActionModifyVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the configuration of the specified Amazon Web Services Verified Access trust provider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_verified_access_trust_provider(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> VerifiedAccessTrustProviderApiWithRawResponse:
        return self._with_raw_response


class AsyncVerifiedAccessTrustProviderApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVerifiedAccessTrustProviderApiWithRawResponse(client, server, auth)

    async def attach_verified_access_trust_provider(
        self,
        body: ActionAttachVerifiedAccessTrustProviderRequest | ActionAttachVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified Amazon Web Services Verified Access trust provider to the specified Amazon Web
        Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.attach_verified_access_trust_provider(body, request_options=request_options)
        )

    async def create_verified_access_trust_provider(
        self,
        body: ActionCreateVerifiedAccessTrustProviderRequest | ActionCreateVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """A trust provider is a third-party entity that creates, maintains, and manages identity information for users
        and devices. When an application request is made, the identity information sent by the trust provider is
        evaluated by Verified Access before allowing or denying the application request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_verified_access_trust_provider(body, request_options=request_options)
        )

    async def delete_verified_access_trust_provider(
        self,
        body: ActionDeleteVerifiedAccessTrustProviderRequest | ActionDeleteVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete an Amazon Web Services Verified Access trust provider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_verified_access_trust_provider(body, request_options=request_options)
        )

    async def describe_verified_access_trust_providers(
        self,
        body: ActionDescribeVerifiedAccessTrustProvidersRequest | ActionDescribeVerifiedAccessTrustProvidersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Amazon Web Services Verified Access trust providers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_verified_access_trust_providers(
                body, request_options=request_options
            ),
        )

    async def detach_verified_access_trust_provider(
        self,
        body: ActionDetachVerifiedAccessTrustProviderRequest | ActionDetachVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches the specified Amazon Web Services Verified Access trust provider from the specified Amazon Web
        Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.detach_verified_access_trust_provider(body, request_options=request_options)
        )

    async def modify_verified_access_trust_provider(
        self,
        body: ActionModifyVerifiedAccessTrustProviderRequest | ActionModifyVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the configuration of the specified Amazon Web Services Verified Access trust provider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_verified_access_trust_provider(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVerifiedAccessTrustProviderApiWithRawResponse:
        return self._with_raw_response


class VerifiedAccessTrustProviderApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_verified_access_trust_provider(
        self,
        body: ActionAttachVerifiedAccessTrustProviderRequest | ActionAttachVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Attaches the specified Amazon Web Services Verified Access trust provider to the specified Amazon Web
        Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachVerifiedAccessTrustProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionAttachVerifiedAccessTrustProviderRequest | ActionAttachVerifiedAccessTrustProviderRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_verified_access_trust_provider(
        self,
        body: ActionCreateVerifiedAccessTrustProviderRequest | ActionCreateVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """A trust provider is a third-party entity that creates, maintains, and manages identity information for users
        and devices. When an application request is made, the identity information sent by the trust provider is
        evaluated by Verified Access before allowing or denying the application request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVerifiedAccessTrustProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionCreateVerifiedAccessTrustProviderRequest | ActionCreateVerifiedAccessTrustProviderRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_verified_access_trust_provider(
        self,
        body: ActionDeleteVerifiedAccessTrustProviderRequest | ActionDeleteVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete an Amazon Web Services Verified Access trust provider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVerifiedAccessTrustProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDeleteVerifiedAccessTrustProviderRequest | ActionDeleteVerifiedAccessTrustProviderRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_verified_access_trust_providers(
        self,
        body: ActionDescribeVerifiedAccessTrustProvidersRequest | ActionDescribeVerifiedAccessTrustProvidersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified Amazon Web Services Verified Access trust providers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVerifiedAccessTrustProviders"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeVerifiedAccessTrustProvidersRequest
                        | ActionDescribeVerifiedAccessTrustProvidersRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def detach_verified_access_trust_provider(
        self,
        body: ActionDetachVerifiedAccessTrustProviderRequest | ActionDetachVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Detaches the specified Amazon Web Services Verified Access trust provider from the specified Amazon Web
        Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachVerifiedAccessTrustProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDetachVerifiedAccessTrustProviderRequest | ActionDetachVerifiedAccessTrustProviderRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_verified_access_trust_provider(
        self,
        body: ActionModifyVerifiedAccessTrustProviderRequest | ActionModifyVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the configuration of the specified Amazon Web Services Verified Access trust provider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVerifiedAccessTrustProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionModifyVerifiedAccessTrustProviderRequest | ActionModifyVerifiedAccessTrustProviderRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVerifiedAccessTrustProviderApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_verified_access_trust_provider(
        self,
        body: ActionAttachVerifiedAccessTrustProviderRequest | ActionAttachVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Attaches the specified Amazon Web Services Verified Access trust provider to the specified Amazon Web
        Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachVerifiedAccessTrustProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionAttachVerifiedAccessTrustProviderRequest | ActionAttachVerifiedAccessTrustProviderRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_verified_access_trust_provider(
        self,
        body: ActionCreateVerifiedAccessTrustProviderRequest | ActionCreateVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """A trust provider is a third-party entity that creates, maintains, and manages identity information for users
        and devices. When an application request is made, the identity information sent by the trust provider is
        evaluated by Verified Access before allowing or denying the application request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVerifiedAccessTrustProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionCreateVerifiedAccessTrustProviderRequest | ActionCreateVerifiedAccessTrustProviderRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_verified_access_trust_provider(
        self,
        body: ActionDeleteVerifiedAccessTrustProviderRequest | ActionDeleteVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete an Amazon Web Services Verified Access trust provider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVerifiedAccessTrustProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDeleteVerifiedAccessTrustProviderRequest | ActionDeleteVerifiedAccessTrustProviderRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_verified_access_trust_providers(
        self,
        body: ActionDescribeVerifiedAccessTrustProvidersRequest | ActionDescribeVerifiedAccessTrustProvidersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified Amazon Web Services Verified Access trust providers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVerifiedAccessTrustProviders"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeVerifiedAccessTrustProvidersRequest
                        | ActionDescribeVerifiedAccessTrustProvidersRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def detach_verified_access_trust_provider(
        self,
        body: ActionDetachVerifiedAccessTrustProviderRequest | ActionDetachVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Detaches the specified Amazon Web Services Verified Access trust provider from the specified Amazon Web
        Services Verified Access instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachVerifiedAccessTrustProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDetachVerifiedAccessTrustProviderRequest | ActionDetachVerifiedAccessTrustProviderRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_verified_access_trust_provider(
        self,
        body: ActionModifyVerifiedAccessTrustProviderRequest | ActionModifyVerifiedAccessTrustProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the configuration of the specified Amazon Web Services Verified Access trust provider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVerifiedAccessTrustProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionModifyVerifiedAccessTrustProviderRequest | ActionModifyVerifiedAccessTrustProviderRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
