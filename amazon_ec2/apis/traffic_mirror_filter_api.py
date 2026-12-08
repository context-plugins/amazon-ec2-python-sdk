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
from ..models.action_create_traffic_mirror_filter_request import (
    ActionCreateTrafficMirrorFilterRequest,
    ActionCreateTrafficMirrorFilterRequestDict,
)
from ..models.action_delete_traffic_mirror_filter_request import (
    ActionDeleteTrafficMirrorFilterRequest,
    ActionDeleteTrafficMirrorFilterRequestDict,
)
from ..models.action_describe_traffic_mirror_filters_request import (
    ActionDescribeTrafficMirrorFiltersRequest,
    ActionDescribeTrafficMirrorFiltersRequestDict,
)
from ..server.server import Server


class TrafficMirrorFilterApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrafficMirrorFilterApiWithRawResponse(client, server, auth)

    def create_traffic_mirror_filter(
        self,
        body: ActionCreateTrafficMirrorFilterRequest | ActionCreateTrafficMirrorFilterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Traffic Mirror filter. A Traffic Mirror filter is a set of rules that defines the traffic to
        mirror. By default, no traffic is mirrored. To mirror traffic, use CreateTrafficMirrorFilterRule to add Traffic
        Mirror rules to the filter. The rules you add define what traffic gets mirrored. You can also use
        ModifyTrafficMirrorFilterNetworkServices to mirror supported network services.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_traffic_mirror_filter(body, request_options=request_options))

    def delete_traffic_mirror_filter(
        self,
        body: ActionDeleteTrafficMirrorFilterRequest | ActionDeleteTrafficMirrorFilterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Traffic Mirror filter. You cannot delete a Traffic Mirror filter that is in use by a
        Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_traffic_mirror_filter(body, request_options=request_options))

    def describe_traffic_mirror_filters(
        self,
        body: ActionDescribeTrafficMirrorFiltersRequest | ActionDescribeTrafficMirrorFiltersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Traffic Mirror filters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_traffic_mirror_filters(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TrafficMirrorFilterApiWithRawResponse:
        return self._with_raw_response


class AsyncTrafficMirrorFilterApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrafficMirrorFilterApiWithRawResponse(client, server, auth)

    async def create_traffic_mirror_filter(
        self,
        body: ActionCreateTrafficMirrorFilterRequest | ActionCreateTrafficMirrorFilterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Traffic Mirror filter. A Traffic Mirror filter is a set of rules that defines the traffic to
        mirror. By default, no traffic is mirrored. To mirror traffic, use CreateTrafficMirrorFilterRule to add Traffic
        Mirror rules to the filter. The rules you add define what traffic gets mirrored. You can also use
        ModifyTrafficMirrorFilterNetworkServices to mirror supported network services.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_traffic_mirror_filter(body, request_options=request_options))

    async def delete_traffic_mirror_filter(
        self,
        body: ActionDeleteTrafficMirrorFilterRequest | ActionDeleteTrafficMirrorFilterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Traffic Mirror filter. You cannot delete a Traffic Mirror filter that is in use by a
        Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_traffic_mirror_filter(body, request_options=request_options))

    async def describe_traffic_mirror_filters(
        self,
        body: ActionDescribeTrafficMirrorFiltersRequest | ActionDescribeTrafficMirrorFiltersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more Traffic Mirror filters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_traffic_mirror_filters(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTrafficMirrorFilterApiWithRawResponse:
        return self._with_raw_response


class TrafficMirrorFilterApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_traffic_mirror_filter(
        self,
        body: ActionCreateTrafficMirrorFilterRequest | ActionCreateTrafficMirrorFilterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Traffic Mirror filter. A Traffic Mirror filter is a set of rules that defines the traffic to
        mirror. By default, no traffic is mirrored. To mirror traffic, use CreateTrafficMirrorFilterRule to add Traffic
        Mirror rules to the filter. The rules you add define what traffic gets mirrored. You can also use
        ModifyTrafficMirrorFilterNetworkServices to mirror supported network services.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTrafficMirrorFilter"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTrafficMirrorFilterRequest | ActionCreateTrafficMirrorFilterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_traffic_mirror_filter(
        self,
        body: ActionDeleteTrafficMirrorFilterRequest | ActionDeleteTrafficMirrorFilterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Traffic Mirror filter. You cannot delete a Traffic Mirror filter that is in use by a
        Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTrafficMirrorFilter"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTrafficMirrorFilterRequest | ActionDeleteTrafficMirrorFilterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_traffic_mirror_filters(
        self,
        body: ActionDescribeTrafficMirrorFiltersRequest | ActionDescribeTrafficMirrorFiltersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Traffic Mirror filters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrafficMirrorFilters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrafficMirrorFiltersRequest | ActionDescribeTrafficMirrorFiltersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTrafficMirrorFilterApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_traffic_mirror_filter(
        self,
        body: ActionCreateTrafficMirrorFilterRequest | ActionCreateTrafficMirrorFilterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Traffic Mirror filter. A Traffic Mirror filter is a set of rules that defines the traffic to
        mirror. By default, no traffic is mirrored. To mirror traffic, use CreateTrafficMirrorFilterRule to add Traffic
        Mirror rules to the filter. The rules you add define what traffic gets mirrored. You can also use
        ModifyTrafficMirrorFilterNetworkServices to mirror supported network services.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTrafficMirrorFilter"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTrafficMirrorFilterRequest | ActionCreateTrafficMirrorFilterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_traffic_mirror_filter(
        self,
        body: ActionDeleteTrafficMirrorFilterRequest | ActionDeleteTrafficMirrorFilterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Traffic Mirror filter. You cannot delete a Traffic Mirror filter that is in use by a
        Traffic Mirror session.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTrafficMirrorFilter"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTrafficMirrorFilterRequest | ActionDeleteTrafficMirrorFilterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_traffic_mirror_filters(
        self,
        body: ActionDescribeTrafficMirrorFiltersRequest | ActionDescribeTrafficMirrorFiltersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more Traffic Mirror filters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrafficMirrorFilters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrafficMirrorFiltersRequest | ActionDescribeTrafficMirrorFiltersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
