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
from ..models.action_accept_transit_gateway_peering_attachment_request import (
    ActionAcceptTransitGatewayPeeringAttachmentRequest,
    ActionAcceptTransitGatewayPeeringAttachmentRequestDict,
)
from ..models.action_create_transit_gateway_peering_attachment_request import (
    ActionCreateTransitGatewayPeeringAttachmentRequest,
    ActionCreateTransitGatewayPeeringAttachmentRequestDict,
)
from ..models.action_delete_transit_gateway_peering_attachment_request import (
    ActionDeleteTransitGatewayPeeringAttachmentRequest,
    ActionDeleteTransitGatewayPeeringAttachmentRequestDict,
)
from ..models.action_describe_transit_gateway_peering_attachments_request import (
    ActionDescribeTransitGatewayPeeringAttachmentsRequest,
    ActionDescribeTransitGatewayPeeringAttachmentsRequestDict,
)
from ..models.action_reject_transit_gateway_peering_attachment_request import (
    ActionRejectTransitGatewayPeeringAttachmentRequest,
    ActionRejectTransitGatewayPeeringAttachmentRequestDict,
)
from ..server.server import Server


class TransitGatewayPeeringAttachmentApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayPeeringAttachmentApiWithRawResponse(client, server, auth)

    def accept_transit_gateway_peering_attachment(
        self,
        body: (
            ActionAcceptTransitGatewayPeeringAttachmentRequest | ActionAcceptTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a transit gateway peering attachment request. The peering attachment must be in the pendingAcceptance
        state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.accept_transit_gateway_peering_attachment(body, request_options=request_options)
        )

    def create_transit_gateway_peering_attachment(
        self,
        body: (
            ActionCreateTransitGatewayPeeringAttachmentRequest | ActionCreateTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Requests a transit gateway peering attachment between the specified transit gateway (requester) and a peer
        transit gateway (accepter). The peer transit gateway can be in your account or a different Amazon Web Services
        account. After you create the peering attachment, the owner of the accepter transit gateway must accept the
        attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_transit_gateway_peering_attachment(body, request_options=request_options)
        )

    def delete_transit_gateway_peering_attachment(
        self,
        body: (
            ActionDeleteTransitGatewayPeeringAttachmentRequest | ActionDeleteTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a transit gateway peering attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_transit_gateway_peering_attachment(body, request_options=request_options)
        )

    def describe_transit_gateway_peering_attachments(
        self,
        body: (
            ActionDescribeTransitGatewayPeeringAttachmentsRequest
            | ActionDescribeTransitGatewayPeeringAttachmentsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your transit gateway peering attachments.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_transit_gateway_peering_attachments(body, request_options=request_options)
        )

    def reject_transit_gateway_peering_attachment(
        self,
        body: (
            ActionRejectTransitGatewayPeeringAttachmentRequest | ActionRejectTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a transit gateway peering attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.reject_transit_gateway_peering_attachment(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TransitGatewayPeeringAttachmentApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayPeeringAttachmentApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayPeeringAttachmentApiWithRawResponse(client, server, auth)

    async def accept_transit_gateway_peering_attachment(
        self,
        body: (
            ActionAcceptTransitGatewayPeeringAttachmentRequest | ActionAcceptTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a transit gateway peering attachment request. The peering attachment must be in the pendingAcceptance
        state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.accept_transit_gateway_peering_attachment(
                body, request_options=request_options
            ),
        )

    async def create_transit_gateway_peering_attachment(
        self,
        body: (
            ActionCreateTransitGatewayPeeringAttachmentRequest | ActionCreateTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Requests a transit gateway peering attachment between the specified transit gateway (requester) and a peer
        transit gateway (accepter). The peer transit gateway can be in your account or a different Amazon Web Services
        account. After you create the peering attachment, the owner of the accepter transit gateway must accept the
        attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_transit_gateway_peering_attachment(
                body, request_options=request_options
            ),
        )

    async def delete_transit_gateway_peering_attachment(
        self,
        body: (
            ActionDeleteTransitGatewayPeeringAttachmentRequest | ActionDeleteTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a transit gateway peering attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_transit_gateway_peering_attachment(
                body, request_options=request_options
            ),
        )

    async def describe_transit_gateway_peering_attachments(
        self,
        body: (
            ActionDescribeTransitGatewayPeeringAttachmentsRequest
            | ActionDescribeTransitGatewayPeeringAttachmentsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your transit gateway peering attachments.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_transit_gateway_peering_attachments(
                body, request_options=request_options
            ),
        )

    async def reject_transit_gateway_peering_attachment(
        self,
        body: (
            ActionRejectTransitGatewayPeeringAttachmentRequest | ActionRejectTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a transit gateway peering attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.reject_transit_gateway_peering_attachment(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayPeeringAttachmentApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayPeeringAttachmentApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_transit_gateway_peering_attachment(
        self,
        body: (
            ActionAcceptTransitGatewayPeeringAttachmentRequest | ActionAcceptTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accepts a transit gateway peering attachment request. The peering attachment must be in the pendingAcceptance
        state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptTransitGatewayPeeringAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAcceptTransitGatewayPeeringAttachmentRequest
                        | ActionAcceptTransitGatewayPeeringAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_transit_gateway_peering_attachment(
        self,
        body: (
            ActionCreateTransitGatewayPeeringAttachmentRequest | ActionCreateTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Requests a transit gateway peering attachment between the specified transit gateway (requester) and a peer
        transit gateway (accepter). The peer transit gateway can be in your account or a different Amazon Web Services
        account. After you create the peering attachment, the owner of the accepter transit gateway must accept the
        attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayPeeringAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayPeeringAttachmentRequest
                        | ActionCreateTransitGatewayPeeringAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_peering_attachment(
        self,
        body: (
            ActionDeleteTransitGatewayPeeringAttachmentRequest | ActionDeleteTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a transit gateway peering attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayPeeringAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayPeeringAttachmentRequest
                        | ActionDeleteTransitGatewayPeeringAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_transit_gateway_peering_attachments(
        self,
        body: (
            ActionDescribeTransitGatewayPeeringAttachmentsRequest
            | ActionDescribeTransitGatewayPeeringAttachmentsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your transit gateway peering attachments.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayPeeringAttachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayPeeringAttachmentsRequest
                        | ActionDescribeTransitGatewayPeeringAttachmentsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reject_transit_gateway_peering_attachment(
        self,
        body: (
            ActionRejectTransitGatewayPeeringAttachmentRequest | ActionRejectTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Rejects a transit gateway peering attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectTransitGatewayPeeringAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRejectTransitGatewayPeeringAttachmentRequest
                        | ActionRejectTransitGatewayPeeringAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayPeeringAttachmentApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def accept_transit_gateway_peering_attachment(
        self,
        body: (
            ActionAcceptTransitGatewayPeeringAttachmentRequest | ActionAcceptTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accepts a transit gateway peering attachment request. The peering attachment must be in the pendingAcceptance
        state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptTransitGatewayPeeringAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAcceptTransitGatewayPeeringAttachmentRequest
                        | ActionAcceptTransitGatewayPeeringAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_transit_gateway_peering_attachment(
        self,
        body: (
            ActionCreateTransitGatewayPeeringAttachmentRequest | ActionCreateTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Requests a transit gateway peering attachment between the specified transit gateway (requester) and a peer
        transit gateway (accepter). The peer transit gateway can be in your account or a different Amazon Web Services
        account. After you create the peering attachment, the owner of the accepter transit gateway must accept the
        attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayPeeringAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayPeeringAttachmentRequest
                        | ActionCreateTransitGatewayPeeringAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_peering_attachment(
        self,
        body: (
            ActionDeleteTransitGatewayPeeringAttachmentRequest | ActionDeleteTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a transit gateway peering attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayPeeringAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayPeeringAttachmentRequest
                        | ActionDeleteTransitGatewayPeeringAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_transit_gateway_peering_attachments(
        self,
        body: (
            ActionDescribeTransitGatewayPeeringAttachmentsRequest
            | ActionDescribeTransitGatewayPeeringAttachmentsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your transit gateway peering attachments.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayPeeringAttachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayPeeringAttachmentsRequest
                        | ActionDescribeTransitGatewayPeeringAttachmentsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reject_transit_gateway_peering_attachment(
        self,
        body: (
            ActionRejectTransitGatewayPeeringAttachmentRequest | ActionRejectTransitGatewayPeeringAttachmentRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Rejects a transit gateway peering attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectTransitGatewayPeeringAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRejectTransitGatewayPeeringAttachmentRequest
                        | ActionRejectTransitGatewayPeeringAttachmentRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
