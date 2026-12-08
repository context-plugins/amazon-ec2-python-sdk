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
from ..models.action_create_traffic_mirror_filter_rule_request import (
    ActionCreateTrafficMirrorFilterRuleRequest,
    ActionCreateTrafficMirrorFilterRuleRequestDict,
)
from ..models.action_delete_traffic_mirror_filter_rule_request import (
    ActionDeleteTrafficMirrorFilterRuleRequest,
    ActionDeleteTrafficMirrorFilterRuleRequestDict,
)
from ..models.action_describe_traffic_mirror_filter_rules_request import (
    ActionDescribeTrafficMirrorFilterRulesRequest,
    ActionDescribeTrafficMirrorFilterRulesRequestDict,
)
from ..models.action_modify_traffic_mirror_filter_rule_request import (
    ActionModifyTrafficMirrorFilterRuleRequest,
    ActionModifyTrafficMirrorFilterRuleRequestDict,
)
from ..server.server import Server


class TrafficMirrorFilterRuleApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrafficMirrorFilterRuleApiWithRawResponse(client, server, auth)

    def create_traffic_mirror_filter_rule(
        self,
        body: ActionCreateTrafficMirrorFilterRuleRequest | ActionCreateTrafficMirrorFilterRuleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Traffic Mirror filter rule. A Traffic Mirror rule defines the Traffic Mirror source traffic to
        mirror. You need the Traffic Mirror filter ID when you create the rule.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_traffic_mirror_filter_rule(body, request_options=request_options))

    def delete_traffic_mirror_filter_rule(
        self,
        body: ActionDeleteTrafficMirrorFilterRuleRequest | ActionDeleteTrafficMirrorFilterRuleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Traffic Mirror rule.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_traffic_mirror_filter_rule(body, request_options=request_options))

    def describe_traffic_mirror_filter_rules(
        self,
        body: ActionDescribeTrafficMirrorFilterRulesRequest | ActionDescribeTrafficMirrorFilterRulesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describe traffic mirror filters that determine the traffic that is mirrored.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_traffic_mirror_filter_rules(body, request_options=request_options)
        )

    def modify_traffic_mirror_filter_rule(
        self,
        body: ActionModifyTrafficMirrorFilterRuleRequest | ActionModifyTrafficMirrorFilterRuleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified Traffic Mirror rule. DestinationCidrBlock and SourceCidrBlock must both be an IPv4
        range or an IPv6 range.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_traffic_mirror_filter_rule(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TrafficMirrorFilterRuleApiWithRawResponse:
        return self._with_raw_response


class AsyncTrafficMirrorFilterRuleApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrafficMirrorFilterRuleApiWithRawResponse(client, server, auth)

    async def create_traffic_mirror_filter_rule(
        self,
        body: ActionCreateTrafficMirrorFilterRuleRequest | ActionCreateTrafficMirrorFilterRuleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Traffic Mirror filter rule. A Traffic Mirror rule defines the Traffic Mirror source traffic to
        mirror. You need the Traffic Mirror filter ID when you create the rule.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_traffic_mirror_filter_rule(body, request_options=request_options)
        )

    async def delete_traffic_mirror_filter_rule(
        self,
        body: ActionDeleteTrafficMirrorFilterRuleRequest | ActionDeleteTrafficMirrorFilterRuleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Traffic Mirror rule.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_traffic_mirror_filter_rule(body, request_options=request_options)
        )

    async def describe_traffic_mirror_filter_rules(
        self,
        body: ActionDescribeTrafficMirrorFilterRulesRequest | ActionDescribeTrafficMirrorFilterRulesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describe traffic mirror filters that determine the traffic that is mirrored.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_traffic_mirror_filter_rules(body, request_options=request_options)
        )

    async def modify_traffic_mirror_filter_rule(
        self,
        body: ActionModifyTrafficMirrorFilterRuleRequest | ActionModifyTrafficMirrorFilterRuleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified Traffic Mirror rule. DestinationCidrBlock and SourceCidrBlock must both be an IPv4
        range or an IPv6 range.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_traffic_mirror_filter_rule(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTrafficMirrorFilterRuleApiWithRawResponse:
        return self._with_raw_response


class TrafficMirrorFilterRuleApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_traffic_mirror_filter_rule(
        self,
        body: ActionCreateTrafficMirrorFilterRuleRequest | ActionCreateTrafficMirrorFilterRuleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Traffic Mirror filter rule. A Traffic Mirror rule defines the Traffic Mirror source traffic to
        mirror. You need the Traffic Mirror filter ID when you create the rule.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTrafficMirrorFilterRule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTrafficMirrorFilterRuleRequest | ActionCreateTrafficMirrorFilterRuleRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_traffic_mirror_filter_rule(
        self,
        body: ActionDeleteTrafficMirrorFilterRuleRequest | ActionDeleteTrafficMirrorFilterRuleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Traffic Mirror rule.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTrafficMirrorFilterRule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTrafficMirrorFilterRuleRequest | ActionDeleteTrafficMirrorFilterRuleRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_traffic_mirror_filter_rules(
        self,
        body: ActionDescribeTrafficMirrorFilterRulesRequest | ActionDescribeTrafficMirrorFilterRulesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describe traffic mirror filters that determine the traffic that is mirrored.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrafficMirrorFilterRules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeTrafficMirrorFilterRulesRequest | ActionDescribeTrafficMirrorFilterRulesRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_traffic_mirror_filter_rule(
        self,
        body: ActionModifyTrafficMirrorFilterRuleRequest | ActionModifyTrafficMirrorFilterRuleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified Traffic Mirror rule. DestinationCidrBlock and SourceCidrBlock must both be an IPv4
        range or an IPv6 range.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTrafficMirrorFilterRule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyTrafficMirrorFilterRuleRequest | ActionModifyTrafficMirrorFilterRuleRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTrafficMirrorFilterRuleApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_traffic_mirror_filter_rule(
        self,
        body: ActionCreateTrafficMirrorFilterRuleRequest | ActionCreateTrafficMirrorFilterRuleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Traffic Mirror filter rule. A Traffic Mirror rule defines the Traffic Mirror source traffic to
        mirror. You need the Traffic Mirror filter ID when you create the rule.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTrafficMirrorFilterRule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateTrafficMirrorFilterRuleRequest | ActionCreateTrafficMirrorFilterRuleRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_traffic_mirror_filter_rule(
        self,
        body: ActionDeleteTrafficMirrorFilterRuleRequest | ActionDeleteTrafficMirrorFilterRuleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Traffic Mirror rule.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTrafficMirrorFilterRule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteTrafficMirrorFilterRuleRequest | ActionDeleteTrafficMirrorFilterRuleRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_traffic_mirror_filter_rules(
        self,
        body: ActionDescribeTrafficMirrorFilterRulesRequest | ActionDescribeTrafficMirrorFilterRulesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describe traffic mirror filters that determine the traffic that is mirrored.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrafficMirrorFilterRules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeTrafficMirrorFilterRulesRequest | ActionDescribeTrafficMirrorFilterRulesRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_traffic_mirror_filter_rule(
        self,
        body: ActionModifyTrafficMirrorFilterRuleRequest | ActionModifyTrafficMirrorFilterRuleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified Traffic Mirror rule. DestinationCidrBlock and SourceCidrBlock must both be an IPv4
        range or an IPv6 range.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTrafficMirrorFilterRule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyTrafficMirrorFilterRuleRequest | ActionModifyTrafficMirrorFilterRuleRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
