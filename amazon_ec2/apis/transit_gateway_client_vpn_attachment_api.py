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
from ..models.action_accept_transit_gateway_client_vpn_attachment_request import (
    ActionAcceptTransitGatewayClientVpnAttachmentRequest,
    ActionAcceptTransitGatewayClientVpnAttachmentRequestDict,
)
from ..models.action_delete_transit_gateway_client_vpn_attachment_request import (
    ActionDeleteTransitGatewayClientVpnAttachmentRequest,
    ActionDeleteTransitGatewayClientVpnAttachmentRequestDict,
)
from ..models.action_reject_transit_gateway_client_vpn_attachment_request import (
    ActionRejectTransitGatewayClientVpnAttachmentRequest,
    ActionRejectTransitGatewayClientVpnAttachmentRequestDict,
)
from ..server.server import Server


class TransitGatewayClientVpnAttachmentApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayClientVpnAttachmentApiWithRawResponse(client, server, auth)

    def accept_transit_gateway_client_vpn_attachment(
        self,
        body: (
            ActionAcceptTransitGatewayClientVpnAttachmentRequest
            | ActionAcceptTransitGatewayClientVpnAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a Transit Gateway attachment request for a Client VPN endpoint. The Transit Gateway owner must accept
        the attachment request before the Client VPN endpoint can route traffic through the Transit Gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.accept_transit_gateway_client_vpn_attachment(body, request_options=request_options)
        )

    def delete_transit_gateway_client_vpn_attachment(
        self,
        body: (
            ActionDeleteTransitGatewayClientVpnAttachmentRequest
            | ActionDeleteTransitGatewayClientVpnAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a Transit Gateway attachment for a Client VPN endpoint. The Transit Gateway owner can delete the
        attachment to remove the association between the Client VPN endpoint and the Transit Gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_transit_gateway_client_vpn_attachment(body, request_options=request_options)
        )

    def reject_transit_gateway_client_vpn_attachment(
        self,
        body: (
            ActionRejectTransitGatewayClientVpnAttachmentRequest
            | ActionRejectTransitGatewayClientVpnAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a Transit Gateway attachment request for a Client VPN endpoint. The Transit Gateway owner can reject
        the attachment request to prevent the Client VPN endpoint from routing traffic through the Transit Gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.reject_transit_gateway_client_vpn_attachment(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TransitGatewayClientVpnAttachmentApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayClientVpnAttachmentApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayClientVpnAttachmentApiWithRawResponse(client, server, auth)

    async def accept_transit_gateway_client_vpn_attachment(
        self,
        body: (
            ActionAcceptTransitGatewayClientVpnAttachmentRequest
            | ActionAcceptTransitGatewayClientVpnAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a Transit Gateway attachment request for a Client VPN endpoint. The Transit Gateway owner must accept
        the attachment request before the Client VPN endpoint can route traffic through the Transit Gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.accept_transit_gateway_client_vpn_attachment(
                body, request_options=request_options
            ),
        )

    async def delete_transit_gateway_client_vpn_attachment(
        self,
        body: (
            ActionDeleteTransitGatewayClientVpnAttachmentRequest
            | ActionDeleteTransitGatewayClientVpnAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a Transit Gateway attachment for a Client VPN endpoint. The Transit Gateway owner can delete the
        attachment to remove the association between the Client VPN endpoint and the Transit Gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_transit_gateway_client_vpn_attachment(
                body, request_options=request_options
            ),
        )

    async def reject_transit_gateway_client_vpn_attachment(
        self,
        body: (
            ActionRejectTransitGatewayClientVpnAttachmentRequest
            | ActionRejectTransitGatewayClientVpnAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a Transit Gateway attachment request for a Client VPN endpoint. The Transit Gateway owner can reject
        the attachment request to prevent the Client VPN endpoint from routing traffic through the Transit Gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.reject_transit_gateway_client_vpn_attachment(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayClientVpnAttachmentApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayClientVpnAttachmentApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_transit_gateway_client_vpn_attachment(
        self,
        body: (
            ActionAcceptTransitGatewayClientVpnAttachmentRequest
            | ActionAcceptTransitGatewayClientVpnAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accepts a Transit Gateway attachment request for a Client VPN endpoint. The Transit Gateway owner must accept
        the attachment request before the Client VPN endpoint can route traffic through the Transit Gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptTransitGatewayClientVpnAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAcceptTransitGatewayClientVpnAttachmentRequest
                        | ActionAcceptTransitGatewayClientVpnAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_client_vpn_attachment(
        self,
        body: (
            ActionDeleteTransitGatewayClientVpnAttachmentRequest
            | ActionDeleteTransitGatewayClientVpnAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a Transit Gateway attachment for a Client VPN endpoint. The Transit Gateway owner can delete the
        attachment to remove the association between the Client VPN endpoint and the Transit Gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayClientVpnAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayClientVpnAttachmentRequest
                        | ActionDeleteTransitGatewayClientVpnAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reject_transit_gateway_client_vpn_attachment(
        self,
        body: (
            ActionRejectTransitGatewayClientVpnAttachmentRequest
            | ActionRejectTransitGatewayClientVpnAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Rejects a Transit Gateway attachment request for a Client VPN endpoint. The Transit Gateway owner can reject
        the attachment request to prevent the Client VPN endpoint from routing traffic through the Transit Gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectTransitGatewayClientVpnAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRejectTransitGatewayClientVpnAttachmentRequest
                        | ActionRejectTransitGatewayClientVpnAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayClientVpnAttachmentApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def accept_transit_gateway_client_vpn_attachment(
        self,
        body: (
            ActionAcceptTransitGatewayClientVpnAttachmentRequest
            | ActionAcceptTransitGatewayClientVpnAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accepts a Transit Gateway attachment request for a Client VPN endpoint. The Transit Gateway owner must accept
        the attachment request before the Client VPN endpoint can route traffic through the Transit Gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptTransitGatewayClientVpnAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAcceptTransitGatewayClientVpnAttachmentRequest
                        | ActionAcceptTransitGatewayClientVpnAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_client_vpn_attachment(
        self,
        body: (
            ActionDeleteTransitGatewayClientVpnAttachmentRequest
            | ActionDeleteTransitGatewayClientVpnAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a Transit Gateway attachment for a Client VPN endpoint. The Transit Gateway owner can delete the
        attachment to remove the association between the Client VPN endpoint and the Transit Gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayClientVpnAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayClientVpnAttachmentRequest
                        | ActionDeleteTransitGatewayClientVpnAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reject_transit_gateway_client_vpn_attachment(
        self,
        body: (
            ActionRejectTransitGatewayClientVpnAttachmentRequest
            | ActionRejectTransitGatewayClientVpnAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Rejects a Transit Gateway attachment request for a Client VPN endpoint. The Transit Gateway owner can reject
        the attachment request to prevent the Client VPN endpoint from routing traffic through the Transit Gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectTransitGatewayClientVpnAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRejectTransitGatewayClientVpnAttachmentRequest
                        | ActionRejectTransitGatewayClientVpnAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
