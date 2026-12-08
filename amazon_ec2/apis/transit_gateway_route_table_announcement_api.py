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
from ..models.action_create_transit_gateway_route_table_announcement_request import (
    ActionCreateTransitGatewayRouteTableAnnouncementRequest,
    ActionCreateTransitGatewayRouteTableAnnouncementRequestDict,
)
from ..models.action_delete_transit_gateway_route_table_announcement_request import (
    ActionDeleteTransitGatewayRouteTableAnnouncementRequest,
    ActionDeleteTransitGatewayRouteTableAnnouncementRequestDict,
)
from ..models.action_describe_transit_gateway_route_table_announcements_request import (
    ActionDescribeTransitGatewayRouteTableAnnouncementsRequest,
    ActionDescribeTransitGatewayRouteTableAnnouncementsRequestDict,
)
from ..server.server import Server


class TransitGatewayRouteTableAnnouncementApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayRouteTableAnnouncementApiWithRawResponse(client, server, auth)

    def create_transit_gateway_route_table_announcement(
        self,
        body: (
            ActionCreateTransitGatewayRouteTableAnnouncementRequest
            | ActionCreateTransitGatewayRouteTableAnnouncementRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Advertises a new transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_transit_gateway_route_table_announcement(
                body, request_options=request_options
            ),
        )

    def delete_transit_gateway_route_table_announcement(
        self,
        body: (
            ActionDeleteTransitGatewayRouteTableAnnouncementRequest
            | ActionDeleteTransitGatewayRouteTableAnnouncementRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Advertises to the transit gateway that a transit gateway route table is deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_transit_gateway_route_table_announcement(
                body, request_options=request_options
            ),
        )

    def describe_transit_gateway_route_table_announcements(
        self,
        body: (
            ActionDescribeTransitGatewayRouteTableAnnouncementsRequest
            | ActionDescribeTransitGatewayRouteTableAnnouncementsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more transit gateway route table advertisements.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_transit_gateway_route_table_announcements(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TransitGatewayRouteTableAnnouncementApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayRouteTableAnnouncementApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayRouteTableAnnouncementApiWithRawResponse(client, server, auth)

    async def create_transit_gateway_route_table_announcement(
        self,
        body: (
            ActionCreateTransitGatewayRouteTableAnnouncementRequest
            | ActionCreateTransitGatewayRouteTableAnnouncementRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Advertises a new transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_transit_gateway_route_table_announcement(
                body, request_options=request_options
            ),
        )

    async def delete_transit_gateway_route_table_announcement(
        self,
        body: (
            ActionDeleteTransitGatewayRouteTableAnnouncementRequest
            | ActionDeleteTransitGatewayRouteTableAnnouncementRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Advertises to the transit gateway that a transit gateway route table is deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_transit_gateway_route_table_announcement(
                body, request_options=request_options
            ),
        )

    async def describe_transit_gateway_route_table_announcements(
        self,
        body: (
            ActionDescribeTransitGatewayRouteTableAnnouncementsRequest
            | ActionDescribeTransitGatewayRouteTableAnnouncementsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more transit gateway route table advertisements.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_transit_gateway_route_table_announcements(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayRouteTableAnnouncementApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayRouteTableAnnouncementApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_transit_gateway_route_table_announcement(
        self,
        body: (
            ActionCreateTransitGatewayRouteTableAnnouncementRequest
            | ActionCreateTransitGatewayRouteTableAnnouncementRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Advertises a new transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayRouteTableAnnouncement"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayRouteTableAnnouncementRequest
                        | ActionCreateTransitGatewayRouteTableAnnouncementRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_route_table_announcement(
        self,
        body: (
            ActionDeleteTransitGatewayRouteTableAnnouncementRequest
            | ActionDeleteTransitGatewayRouteTableAnnouncementRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Advertises to the transit gateway that a transit gateway route table is deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayRouteTableAnnouncement"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayRouteTableAnnouncementRequest
                        | ActionDeleteTransitGatewayRouteTableAnnouncementRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_transit_gateway_route_table_announcements(
        self,
        body: (
            ActionDescribeTransitGatewayRouteTableAnnouncementsRequest
            | ActionDescribeTransitGatewayRouteTableAnnouncementsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more transit gateway route table advertisements.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayRouteTableAnnouncements"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayRouteTableAnnouncementsRequest
                        | ActionDescribeTransitGatewayRouteTableAnnouncementsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayRouteTableAnnouncementApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_transit_gateway_route_table_announcement(
        self,
        body: (
            ActionCreateTransitGatewayRouteTableAnnouncementRequest
            | ActionCreateTransitGatewayRouteTableAnnouncementRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Advertises a new transit gateway route table.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayRouteTableAnnouncement"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayRouteTableAnnouncementRequest
                        | ActionCreateTransitGatewayRouteTableAnnouncementRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_route_table_announcement(
        self,
        body: (
            ActionDeleteTransitGatewayRouteTableAnnouncementRequest
            | ActionDeleteTransitGatewayRouteTableAnnouncementRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Advertises to the transit gateway that a transit gateway route table is deleted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayRouteTableAnnouncement"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayRouteTableAnnouncementRequest
                        | ActionDeleteTransitGatewayRouteTableAnnouncementRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_transit_gateway_route_table_announcements(
        self,
        body: (
            ActionDescribeTransitGatewayRouteTableAnnouncementsRequest
            | ActionDescribeTransitGatewayRouteTableAnnouncementsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more transit gateway route table advertisements.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayRouteTableAnnouncements"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayRouteTableAnnouncementsRequest
                        | ActionDescribeTransitGatewayRouteTableAnnouncementsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
