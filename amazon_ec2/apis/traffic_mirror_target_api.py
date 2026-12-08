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
from ..models.action_create_traffic_mirror_target_request import (
    ActionCreateTrafficMirrorTargetRequest,
    ActionCreateTrafficMirrorTargetRequestDict,
)
from ..models.action_delete_traffic_mirror_target_request import (
    ActionDeleteTrafficMirrorTargetRequest,
    ActionDeleteTrafficMirrorTargetRequestDict,
)
from ..models.action_describe_traffic_mirror_targets_request import (
    ActionDescribeTrafficMirrorTargetsRequest,
    ActionDescribeTrafficMirrorTargetsRequestDict,
)
from ..server.server import Server


class TrafficMirrorTargetApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrafficMirrorTargetApiWithRawResponse(client, server, auth)

    def create_traffic_mirror_target(
        self,
        body: ActionCreateTrafficMirrorTargetRequest | ActionCreateTrafficMirrorTargetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a target for your Traffic Mirror session. A Traffic Mirror target is the destination for mirrored
        traffic. The Traffic Mirror source and the Traffic Mirror target (monitoring appliances) can be in the same VPC,
        or in different VPCs connected via VPC peering or a transit gateway. A Traffic Mirror target can be a network
        interface, a Network Load Balancer, or a Gateway Load Balancer endpoint. To use the target in a Traffic Mirror
        session, use CreateTrafficMirrorSession.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_traffic_mirror_target(body, request_options=request_options))

    def delete_traffic_mirror_target(
        self,
        body: ActionDeleteTrafficMirrorTargetRequest | ActionDeleteTrafficMirrorTargetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Traffic Mirror target. You cannot delete a Traffic Mirror target that is in use by a
        Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_traffic_mirror_target(body, request_options=request_options))

    def describe_traffic_mirror_targets(
        self,
        body: ActionDescribeTrafficMirrorTargetsRequest | ActionDescribeTrafficMirrorTargetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Information about one or more Traffic Mirror targets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_traffic_mirror_targets(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TrafficMirrorTargetApiWithRawResponse:
        return self._with_raw_response


class AsyncTrafficMirrorTargetApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrafficMirrorTargetApiWithRawResponse(client, server, auth)

    async def create_traffic_mirror_target(
        self,
        body: ActionCreateTrafficMirrorTargetRequest | ActionCreateTrafficMirrorTargetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a target for your Traffic Mirror session. A Traffic Mirror target is the destination for mirrored
        traffic. The Traffic Mirror source and the Traffic Mirror target (monitoring appliances) can be in the same VPC,
        or in different VPCs connected via VPC peering or a transit gateway. A Traffic Mirror target can be a network
        interface, a Network Load Balancer, or a Gateway Load Balancer endpoint. To use the target in a Traffic Mirror
        session, use CreateTrafficMirrorSession.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_traffic_mirror_target(body, request_options=request_options))

    async def delete_traffic_mirror_target(
        self,
        body: ActionDeleteTrafficMirrorTargetRequest | ActionDeleteTrafficMirrorTargetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Traffic Mirror target. You cannot delete a Traffic Mirror target that is in use by a
        Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_traffic_mirror_target(body, request_options=request_options))

    async def describe_traffic_mirror_targets(
        self,
        body: ActionDescribeTrafficMirrorTargetsRequest | ActionDescribeTrafficMirrorTargetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Information about one or more Traffic Mirror targets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_traffic_mirror_targets(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTrafficMirrorTargetApiWithRawResponse:
        return self._with_raw_response


class TrafficMirrorTargetApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_traffic_mirror_target(
        self,
        body: ActionCreateTrafficMirrorTargetRequest | ActionCreateTrafficMirrorTargetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a target for your Traffic Mirror session. A Traffic Mirror target is the destination for mirrored
        traffic. The Traffic Mirror source and the Traffic Mirror target (monitoring appliances) can be in the same VPC,
        or in different VPCs connected via VPC peering or a transit gateway. A Traffic Mirror target can be a network
        interface, a Network Load Balancer, or a Gateway Load Balancer endpoint. To use the target in a Traffic Mirror
        session, use CreateTrafficMirrorSession.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTrafficMirrorTarget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTrafficMirrorTargetRequest | ActionCreateTrafficMirrorTargetRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_traffic_mirror_target(
        self,
        body: ActionDeleteTrafficMirrorTargetRequest | ActionDeleteTrafficMirrorTargetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Traffic Mirror target. You cannot delete a Traffic Mirror target that is in use by a
        Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTrafficMirrorTarget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTrafficMirrorTargetRequest | ActionDeleteTrafficMirrorTargetRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_traffic_mirror_targets(
        self,
        body: ActionDescribeTrafficMirrorTargetsRequest | ActionDescribeTrafficMirrorTargetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Information about one or more Traffic Mirror targets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrafficMirrorTargets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrafficMirrorTargetsRequest | ActionDescribeTrafficMirrorTargetsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTrafficMirrorTargetApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_traffic_mirror_target(
        self,
        body: ActionCreateTrafficMirrorTargetRequest | ActionCreateTrafficMirrorTargetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a target for your Traffic Mirror session. A Traffic Mirror target is the destination for mirrored
        traffic. The Traffic Mirror source and the Traffic Mirror target (monitoring appliances) can be in the same VPC,
        or in different VPCs connected via VPC peering or a transit gateway. A Traffic Mirror target can be a network
        interface, a Network Load Balancer, or a Gateway Load Balancer endpoint. To use the target in a Traffic Mirror
        session, use CreateTrafficMirrorSession.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTrafficMirrorTarget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTrafficMirrorTargetRequest | ActionCreateTrafficMirrorTargetRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_traffic_mirror_target(
        self,
        body: ActionDeleteTrafficMirrorTargetRequest | ActionDeleteTrafficMirrorTargetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Traffic Mirror target. You cannot delete a Traffic Mirror target that is in use by a
        Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTrafficMirrorTarget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTrafficMirrorTargetRequest | ActionDeleteTrafficMirrorTargetRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_traffic_mirror_targets(
        self,
        body: ActionDescribeTrafficMirrorTargetsRequest | ActionDescribeTrafficMirrorTargetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Information about one or more Traffic Mirror targets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrafficMirrorTargets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrafficMirrorTargetsRequest | ActionDescribeTrafficMirrorTargetsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
