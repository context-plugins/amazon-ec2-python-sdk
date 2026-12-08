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
from ..models.action_create_traffic_mirror_session_request import (
    ActionCreateTrafficMirrorSessionRequest,
    ActionCreateTrafficMirrorSessionRequestDict,
)
from ..models.action_delete_traffic_mirror_session_request import (
    ActionDeleteTrafficMirrorSessionRequest,
    ActionDeleteTrafficMirrorSessionRequestDict,
)
from ..models.action_describe_traffic_mirror_sessions_request import (
    ActionDescribeTrafficMirrorSessionsRequest,
    ActionDescribeTrafficMirrorSessionsRequestDict,
)
from ..models.action_modify_traffic_mirror_session_request import (
    ActionModifyTrafficMirrorSessionRequest,
    ActionModifyTrafficMirrorSessionRequestDict,
)
from ..server.server import Server


class TrafficMirrorSessionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrafficMirrorSessionApiWithRawResponse(client, server, auth)

    def create_traffic_mirror_session(
        self,
        body: ActionCreateTrafficMirrorSessionRequest | ActionCreateTrafficMirrorSessionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Traffic Mirror session. A Traffic Mirror session actively copies packets from a Traffic Mirror
        source to a Traffic Mirror target. Create a filter, and then assign it to the session to define a subset of the
        traffic to mirror, for example all TCP traffic. The Traffic Mirror source and the Traffic Mirror target
        (monitoring appliances) can be in the same VPC, or in a different VPC connected via VPC peering or a transit
        gateway. By default, no traffic is mirrored. Use CreateTrafficMirrorFilter to create filter rules that specify
        the traffic to mirror.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_traffic_mirror_session(body, request_options=request_options))

    def delete_traffic_mirror_session(
        self,
        body: ActionDeleteTrafficMirrorSessionRequest | ActionDeleteTrafficMirrorSessionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_traffic_mirror_session(body, request_options=request_options))

    def describe_traffic_mirror_sessions(
        self,
        body: ActionDescribeTrafficMirrorSessionsRequest | ActionDescribeTrafficMirrorSessionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Traffic Mirror sessions. By default, all Traffic Mirror sessions are described.
        Alternatively, you can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_traffic_mirror_sessions(body, request_options=request_options))

    def modify_traffic_mirror_session(
        self,
        body: ActionModifyTrafficMirrorSessionRequest | ActionModifyTrafficMirrorSessionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_traffic_mirror_session(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TrafficMirrorSessionApiWithRawResponse:
        return self._with_raw_response


class AsyncTrafficMirrorSessionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrafficMirrorSessionApiWithRawResponse(client, server, auth)

    async def create_traffic_mirror_session(
        self,
        body: ActionCreateTrafficMirrorSessionRequest | ActionCreateTrafficMirrorSessionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Traffic Mirror session. A Traffic Mirror session actively copies packets from a Traffic Mirror
        source to a Traffic Mirror target. Create a filter, and then assign it to the session to define a subset of the
        traffic to mirror, for example all TCP traffic. The Traffic Mirror source and the Traffic Mirror target
        (monitoring appliances) can be in the same VPC, or in a different VPC connected via VPC peering or a transit
        gateway. By default, no traffic is mirrored. Use CreateTrafficMirrorFilter to create filter rules that specify
        the traffic to mirror.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_traffic_mirror_session(body, request_options=request_options)
        )

    async def delete_traffic_mirror_session(
        self,
        body: ActionDeleteTrafficMirrorSessionRequest | ActionDeleteTrafficMirrorSessionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_traffic_mirror_session(body, request_options=request_options)
        )

    async def describe_traffic_mirror_sessions(
        self,
        body: ActionDescribeTrafficMirrorSessionsRequest | ActionDescribeTrafficMirrorSessionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Traffic Mirror sessions. By default, all Traffic Mirror sessions are described.
        Alternatively, you can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_traffic_mirror_sessions(body, request_options=request_options)
        )

    async def modify_traffic_mirror_session(
        self,
        body: ActionModifyTrafficMirrorSessionRequest | ActionModifyTrafficMirrorSessionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_traffic_mirror_session(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTrafficMirrorSessionApiWithRawResponse:
        return self._with_raw_response


class TrafficMirrorSessionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_traffic_mirror_session(
        self,
        body: ActionCreateTrafficMirrorSessionRequest | ActionCreateTrafficMirrorSessionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Traffic Mirror session. A Traffic Mirror session actively copies packets from a Traffic Mirror
        source to a Traffic Mirror target. Create a filter, and then assign it to the session to define a subset of the
        traffic to mirror, for example all TCP traffic. The Traffic Mirror source and the Traffic Mirror target
        (monitoring appliances) can be in the same VPC, or in a different VPC connected via VPC peering or a transit
        gateway. By default, no traffic is mirrored. Use CreateTrafficMirrorFilter to create filter rules that specify
        the traffic to mirror.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTrafficMirrorSession"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTrafficMirrorSessionRequest | ActionCreateTrafficMirrorSessionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_traffic_mirror_session(
        self,
        body: ActionDeleteTrafficMirrorSessionRequest | ActionDeleteTrafficMirrorSessionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTrafficMirrorSession"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTrafficMirrorSessionRequest | ActionDeleteTrafficMirrorSessionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_traffic_mirror_sessions(
        self,
        body: ActionDescribeTrafficMirrorSessionsRequest | ActionDescribeTrafficMirrorSessionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Traffic Mirror sessions. By default, all Traffic Mirror sessions are described.
        Alternatively, you can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrafficMirrorSessions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrafficMirrorSessionsRequest | ActionDescribeTrafficMirrorSessionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_traffic_mirror_session(
        self,
        body: ActionModifyTrafficMirrorSessionRequest | ActionModifyTrafficMirrorSessionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTrafficMirrorSession"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyTrafficMirrorSessionRequest | ActionModifyTrafficMirrorSessionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTrafficMirrorSessionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_traffic_mirror_session(
        self,
        body: ActionCreateTrafficMirrorSessionRequest | ActionCreateTrafficMirrorSessionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Traffic Mirror session. A Traffic Mirror session actively copies packets from a Traffic Mirror
        source to a Traffic Mirror target. Create a filter, and then assign it to the session to define a subset of the
        traffic to mirror, for example all TCP traffic. The Traffic Mirror source and the Traffic Mirror target
        (monitoring appliances) can be in the same VPC, or in a different VPC connected via VPC peering or a transit
        gateway. By default, no traffic is mirrored. Use CreateTrafficMirrorFilter to create filter rules that specify
        the traffic to mirror.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTrafficMirrorSession"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTrafficMirrorSessionRequest | ActionCreateTrafficMirrorSessionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_traffic_mirror_session(
        self,
        body: ActionDeleteTrafficMirrorSessionRequest | ActionDeleteTrafficMirrorSessionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTrafficMirrorSession"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTrafficMirrorSessionRequest | ActionDeleteTrafficMirrorSessionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_traffic_mirror_sessions(
        self,
        body: ActionDescribeTrafficMirrorSessionsRequest | ActionDescribeTrafficMirrorSessionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Traffic Mirror sessions. By default, all Traffic Mirror sessions are described.
        Alternatively, you can filter the results.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrafficMirrorSessions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrafficMirrorSessionsRequest | ActionDescribeTrafficMirrorSessionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_traffic_mirror_session(
        self,
        body: ActionModifyTrafficMirrorSessionRequest | ActionModifyTrafficMirrorSessionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTrafficMirrorSession"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyTrafficMirrorSessionRequest | ActionModifyTrafficMirrorSessionRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
