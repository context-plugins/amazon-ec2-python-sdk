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
from ..models.action_delete_client_vpn_endpoint_authorization_policy_request import (
    ActionDeleteClientVpnEndpointAuthorizationPolicyRequest,
    ActionDeleteClientVpnEndpointAuthorizationPolicyRequestDict,
)
from ..models.action_get_client_vpn_endpoint_authorization_policy_request import (
    ActionGetClientVpnEndpointAuthorizationPolicyRequest,
    ActionGetClientVpnEndpointAuthorizationPolicyRequestDict,
)
from ..models.action_modify_client_vpn_endpoint_authorization_policy_request import (
    ActionModifyClientVpnEndpointAuthorizationPolicyRequest,
    ActionModifyClientVpnEndpointAuthorizationPolicyRequestDict,
)
from ..server.server import Server


class ClientVpnEndpointAuthorizationPolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClientVpnEndpointAuthorizationPolicyWithRawResponse(client, server, auth)

    def delete_client_vpn_endpoint_authorization_policy(
        self,
        body: (
            ActionDeleteClientVpnEndpointAuthorizationPolicyRequest
            | ActionDeleteClientVpnEndpointAuthorizationPolicyRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the authorization policy for a Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_client_vpn_endpoint_authorization_policy(
                body, request_options=request_options
            ),
        )

    def get_client_vpn_endpoint_authorization_policy(
        self,
        body: (
            ActionGetClientVpnEndpointAuthorizationPolicyRequest
            | ActionGetClientVpnEndpointAuthorizationPolicyRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the authorization policy for a Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_client_vpn_endpoint_authorization_policy(body, request_options=request_options)
        )

    def modify_client_vpn_endpoint_authorization_policy(
        self,
        body: (
            ActionModifyClientVpnEndpointAuthorizationPolicyRequest
            | ActionModifyClientVpnEndpointAuthorizationPolicyRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the authorization policy for a Client VPN endpoint. A Client VPN endpoint can have one
        authorization policy. If a policy already exists for the endpoint, the values that you specify replace the
        corresponding values in the existing policy, and values that you do not specify remain unchanged.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_client_vpn_endpoint_authorization_policy(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ClientVpnEndpointAuthorizationPolicyWithRawResponse:
        return self._with_raw_response


class AsyncClientVpnEndpointAuthorizationPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClientVpnEndpointAuthorizationPolicyWithRawResponse(client, server, auth)

    async def delete_client_vpn_endpoint_authorization_policy(
        self,
        body: (
            ActionDeleteClientVpnEndpointAuthorizationPolicyRequest
            | ActionDeleteClientVpnEndpointAuthorizationPolicyRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the authorization policy for a Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_client_vpn_endpoint_authorization_policy(
                body, request_options=request_options
            ),
        )

    async def get_client_vpn_endpoint_authorization_policy(
        self,
        body: (
            ActionGetClientVpnEndpointAuthorizationPolicyRequest
            | ActionGetClientVpnEndpointAuthorizationPolicyRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the authorization policy for a Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_client_vpn_endpoint_authorization_policy(
                body, request_options=request_options
            ),
        )

    async def modify_client_vpn_endpoint_authorization_policy(
        self,
        body: (
            ActionModifyClientVpnEndpointAuthorizationPolicyRequest
            | ActionModifyClientVpnEndpointAuthorizationPolicyRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the authorization policy for a Client VPN endpoint. A Client VPN endpoint can have one
        authorization policy. If a policy already exists for the endpoint, the values that you specify replace the
        corresponding values in the existing policy, and values that you do not specify remain unchanged.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_client_vpn_endpoint_authorization_policy(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncClientVpnEndpointAuthorizationPolicyWithRawResponse:
        return self._with_raw_response


class ClientVpnEndpointAuthorizationPolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_client_vpn_endpoint_authorization_policy(
        self,
        body: (
            ActionDeleteClientVpnEndpointAuthorizationPolicyRequest
            | ActionDeleteClientVpnEndpointAuthorizationPolicyRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the authorization policy for a Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteClientVpnEndpointAuthorizationPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteClientVpnEndpointAuthorizationPolicyRequest
                        | ActionDeleteClientVpnEndpointAuthorizationPolicyRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_client_vpn_endpoint_authorization_policy(
        self,
        body: (
            ActionGetClientVpnEndpointAuthorizationPolicyRequest
            | ActionGetClientVpnEndpointAuthorizationPolicyRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the authorization policy for a Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetClientVpnEndpointAuthorizationPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetClientVpnEndpointAuthorizationPolicyRequest
                        | ActionGetClientVpnEndpointAuthorizationPolicyRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_client_vpn_endpoint_authorization_policy(
        self,
        body: (
            ActionModifyClientVpnEndpointAuthorizationPolicyRequest
            | ActionModifyClientVpnEndpointAuthorizationPolicyRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates or updates the authorization policy for a Client VPN endpoint. A Client VPN endpoint can have one
        authorization policy. If a policy already exists for the endpoint, the values that you specify replace the
        corresponding values in the existing policy, and values that you do not specify remain unchanged.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyClientVpnEndpointAuthorizationPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyClientVpnEndpointAuthorizationPolicyRequest
                        | ActionModifyClientVpnEndpointAuthorizationPolicyRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncClientVpnEndpointAuthorizationPolicyWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def delete_client_vpn_endpoint_authorization_policy(
        self,
        body: (
            ActionDeleteClientVpnEndpointAuthorizationPolicyRequest
            | ActionDeleteClientVpnEndpointAuthorizationPolicyRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the authorization policy for a Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteClientVpnEndpointAuthorizationPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteClientVpnEndpointAuthorizationPolicyRequest
                        | ActionDeleteClientVpnEndpointAuthorizationPolicyRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_client_vpn_endpoint_authorization_policy(
        self,
        body: (
            ActionGetClientVpnEndpointAuthorizationPolicyRequest
            | ActionGetClientVpnEndpointAuthorizationPolicyRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the authorization policy for a Client VPN endpoint.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetClientVpnEndpointAuthorizationPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetClientVpnEndpointAuthorizationPolicyRequest
                        | ActionGetClientVpnEndpointAuthorizationPolicyRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_client_vpn_endpoint_authorization_policy(
        self,
        body: (
            ActionModifyClientVpnEndpointAuthorizationPolicyRequest
            | ActionModifyClientVpnEndpointAuthorizationPolicyRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates or updates the authorization policy for a Client VPN endpoint. A Client VPN endpoint can have one
        authorization policy. If a policy already exists for the endpoint, the values that you specify replace the
        corresponding values in the existing policy, and values that you do not specify remain unchanged.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyClientVpnEndpointAuthorizationPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyClientVpnEndpointAuthorizationPolicyRequest
                        | ActionModifyClientVpnEndpointAuthorizationPolicyRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
