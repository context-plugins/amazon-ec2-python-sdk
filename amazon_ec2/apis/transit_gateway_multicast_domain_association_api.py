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
from ..models.action_accept_transit_gateway_multicast_domain_associations_request import (
    ActionAcceptTransitGatewayMulticastDomainAssociationsRequest,
    ActionAcceptTransitGatewayMulticastDomainAssociationsRequestDict,
)
from ..models.action_get_transit_gateway_multicast_domain_associations_request import (
    ActionGetTransitGatewayMulticastDomainAssociationsRequest,
    ActionGetTransitGatewayMulticastDomainAssociationsRequestDict,
)
from ..models.action_reject_transit_gateway_multicast_domain_associations_request import (
    ActionRejectTransitGatewayMulticastDomainAssociationsRequest,
    ActionRejectTransitGatewayMulticastDomainAssociationsRequestDict,
)
from ..server.server import Server


class TransitGatewayMulticastDomainAssociationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayMulticastDomainAssociationApiWithRawResponse(client, server, auth)

    def accept_transit_gateway_multicast_domain_associations(
        self,
        body: (
            ActionAcceptTransitGatewayMulticastDomainAssociationsRequest
            | ActionAcceptTransitGatewayMulticastDomainAssociationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a request to associate subnets with a transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.accept_transit_gateway_multicast_domain_associations(
                body, request_options=request_options
            ),
        )

    def get_transit_gateway_multicast_domain_associations(
        self,
        body: (
            ActionGetTransitGatewayMulticastDomainAssociationsRequest
            | ActionGetTransitGatewayMulticastDomainAssociationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the associations for the transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_transit_gateway_multicast_domain_associations(
                body, request_options=request_options
            ),
        )

    def reject_transit_gateway_multicast_domain_associations(
        self,
        body: (
            ActionRejectTransitGatewayMulticastDomainAssociationsRequest
            | ActionRejectTransitGatewayMulticastDomainAssociationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a request to associate cross-account subnets with a transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.reject_transit_gateway_multicast_domain_associations(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TransitGatewayMulticastDomainAssociationApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayMulticastDomainAssociationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayMulticastDomainAssociationApiWithRawResponse(client, server, auth)

    async def accept_transit_gateway_multicast_domain_associations(
        self,
        body: (
            ActionAcceptTransitGatewayMulticastDomainAssociationsRequest
            | ActionAcceptTransitGatewayMulticastDomainAssociationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a request to associate subnets with a transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.accept_transit_gateway_multicast_domain_associations(
                body, request_options=request_options
            ),
        )

    async def get_transit_gateway_multicast_domain_associations(
        self,
        body: (
            ActionGetTransitGatewayMulticastDomainAssociationsRequest
            | ActionGetTransitGatewayMulticastDomainAssociationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the associations for the transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_transit_gateway_multicast_domain_associations(
                body, request_options=request_options
            ),
        )

    async def reject_transit_gateway_multicast_domain_associations(
        self,
        body: (
            ActionRejectTransitGatewayMulticastDomainAssociationsRequest
            | ActionRejectTransitGatewayMulticastDomainAssociationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a request to associate cross-account subnets with a transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.reject_transit_gateway_multicast_domain_associations(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayMulticastDomainAssociationApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayMulticastDomainAssociationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_transit_gateway_multicast_domain_associations(
        self,
        body: (
            ActionAcceptTransitGatewayMulticastDomainAssociationsRequest
            | ActionAcceptTransitGatewayMulticastDomainAssociationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accepts a request to associate subnets with a transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptTransitGatewayMulticastDomainAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAcceptTransitGatewayMulticastDomainAssociationsRequest
                        | ActionAcceptTransitGatewayMulticastDomainAssociationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_transit_gateway_multicast_domain_associations(
        self,
        body: (
            ActionGetTransitGatewayMulticastDomainAssociationsRequest
            | ActionGetTransitGatewayMulticastDomainAssociationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets information about the associations for the transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTransitGatewayMulticastDomainAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetTransitGatewayMulticastDomainAssociationsRequest
                        | ActionGetTransitGatewayMulticastDomainAssociationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reject_transit_gateway_multicast_domain_associations(
        self,
        body: (
            ActionRejectTransitGatewayMulticastDomainAssociationsRequest
            | ActionRejectTransitGatewayMulticastDomainAssociationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Rejects a request to associate cross-account subnets with a transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectTransitGatewayMulticastDomainAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRejectTransitGatewayMulticastDomainAssociationsRequest
                        | ActionRejectTransitGatewayMulticastDomainAssociationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayMulticastDomainAssociationApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def accept_transit_gateway_multicast_domain_associations(
        self,
        body: (
            ActionAcceptTransitGatewayMulticastDomainAssociationsRequest
            | ActionAcceptTransitGatewayMulticastDomainAssociationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accepts a request to associate subnets with a transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptTransitGatewayMulticastDomainAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAcceptTransitGatewayMulticastDomainAssociationsRequest
                        | ActionAcceptTransitGatewayMulticastDomainAssociationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_transit_gateway_multicast_domain_associations(
        self,
        body: (
            ActionGetTransitGatewayMulticastDomainAssociationsRequest
            | ActionGetTransitGatewayMulticastDomainAssociationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets information about the associations for the transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTransitGatewayMulticastDomainAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetTransitGatewayMulticastDomainAssociationsRequest
                        | ActionGetTransitGatewayMulticastDomainAssociationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reject_transit_gateway_multicast_domain_associations(
        self,
        body: (
            ActionRejectTransitGatewayMulticastDomainAssociationsRequest
            | ActionRejectTransitGatewayMulticastDomainAssociationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Rejects a request to associate cross-account subnets with a transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectTransitGatewayMulticastDomainAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRejectTransitGatewayMulticastDomainAssociationsRequest
                        | ActionRejectTransitGatewayMulticastDomainAssociationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
