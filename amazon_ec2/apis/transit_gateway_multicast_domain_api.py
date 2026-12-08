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
from ..models.action_associate_transit_gateway_multicast_domain_request import (
    ActionAssociateTransitGatewayMulticastDomainRequest,
    ActionAssociateTransitGatewayMulticastDomainRequestDict,
)
from ..models.action_create_transit_gateway_multicast_domain_request import (
    ActionCreateTransitGatewayMulticastDomainRequest,
    ActionCreateTransitGatewayMulticastDomainRequestDict,
)
from ..models.action_delete_transit_gateway_multicast_domain_request import (
    ActionDeleteTransitGatewayMulticastDomainRequest,
    ActionDeleteTransitGatewayMulticastDomainRequestDict,
)
from ..models.action_describe_transit_gateway_multicast_domains_request import (
    ActionDescribeTransitGatewayMulticastDomainsRequest,
    ActionDescribeTransitGatewayMulticastDomainsRequestDict,
)
from ..models.action_disassociate_transit_gateway_multicast_domain_request import (
    ActionDisassociateTransitGatewayMulticastDomainRequest,
    ActionDisassociateTransitGatewayMulticastDomainRequestDict,
)
from ..server.server import Server


class TransitGatewayMulticastDomainApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayMulticastDomainApiWithRawResponse(client, server, auth)

    def associate_transit_gateway_multicast_domain(
        self,
        body: (
            ActionAssociateTransitGatewayMulticastDomainRequest
            | ActionAssociateTransitGatewayMulticastDomainRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the specified subnets and transit gateway attachments with the specified transit gateway multicast
        domain. The transit gateway attachment must be in the available state before you can add a resource. Use
        DescribeTransitGatewayAttachments to see the state of the attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.associate_transit_gateway_multicast_domain(body, request_options=request_options)
        )

    def create_transit_gateway_multicast_domain(
        self,
        body: ActionCreateTransitGatewayMulticastDomainRequest | ActionCreateTransitGatewayMulticastDomainRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a multicast domain using the specified transit gateway. The transit gateway must be in the available
        state before you create a domain. Use DescribeTransitGateways to see the state of transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_transit_gateway_multicast_domain(body, request_options=request_options)
        )

    def delete_transit_gateway_multicast_domain(
        self,
        body: ActionDeleteTransitGatewayMulticastDomainRequest | ActionDeleteTransitGatewayMulticastDomainRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_transit_gateway_multicast_domain(body, request_options=request_options)
        )

    def describe_transit_gateway_multicast_domains(
        self,
        body: (
            ActionDescribeTransitGatewayMulticastDomainsRequest
            | ActionDescribeTransitGatewayMulticastDomainsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more transit gateway multicast domains.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_transit_gateway_multicast_domains(body, request_options=request_options)
        )

    def disassociate_transit_gateway_multicast_domain(
        self,
        body: (
            ActionDisassociateTransitGatewayMulticastDomainRequest
            | ActionDisassociateTransitGatewayMulticastDomainRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates the specified subnets from the transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_transit_gateway_multicast_domain(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TransitGatewayMulticastDomainApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayMulticastDomainApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayMulticastDomainApiWithRawResponse(client, server, auth)

    async def associate_transit_gateway_multicast_domain(
        self,
        body: (
            ActionAssociateTransitGatewayMulticastDomainRequest
            | ActionAssociateTransitGatewayMulticastDomainRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the specified subnets and transit gateway attachments with the specified transit gateway multicast
        domain. The transit gateway attachment must be in the available state before you can add a resource. Use
        DescribeTransitGatewayAttachments to see the state of the attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_transit_gateway_multicast_domain(
                body, request_options=request_options
            ),
        )

    async def create_transit_gateway_multicast_domain(
        self,
        body: ActionCreateTransitGatewayMulticastDomainRequest | ActionCreateTransitGatewayMulticastDomainRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a multicast domain using the specified transit gateway. The transit gateway must be in the available
        state before you create a domain. Use DescribeTransitGateways to see the state of transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_transit_gateway_multicast_domain(body, request_options=request_options)
        )

    async def delete_transit_gateway_multicast_domain(
        self,
        body: ActionDeleteTransitGatewayMulticastDomainRequest | ActionDeleteTransitGatewayMulticastDomainRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_transit_gateway_multicast_domain(body, request_options=request_options)
        )

    async def describe_transit_gateway_multicast_domains(
        self,
        body: (
            ActionDescribeTransitGatewayMulticastDomainsRequest
            | ActionDescribeTransitGatewayMulticastDomainsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more transit gateway multicast domains.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_transit_gateway_multicast_domains(
                body, request_options=request_options
            ),
        )

    async def disassociate_transit_gateway_multicast_domain(
        self,
        body: (
            ActionDisassociateTransitGatewayMulticastDomainRequest
            | ActionDisassociateTransitGatewayMulticastDomainRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates the specified subnets from the transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_transit_gateway_multicast_domain(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayMulticastDomainApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayMulticastDomainApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_transit_gateway_multicast_domain(
        self,
        body: (
            ActionAssociateTransitGatewayMulticastDomainRequest
            | ActionAssociateTransitGatewayMulticastDomainRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates the specified subnets and transit gateway attachments with the specified transit gateway multicast
        domain. The transit gateway attachment must be in the available state before you can add a resource. Use
        DescribeTransitGatewayAttachments to see the state of the attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateTransitGatewayMulticastDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAssociateTransitGatewayMulticastDomainRequest
                        | ActionAssociateTransitGatewayMulticastDomainRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_transit_gateway_multicast_domain(
        self,
        body: ActionCreateTransitGatewayMulticastDomainRequest | ActionCreateTransitGatewayMulticastDomainRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a multicast domain using the specified transit gateway. The transit gateway must be in the available
        state before you create a domain. Use DescribeTransitGateways to see the state of transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayMulticastDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayMulticastDomainRequest
                        | ActionCreateTransitGatewayMulticastDomainRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_multicast_domain(
        self,
        body: ActionDeleteTransitGatewayMulticastDomainRequest | ActionDeleteTransitGatewayMulticastDomainRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayMulticastDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayMulticastDomainRequest
                        | ActionDeleteTransitGatewayMulticastDomainRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_transit_gateway_multicast_domains(
        self,
        body: (
            ActionDescribeTransitGatewayMulticastDomainsRequest
            | ActionDescribeTransitGatewayMulticastDomainsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more transit gateway multicast domains.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayMulticastDomains"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayMulticastDomainsRequest
                        | ActionDescribeTransitGatewayMulticastDomainsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disassociate_transit_gateway_multicast_domain(
        self,
        body: (
            ActionDisassociateTransitGatewayMulticastDomainRequest
            | ActionDisassociateTransitGatewayMulticastDomainRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates the specified subnets from the transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateTransitGatewayMulticastDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisassociateTransitGatewayMulticastDomainRequest
                        | ActionDisassociateTransitGatewayMulticastDomainRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayMulticastDomainApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def associate_transit_gateway_multicast_domain(
        self,
        body: (
            ActionAssociateTransitGatewayMulticastDomainRequest
            | ActionAssociateTransitGatewayMulticastDomainRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates the specified subnets and transit gateway attachments with the specified transit gateway multicast
        domain. The transit gateway attachment must be in the available state before you can add a resource. Use
        DescribeTransitGatewayAttachments to see the state of the attachment.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateTransitGatewayMulticastDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionAssociateTransitGatewayMulticastDomainRequest
                        | ActionAssociateTransitGatewayMulticastDomainRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_transit_gateway_multicast_domain(
        self,
        body: ActionCreateTransitGatewayMulticastDomainRequest | ActionCreateTransitGatewayMulticastDomainRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a multicast domain using the specified transit gateway. The transit gateway must be in the available
        state before you create a domain. Use DescribeTransitGateways to see the state of transit gateway.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayMulticastDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayMulticastDomainRequest
                        | ActionCreateTransitGatewayMulticastDomainRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_multicast_domain(
        self,
        body: ActionDeleteTransitGatewayMulticastDomainRequest | ActionDeleteTransitGatewayMulticastDomainRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayMulticastDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayMulticastDomainRequest
                        | ActionDeleteTransitGatewayMulticastDomainRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_transit_gateway_multicast_domains(
        self,
        body: (
            ActionDescribeTransitGatewayMulticastDomainsRequest
            | ActionDescribeTransitGatewayMulticastDomainsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more transit gateway multicast domains.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayMulticastDomains"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayMulticastDomainsRequest
                        | ActionDescribeTransitGatewayMulticastDomainsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disassociate_transit_gateway_multicast_domain(
        self,
        body: (
            ActionDisassociateTransitGatewayMulticastDomainRequest
            | ActionDisassociateTransitGatewayMulticastDomainRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates the specified subnets from the transit gateway multicast domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateTransitGatewayMulticastDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisassociateTransitGatewayMulticastDomainRequest
                        | ActionDisassociateTransitGatewayMulticastDomainRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
