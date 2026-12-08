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
from ..models.action_accept_vpc_peering_connection_request import (
    ActionAcceptVpcPeeringConnectionRequest,
    ActionAcceptVpcPeeringConnectionRequestDict,
)
from ..models.action_create_vpc_peering_connection_request import (
    ActionCreateVpcPeeringConnectionRequest,
    ActionCreateVpcPeeringConnectionRequestDict,
)
from ..models.action_delete_vpc_peering_connection_request import (
    ActionDeleteVpcPeeringConnectionRequest,
    ActionDeleteVpcPeeringConnectionRequestDict,
)
from ..models.action_describe_vpc_peering_connections_request import (
    ActionDescribeVpcPeeringConnectionsRequest,
    ActionDescribeVpcPeeringConnectionsRequestDict,
)
from ..models.action_reject_vpc_peering_connection_request import (
    ActionRejectVpcPeeringConnectionRequest,
    ActionRejectVpcPeeringConnectionRequestDict,
)
from ..server.server import Server


class VpcPeeringConnectionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpcPeeringConnectionApiWithRawResponse(client, server, auth)

    def accept_vpc_peering_connection(
        self,
        body: ActionAcceptVpcPeeringConnectionRequest | ActionAcceptVpcPeeringConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Accept a VPC peering connection request. To accept a request, the VPC peering connection must be in the
        pending-acceptance state, and you must be the owner of the peer VPC. Use DescribeVpcPeeringConnections to view
        your outstanding VPC peering connection requests. For an inter-Region VPC peering connection request, you must
        accept the VPC peering connection in the Region of the accepter VPC.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.accept_vpc_peering_connection(body, request_options=request_options))

    def create_vpc_peering_connection(
        self,
        body: ActionCreateVpcPeeringConnectionRequest | ActionCreateVpcPeeringConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Requests a VPC peering connection between two VPCs: a requester VPC that you own and an accepter VPC with
        which to create the connection. The accepter VPC can belong to another Amazon Web Services account and can be in
        a different Region to the requester VPC. The requester VPC and accepter VPC cannot have overlapping CIDR blocks.
        Limitations and rules apply to a VPC peering connection. For more information, see the VPC peering limitations
        in the VPC Peering Guide. The owner of the accepter VPC must accept the peering request to activate the peering
        connection. The VPC peering connection request expires after 7 days, after which it cannot be accepted or
        rejected. If you create a VPC peering connection request between VPCs with overlapping CIDR blocks, the VPC
        peering connection has a status of failed.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_vpc_peering_connection(body, request_options=request_options))

    def delete_vpc_peering_connection(
        self,
        body: ActionDeleteVpcPeeringConnectionRequest | ActionDeleteVpcPeeringConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a VPC peering connection. Either the owner of the requester VPC or the owner of the accepter VPC can
        delete the VPC peering connection if it's in the active state. The owner of the requester VPC can delete a VPC
        peering connection in the pending-acceptance state. You cannot delete a VPC peering connection that's in the
        failed or rejected state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_vpc_peering_connection(body, request_options=request_options))

    def describe_vpc_peering_connections(
        self,
        body: ActionDescribeVpcPeeringConnectionsRequest | ActionDescribeVpcPeeringConnectionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your VPC peering connections. The default is to describe all your VPC peering connections.
        Alternatively, you can specify specific VPC peering connection IDs or filter the results to include only the VPC
        peering connections that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_vpc_peering_connections(body, request_options=request_options))

    def reject_vpc_peering_connection(
        self,
        body: ActionRejectVpcPeeringConnectionRequest | ActionRejectVpcPeeringConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a VPC peering connection request. The VPC peering connection must be in the pending-acceptance state.
        Use the DescribeVpcPeeringConnections request to view your outstanding VPC peering connection requests. To
        delete an active VPC peering connection, or to delete a VPC peering connection request that you initiated, use
        DeleteVpcPeeringConnection.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reject_vpc_peering_connection(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VpcPeeringConnectionApiWithRawResponse:
        return self._with_raw_response


class AsyncVpcPeeringConnectionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpcPeeringConnectionApiWithRawResponse(client, server, auth)

    async def accept_vpc_peering_connection(
        self,
        body: ActionAcceptVpcPeeringConnectionRequest | ActionAcceptVpcPeeringConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Accept a VPC peering connection request. To accept a request, the VPC peering connection must be in the
        pending-acceptance state, and you must be the owner of the peer VPC. Use DescribeVpcPeeringConnections to view
        your outstanding VPC peering connection requests. For an inter-Region VPC peering connection request, you must
        accept the VPC peering connection in the Region of the accepter VPC.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.accept_vpc_peering_connection(body, request_options=request_options)
        )

    async def create_vpc_peering_connection(
        self,
        body: ActionCreateVpcPeeringConnectionRequest | ActionCreateVpcPeeringConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Requests a VPC peering connection between two VPCs: a requester VPC that you own and an accepter VPC with
        which to create the connection. The accepter VPC can belong to another Amazon Web Services account and can be in
        a different Region to the requester VPC. The requester VPC and accepter VPC cannot have overlapping CIDR blocks.
        Limitations and rules apply to a VPC peering connection. For more information, see the VPC peering limitations
        in the VPC Peering Guide. The owner of the accepter VPC must accept the peering request to activate the peering
        connection. The VPC peering connection request expires after 7 days, after which it cannot be accepted or
        rejected. If you create a VPC peering connection request between VPCs with overlapping CIDR blocks, the VPC
        peering connection has a status of failed.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_vpc_peering_connection(body, request_options=request_options)
        )

    async def delete_vpc_peering_connection(
        self,
        body: ActionDeleteVpcPeeringConnectionRequest | ActionDeleteVpcPeeringConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a VPC peering connection. Either the owner of the requester VPC or the owner of the accepter VPC can
        delete the VPC peering connection if it's in the active state. The owner of the requester VPC can delete a VPC
        peering connection in the pending-acceptance state. You cannot delete a VPC peering connection that's in the
        failed or rejected state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_vpc_peering_connection(body, request_options=request_options)
        )

    async def describe_vpc_peering_connections(
        self,
        body: ActionDescribeVpcPeeringConnectionsRequest | ActionDescribeVpcPeeringConnectionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your VPC peering connections. The default is to describe all your VPC peering connections.
        Alternatively, you can specify specific VPC peering connection IDs or filter the results to include only the VPC
        peering connections that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_vpc_peering_connections(body, request_options=request_options)
        )

    async def reject_vpc_peering_connection(
        self,
        body: ActionRejectVpcPeeringConnectionRequest | ActionRejectVpcPeeringConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a VPC peering connection request. The VPC peering connection must be in the pending-acceptance state.
        Use the DescribeVpcPeeringConnections request to view your outstanding VPC peering connection requests. To
        delete an active VPC peering connection, or to delete a VPC peering connection request that you initiated, use
        DeleteVpcPeeringConnection.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.reject_vpc_peering_connection(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVpcPeeringConnectionApiWithRawResponse:
        return self._with_raw_response


class VpcPeeringConnectionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_vpc_peering_connection(
        self,
        body: ActionAcceptVpcPeeringConnectionRequest | ActionAcceptVpcPeeringConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accept a VPC peering connection request. To accept a request, the VPC peering connection must be in the
        pending-acceptance state, and you must be the owner of the peer VPC. Use DescribeVpcPeeringConnections to view
        your outstanding VPC peering connection requests. For an inter-Region VPC peering connection request, you must
        accept the VPC peering connection in the Region of the accepter VPC.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptVpcPeeringConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAcceptVpcPeeringConnectionRequest | ActionAcceptVpcPeeringConnectionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_vpc_peering_connection(
        self,
        body: ActionCreateVpcPeeringConnectionRequest | ActionCreateVpcPeeringConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Requests a VPC peering connection between two VPCs: a requester VPC that you own and an accepter VPC with
        which to create the connection. The accepter VPC can belong to another Amazon Web Services account and can be in
        a different Region to the requester VPC. The requester VPC and accepter VPC cannot have overlapping CIDR blocks.
        Limitations and rules apply to a VPC peering connection. For more information, see the VPC peering limitations
        in the VPC Peering Guide. The owner of the accepter VPC must accept the peering request to activate the peering
        connection. The VPC peering connection request expires after 7 days, after which it cannot be accepted or
        rejected. If you create a VPC peering connection request between VPCs with overlapping CIDR blocks, the VPC
        peering connection has a status of failed.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpcPeeringConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVpcPeeringConnectionRequest | ActionCreateVpcPeeringConnectionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_vpc_peering_connection(
        self,
        body: ActionDeleteVpcPeeringConnectionRequest | ActionDeleteVpcPeeringConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a VPC peering connection. Either the owner of the requester VPC or the owner of the accepter VPC can
        delete the VPC peering connection if it's in the active state. The owner of the requester VPC can delete a VPC
        peering connection in the pending-acceptance state. You cannot delete a VPC peering connection that's in the
        failed or rejected state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpcPeeringConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVpcPeeringConnectionRequest | ActionDeleteVpcPeeringConnectionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_vpc_peering_connections(
        self,
        body: ActionDescribeVpcPeeringConnectionsRequest | ActionDescribeVpcPeeringConnectionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your VPC peering connections. The default is to describe all your VPC peering connections.
        Alternatively, you can specify specific VPC peering connection IDs or filter the results to include only the VPC
        peering connections that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcPeeringConnections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpcPeeringConnectionsRequest | ActionDescribeVpcPeeringConnectionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reject_vpc_peering_connection(
        self,
        body: ActionRejectVpcPeeringConnectionRequest | ActionRejectVpcPeeringConnectionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Rejects a VPC peering connection request. The VPC peering connection must be in the pending-acceptance state.
        Use the DescribeVpcPeeringConnections request to view your outstanding VPC peering connection requests. To
        delete an active VPC peering connection, or to delete a VPC peering connection request that you initiated, use
        DeleteVpcPeeringConnection.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectVpcPeeringConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRejectVpcPeeringConnectionRequest | ActionRejectVpcPeeringConnectionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVpcPeeringConnectionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_vpc_peering_connection(
        self,
        body: ActionAcceptVpcPeeringConnectionRequest | ActionAcceptVpcPeeringConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accept a VPC peering connection request. To accept a request, the VPC peering connection must be in the
        pending-acceptance state, and you must be the owner of the peer VPC. Use DescribeVpcPeeringConnections to view
        your outstanding VPC peering connection requests. For an inter-Region VPC peering connection request, you must
        accept the VPC peering connection in the Region of the accepter VPC.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptVpcPeeringConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAcceptVpcPeeringConnectionRequest | ActionAcceptVpcPeeringConnectionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_vpc_peering_connection(
        self,
        body: ActionCreateVpcPeeringConnectionRequest | ActionCreateVpcPeeringConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Requests a VPC peering connection between two VPCs: a requester VPC that you own and an accepter VPC with
        which to create the connection. The accepter VPC can belong to another Amazon Web Services account and can be in
        a different Region to the requester VPC. The requester VPC and accepter VPC cannot have overlapping CIDR blocks.
        Limitations and rules apply to a VPC peering connection. For more information, see the VPC peering limitations
        in the VPC Peering Guide. The owner of the accepter VPC must accept the peering request to activate the peering
        connection. The VPC peering connection request expires after 7 days, after which it cannot be accepted or
        rejected. If you create a VPC peering connection request between VPCs with overlapping CIDR blocks, the VPC
        peering connection has a status of failed.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpcPeeringConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVpcPeeringConnectionRequest | ActionCreateVpcPeeringConnectionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_vpc_peering_connection(
        self,
        body: ActionDeleteVpcPeeringConnectionRequest | ActionDeleteVpcPeeringConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a VPC peering connection. Either the owner of the requester VPC or the owner of the accepter VPC can
        delete the VPC peering connection if it's in the active state. The owner of the requester VPC can delete a VPC
        peering connection in the pending-acceptance state. You cannot delete a VPC peering connection that's in the
        failed or rejected state.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpcPeeringConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVpcPeeringConnectionRequest | ActionDeleteVpcPeeringConnectionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_vpc_peering_connections(
        self,
        body: ActionDescribeVpcPeeringConnectionsRequest | ActionDescribeVpcPeeringConnectionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your VPC peering connections. The default is to describe all your VPC peering connections.
        Alternatively, you can specify specific VPC peering connection IDs or filter the results to include only the VPC
        peering connections that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcPeeringConnections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpcPeeringConnectionsRequest | ActionDescribeVpcPeeringConnectionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reject_vpc_peering_connection(
        self,
        body: ActionRejectVpcPeeringConnectionRequest | ActionRejectVpcPeeringConnectionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Rejects a VPC peering connection request. The VPC peering connection must be in the pending-acceptance state.
        Use the DescribeVpcPeeringConnections request to view your outstanding VPC peering connection requests. To
        delete an active VPC peering connection, or to delete a VPC peering connection request that you initiated, use
        DeleteVpcPeeringConnection.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectVpcPeeringConnection"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRejectVpcPeeringConnectionRequest | ActionRejectVpcPeeringConnectionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
