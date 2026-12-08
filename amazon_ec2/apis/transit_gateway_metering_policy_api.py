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
from ..models.action_create_transit_gateway_metering_policy_request import (
    ActionCreateTransitGatewayMeteringPolicyRequest,
    ActionCreateTransitGatewayMeteringPolicyRequestDict,
)
from ..models.action_delete_transit_gateway_metering_policy_request import (
    ActionDeleteTransitGatewayMeteringPolicyRequest,
    ActionDeleteTransitGatewayMeteringPolicyRequestDict,
)
from ..models.action_describe_transit_gateway_metering_policies_request import (
    ActionDescribeTransitGatewayMeteringPoliciesRequest,
    ActionDescribeTransitGatewayMeteringPoliciesRequestDict,
)
from ..models.action_modify_transit_gateway_metering_policy_request import (
    ActionModifyTransitGatewayMeteringPolicyRequest,
    ActionModifyTransitGatewayMeteringPolicyRequestDict,
)
from ..server.server import Server


class TransitGatewayMeteringPolicyApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransitGatewayMeteringPolicyApiWithRawResponse(client, server, auth)

    def create_transit_gateway_metering_policy(
        self,
        body: ActionCreateTransitGatewayMeteringPolicyRequest | ActionCreateTransitGatewayMeteringPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a metering policy for a transit gateway to track and measure network traffic.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_transit_gateway_metering_policy(body, request_options=request_options)
        )

    def delete_transit_gateway_metering_policy(
        self,
        body: ActionDeleteTransitGatewayMeteringPolicyRequest | ActionDeleteTransitGatewayMeteringPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_transit_gateway_metering_policy(body, request_options=request_options)
        )

    def describe_transit_gateway_metering_policies(
        self,
        body: (
            ActionDescribeTransitGatewayMeteringPoliciesRequest
            | ActionDescribeTransitGatewayMeteringPoliciesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more transit gateway metering policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_transit_gateway_metering_policies(body, request_options=request_options)
        )

    def modify_transit_gateway_metering_policy(
        self,
        body: ActionModifyTransitGatewayMeteringPolicyRequest | ActionModifyTransitGatewayMeteringPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_transit_gateway_metering_policy(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TransitGatewayMeteringPolicyApiWithRawResponse:
        return self._with_raw_response


class AsyncTransitGatewayMeteringPolicyApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransitGatewayMeteringPolicyApiWithRawResponse(client, server, auth)

    async def create_transit_gateway_metering_policy(
        self,
        body: ActionCreateTransitGatewayMeteringPolicyRequest | ActionCreateTransitGatewayMeteringPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a metering policy for a transit gateway to track and measure network traffic.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_transit_gateway_metering_policy(body, request_options=request_options)
        )

    async def delete_transit_gateway_metering_policy(
        self,
        body: ActionDeleteTransitGatewayMeteringPolicyRequest | ActionDeleteTransitGatewayMeteringPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_transit_gateway_metering_policy(body, request_options=request_options)
        )

    async def describe_transit_gateway_metering_policies(
        self,
        body: (
            ActionDescribeTransitGatewayMeteringPoliciesRequest
            | ActionDescribeTransitGatewayMeteringPoliciesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more transit gateway metering policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_transit_gateway_metering_policies(
                body, request_options=request_options
            ),
        )

    async def modify_transit_gateway_metering_policy(
        self,
        body: ActionModifyTransitGatewayMeteringPolicyRequest | ActionModifyTransitGatewayMeteringPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_transit_gateway_metering_policy(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTransitGatewayMeteringPolicyApiWithRawResponse:
        return self._with_raw_response


class TransitGatewayMeteringPolicyApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_transit_gateway_metering_policy(
        self,
        body: ActionCreateTransitGatewayMeteringPolicyRequest | ActionCreateTransitGatewayMeteringPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a metering policy for a transit gateway to track and measure network traffic.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayMeteringPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayMeteringPolicyRequest
                        | ActionCreateTransitGatewayMeteringPolicyRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_transit_gateway_metering_policy(
        self,
        body: ActionDeleteTransitGatewayMeteringPolicyRequest | ActionDeleteTransitGatewayMeteringPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayMeteringPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayMeteringPolicyRequest
                        | ActionDeleteTransitGatewayMeteringPolicyRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_transit_gateway_metering_policies(
        self,
        body: (
            ActionDescribeTransitGatewayMeteringPoliciesRequest
            | ActionDescribeTransitGatewayMeteringPoliciesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more transit gateway metering policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayMeteringPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayMeteringPoliciesRequest
                        | ActionDescribeTransitGatewayMeteringPoliciesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_transit_gateway_metering_policy(
        self,
        body: ActionModifyTransitGatewayMeteringPolicyRequest | ActionModifyTransitGatewayMeteringPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTransitGatewayMeteringPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyTransitGatewayMeteringPolicyRequest
                        | ActionModifyTransitGatewayMeteringPolicyRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTransitGatewayMeteringPolicyApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_transit_gateway_metering_policy(
        self,
        body: ActionCreateTransitGatewayMeteringPolicyRequest | ActionCreateTransitGatewayMeteringPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a metering policy for a transit gateway to track and measure network traffic.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTransitGatewayMeteringPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateTransitGatewayMeteringPolicyRequest
                        | ActionCreateTransitGatewayMeteringPolicyRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_transit_gateway_metering_policy(
        self,
        body: ActionDeleteTransitGatewayMeteringPolicyRequest | ActionDeleteTransitGatewayMeteringPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTransitGatewayMeteringPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteTransitGatewayMeteringPolicyRequest
                        | ActionDeleteTransitGatewayMeteringPolicyRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_transit_gateway_metering_policies(
        self,
        body: (
            ActionDescribeTransitGatewayMeteringPoliciesRequest
            | ActionDescribeTransitGatewayMeteringPoliciesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more transit gateway metering policies.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTransitGatewayMeteringPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeTransitGatewayMeteringPoliciesRequest
                        | ActionDescribeTransitGatewayMeteringPoliciesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_transit_gateway_metering_policy(
        self,
        body: ActionModifyTransitGatewayMeteringPolicyRequest | ActionModifyTransitGatewayMeteringPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a transit gateway metering policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTransitGatewayMeteringPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyTransitGatewayMeteringPolicyRequest
                        | ActionModifyTransitGatewayMeteringPolicyRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
