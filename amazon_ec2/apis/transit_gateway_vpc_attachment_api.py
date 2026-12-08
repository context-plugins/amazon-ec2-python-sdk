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
from ..models.action_accept_transit_gateway_vpc_attachment_request import (
    ActionAcceptTransitGatewayVpcAttachmentRequest,
    ActionAcceptTransitGatewayVpcAttachmentRequestDict,
)
from ..models.action_create_transit_gateway_vpc_attachment_request import (
    ActionCreateTransitGatewayVpcAttachmentRequest,
    ActionCreateTransitGatewayVpcAttachmentRequestDict,
)
from ..models.action_delete_transit_gateway_vpc_attachment_request import (
    ActionDeleteTransitGatewayVpcAttachmentRequest,
    ActionDeleteTransitGatewayVpcAttachmentRequestDict,
)
from ..models.action_describe_transit_gateway_vpc_attachments_request import (
    ActionDescribeTransitGatewayVpcAttachmentsRequest,
    ActionDescribeTransitGatewayVpcAttachmentsRequestDict,
)
from ..models.action_modify_transit_gateway_vpc_attachment_request import (
    ActionModifyTransitGatewayVpcAttachmentRequest,
    ActionModifyTransitGatewayVpcAttachmentRequestDict,
)
from ..models.action_reject_transit_gateway_vpc_attachment_request import (
    ActionRejectTransitGatewayVpcAttachmentRequest,
    ActionRejectTransitGatewayVpcAttachmentRequestDict,
)
from ..server.server import Server


class TransitGatewayVpcAttachmentApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayVpcAttachmentApiWithRawResponse(client, server, auth)

    def accept_transit_gateway_vpc_attachment(
        self,
        body: ActionAcceptTransitGatewayVpcAttachmentRequest | ActionAcceptTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a request to attach a VPC to a transit gateway. The VPC attachment must be in the pendingAcceptance
        state. Use DescribeTransitGatewayVpcAttachments to view your pending VPC attachment requests. Use
        RejectTransitGatewayVpcAttachment to reject a VPC attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.accept_transit_gateway_vpc_attachment(body, request_options=request_options)
        )

    def create_transit_gateway_vpc_attachment(
        self,
        body: ActionCreateTransitGatewayVpcAttachmentRequest | ActionCreateTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified VPC to the specified transit gateway. If you attach a VPC with a CIDR range that
        overlaps the CIDR range of a VPC that is already attached, the new VPC CIDR range is not propagated to the
        default propagation route table. To send VPC traffic to an attached transit gateway, add a route to the VPC
        route table using CreateRoute.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_transit_gateway_vpc_attachment(body, request_options=request_options)
        )

    def delete_transit_gateway_vpc_attachment(
        self,
        body: ActionDeleteTransitGatewayVpcAttachmentRequest | ActionDeleteTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPC attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_transit_gateway_vpc_attachment(body, request_options=request_options)
        )

    def describe_transit_gateway_vpc_attachments(
        self,
        body: ActionDescribeTransitGatewayVpcAttachmentsRequest | ActionDescribeTransitGatewayVpcAttachmentsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more VPC attachments. By default, all VPC attachments are described. Alternatively, you can
        filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_transit_gateway_vpc_attachments(body, request_options=request_options)
        )

    def modify_transit_gateway_vpc_attachment(
        self,
        body: ActionModifyTransitGatewayVpcAttachmentRequest | ActionModifyTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified VPC attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_transit_gateway_vpc_attachment(body, request_options=request_options)
        )

    def reject_transit_gateway_vpc_attachment(
        self,
        body: ActionRejectTransitGatewayVpcAttachmentRequest | ActionRejectTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a request to attach a VPC to a transit gateway. The VPC attachment must be in the pendingAcceptance
        state. Use DescribeTransitGatewayVpcAttachments to view your pending VPC attachment requests. Use
        AcceptTransitGatewayVpcAttachment to accept a VPC attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.reject_transit_gateway_vpc_attachment(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TransitGatewayVpcAttachmentApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayVpcAttachmentApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayVpcAttachmentApiWithRawResponse(client, server, auth)

    async def accept_transit_gateway_vpc_attachment(
        self,
        body: ActionAcceptTransitGatewayVpcAttachmentRequest | ActionAcceptTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a request to attach a VPC to a transit gateway. The VPC attachment must be in the pendingAcceptance
        state. Use DescribeTransitGatewayVpcAttachments to view your pending VPC attachment requests. Use
        RejectTransitGatewayVpcAttachment to reject a VPC attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.accept_transit_gateway_vpc_attachment(body, request_options=request_options)
        )

    async def create_transit_gateway_vpc_attachment(
        self,
        body: ActionCreateTransitGatewayVpcAttachmentRequest | ActionCreateTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified VPC to the specified transit gateway. If you attach a VPC with a CIDR range that
        overlaps the CIDR range of a VPC that is already attached, the new VPC CIDR range is not propagated to the
        default propagation route table. To send VPC traffic to an attached transit gateway, add a route to the VPC
        route table using CreateRoute.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_transit_gateway_vpc_attachment(body, request_options=request_options)
        )

    async def delete_transit_gateway_vpc_attachment(
        self,
        body: ActionDeleteTransitGatewayVpcAttachmentRequest | ActionDeleteTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPC attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_transit_gateway_vpc_attachment(body, request_options=request_options)
        )

    async def describe_transit_gateway_vpc_attachments(
        self,
        body: ActionDescribeTransitGatewayVpcAttachmentsRequest | ActionDescribeTransitGatewayVpcAttachmentsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more VPC attachments. By default, all VPC attachments are described. Alternatively, you can
        filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_transit_gateway_vpc_attachments(
                body, request_options=request_options
            ),
        )

    async def modify_transit_gateway_vpc_attachment(
        self,
        body: ActionModifyTransitGatewayVpcAttachmentRequest | ActionModifyTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified VPC attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_transit_gateway_vpc_attachment(body, request_options=request_options)
        )

    async def reject_transit_gateway_vpc_attachment(
        self,
        body: ActionRejectTransitGatewayVpcAttachmentRequest | ActionRejectTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a request to attach a VPC to a transit gateway. The VPC attachment must be in the pendingAcceptance
        state. Use DescribeTransitGatewayVpcAttachments to view your pending VPC attachment requests. Use
        AcceptTransitGatewayVpcAttachment to accept a VPC attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.reject_transit_gateway_vpc_attachment(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayVpcAttachmentApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayVpcAttachmentApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_transit_gateway_vpc_attachment(
        self,
        body: ActionAcceptTransitGatewayVpcAttachmentRequest | ActionAcceptTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accepts a request to attach a VPC to a transit gateway. The VPC attachment must be in the pendingAcceptance
        state. Use DescribeTransitGatewayVpcAttachments to view your pending VPC attachment requests. Use
        RejectTransitGatewayVpcAttachment to reject a VPC attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptTransitGatewayVpcAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionAcceptTransitGatewayVpcAttachmentRequest | ActionAcceptTransitGatewayVpcAttachmentRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_transit_gateway_vpc_attachment(
        self,
        body: ActionCreateTransitGatewayVpcAttachmentRequest | ActionCreateTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Attaches the specified VPC to the specified transit gateway. If you attach a VPC with a CIDR range that
        overlaps the CIDR range of a VPC that is already attached, the new VPC CIDR range is not propagated to the
        default propagation route table. To send VPC traffic to an attached transit gateway, add a route to the VPC
        route table using CreateRoute.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayVpcAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionCreateTransitGatewayVpcAttachmentRequest | ActionCreateTransitGatewayVpcAttachmentRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_vpc_attachment(
        self,
        body: ActionDeleteTransitGatewayVpcAttachmentRequest | ActionDeleteTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPC attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayVpcAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDeleteTransitGatewayVpcAttachmentRequest | ActionDeleteTransitGatewayVpcAttachmentRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_transit_gateway_vpc_attachments(
        self,
        body: ActionDescribeTransitGatewayVpcAttachmentsRequest | ActionDescribeTransitGatewayVpcAttachmentsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more VPC attachments. By default, all VPC attachments are described. Alternatively, you can
        filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayVpcAttachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayVpcAttachmentsRequest
                        | ActionDescribeTransitGatewayVpcAttachmentsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_transit_gateway_vpc_attachment(
        self,
        body: ActionModifyTransitGatewayVpcAttachmentRequest | ActionModifyTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified VPC attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTransitGatewayVpcAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionModifyTransitGatewayVpcAttachmentRequest | ActionModifyTransitGatewayVpcAttachmentRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reject_transit_gateway_vpc_attachment(
        self,
        body: ActionRejectTransitGatewayVpcAttachmentRequest | ActionRejectTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Rejects a request to attach a VPC to a transit gateway. The VPC attachment must be in the pendingAcceptance
        state. Use DescribeTransitGatewayVpcAttachments to view your pending VPC attachment requests. Use
        AcceptTransitGatewayVpcAttachment to accept a VPC attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectTransitGatewayVpcAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionRejectTransitGatewayVpcAttachmentRequest | ActionRejectTransitGatewayVpcAttachmentRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayVpcAttachmentApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_transit_gateway_vpc_attachment(
        self,
        body: ActionAcceptTransitGatewayVpcAttachmentRequest | ActionAcceptTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accepts a request to attach a VPC to a transit gateway. The VPC attachment must be in the pendingAcceptance
        state. Use DescribeTransitGatewayVpcAttachments to view your pending VPC attachment requests. Use
        RejectTransitGatewayVpcAttachment to reject a VPC attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptTransitGatewayVpcAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionAcceptTransitGatewayVpcAttachmentRequest | ActionAcceptTransitGatewayVpcAttachmentRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_transit_gateway_vpc_attachment(
        self,
        body: ActionCreateTransitGatewayVpcAttachmentRequest | ActionCreateTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Attaches the specified VPC to the specified transit gateway. If you attach a VPC with a CIDR range that
        overlaps the CIDR range of a VPC that is already attached, the new VPC CIDR range is not propagated to the
        default propagation route table. To send VPC traffic to an attached transit gateway, add a route to the VPC
        route table using CreateRoute.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayVpcAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionCreateTransitGatewayVpcAttachmentRequest | ActionCreateTransitGatewayVpcAttachmentRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_vpc_attachment(
        self,
        body: ActionDeleteTransitGatewayVpcAttachmentRequest | ActionDeleteTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPC attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayVpcAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDeleteTransitGatewayVpcAttachmentRequest | ActionDeleteTransitGatewayVpcAttachmentRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_transit_gateway_vpc_attachments(
        self,
        body: ActionDescribeTransitGatewayVpcAttachmentsRequest | ActionDescribeTransitGatewayVpcAttachmentsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more VPC attachments. By default, all VPC attachments are described. Alternatively, you can
        filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayVpcAttachments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayVpcAttachmentsRequest
                        | ActionDescribeTransitGatewayVpcAttachmentsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_transit_gateway_vpc_attachment(
        self,
        body: ActionModifyTransitGatewayVpcAttachmentRequest | ActionModifyTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified VPC attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTransitGatewayVpcAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionModifyTransitGatewayVpcAttachmentRequest | ActionModifyTransitGatewayVpcAttachmentRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reject_transit_gateway_vpc_attachment(
        self,
        body: ActionRejectTransitGatewayVpcAttachmentRequest | ActionRejectTransitGatewayVpcAttachmentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Rejects a request to attach a VPC to a transit gateway. The VPC attachment must be in the pendingAcceptance
        state. Use DescribeTransitGatewayVpcAttachments to view your pending VPC attachment requests. Use
        AcceptTransitGatewayVpcAttachment to accept a VPC attachment request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectTransitGatewayVpcAttachment"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionRejectTransitGatewayVpcAttachmentRequest | ActionRejectTransitGatewayVpcAttachmentRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
