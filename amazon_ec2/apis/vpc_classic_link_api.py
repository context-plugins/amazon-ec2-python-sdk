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
from ..models.action_describe_vpc_classic_link_request import (
    ActionDescribeVpcClassicLinkRequest,
    ActionDescribeVpcClassicLinkRequestDict,
)
from ..models.action_disable_vpc_classic_link_request import (
    ActionDisableVpcClassicLinkRequest,
    ActionDisableVpcClassicLinkRequestDict,
)
from ..models.action_enable_vpc_classic_link_request import (
    ActionEnableVpcClassicLinkRequest,
    ActionEnableVpcClassicLinkRequestDict,
)
from ..server.server import Server


class VpcClassicLinkApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpcClassicLinkApiWithRawResponse(client, server, auth)

    def describe_vpc_classic_link(
        self,
        body: ActionDescribeVpcClassicLinkRequest | ActionDescribeVpcClassicLinkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This action is deprecated. Describes the ClassicLink status of the specified VPCs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_vpc_classic_link(body, request_options=request_options))

    def disable_vpc_classic_link(
        self,
        body: ActionDisableVpcClassicLinkRequest | ActionDisableVpcClassicLinkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This action is deprecated. Disables ClassicLink for a VPC. You cannot disable ClassicLink for a VPC that has
        EC2-Classic instances linked to it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_vpc_classic_link(body, request_options=request_options))

    def enable_vpc_classic_link(
        self,
        body: ActionEnableVpcClassicLinkRequest | ActionEnableVpcClassicLinkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This action is deprecated. Enables a VPC for ClassicLink. You can then link EC2-Classic instances to your
        ClassicLink-enabled VPC to allow communication over private IP addresses. You cannot enable your VPC for
        ClassicLink if any of your VPC route tables have existing routes for address ranges within the 10.0.0.0/8 IP
        address range, excluding local routes for VPCs in the 10.0.0.0/16 and 10.1.0.0/16 IP address ranges.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_vpc_classic_link(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VpcClassicLinkApiWithRawResponse:
        return self._with_raw_response


class AsyncVpcClassicLinkApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpcClassicLinkApiWithRawResponse(client, server, auth)

    async def describe_vpc_classic_link(
        self,
        body: ActionDescribeVpcClassicLinkRequest | ActionDescribeVpcClassicLinkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This action is deprecated. Describes the ClassicLink status of the specified VPCs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_vpc_classic_link(body, request_options=request_options))

    async def disable_vpc_classic_link(
        self,
        body: ActionDisableVpcClassicLinkRequest | ActionDisableVpcClassicLinkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This action is deprecated. Disables ClassicLink for a VPC. You cannot disable ClassicLink for a VPC that has
        EC2-Classic instances linked to it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disable_vpc_classic_link(body, request_options=request_options))

    async def enable_vpc_classic_link(
        self,
        body: ActionEnableVpcClassicLinkRequest | ActionEnableVpcClassicLinkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This action is deprecated. Enables a VPC for ClassicLink. You can then link EC2-Classic instances to your
        ClassicLink-enabled VPC to allow communication over private IP addresses. You cannot enable your VPC for
        ClassicLink if any of your VPC route tables have existing routes for address ranges within the 10.0.0.0/8 IP
        address range, excluding local routes for VPCs in the 10.0.0.0/16 and 10.1.0.0/16 IP address ranges.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_vpc_classic_link(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncVpcClassicLinkApiWithRawResponse:
        return self._with_raw_response


class VpcClassicLinkApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_vpc_classic_link(
        self,
        body: ActionDescribeVpcClassicLinkRequest | ActionDescribeVpcClassicLinkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This action is deprecated. Describes the ClassicLink status of the specified VPCs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcClassicLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpcClassicLinkRequest | ActionDescribeVpcClassicLinkRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disable_vpc_classic_link(
        self,
        body: ActionDisableVpcClassicLinkRequest | ActionDisableVpcClassicLinkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This action is deprecated. Disables ClassicLink for a VPC. You cannot disable ClassicLink for a VPC that has
        EC2-Classic instances linked to it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableVpcClassicLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableVpcClassicLinkRequest | ActionDisableVpcClassicLinkRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def enable_vpc_classic_link(
        self,
        body: ActionEnableVpcClassicLinkRequest | ActionEnableVpcClassicLinkRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This action is deprecated. Enables a VPC for ClassicLink. You can then link EC2-Classic instances to your
        ClassicLink-enabled VPC to allow communication over private IP addresses. You cannot enable your VPC for
        ClassicLink if any of your VPC route tables have existing routes for address ranges within the 10.0.0.0/8 IP
        address range, excluding local routes for VPCs in the 10.0.0.0/16 and 10.1.0.0/16 IP address ranges.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableVpcClassicLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableVpcClassicLinkRequest | ActionEnableVpcClassicLinkRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVpcClassicLinkApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_vpc_classic_link(
        self,
        body: ActionDescribeVpcClassicLinkRequest | ActionDescribeVpcClassicLinkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This action is deprecated. Describes the ClassicLink status of the specified VPCs.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcClassicLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpcClassicLinkRequest | ActionDescribeVpcClassicLinkRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disable_vpc_classic_link(
        self,
        body: ActionDisableVpcClassicLinkRequest | ActionDisableVpcClassicLinkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This action is deprecated. Disables ClassicLink for a VPC. You cannot disable ClassicLink for a VPC that has
        EC2-Classic instances linked to it.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableVpcClassicLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableVpcClassicLinkRequest | ActionDisableVpcClassicLinkRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def enable_vpc_classic_link(
        self,
        body: ActionEnableVpcClassicLinkRequest | ActionEnableVpcClassicLinkRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This action is deprecated. Enables a VPC for ClassicLink. You can then link EC2-Classic instances to your
        ClassicLink-enabled VPC to allow communication over private IP addresses. You cannot enable your VPC for
        ClassicLink if any of your VPC route tables have existing routes for address ranges within the 10.0.0.0/8 IP
        address range, excluding local routes for VPCs in the 10.0.0.0/16 and 10.1.0.0/16 IP address ranges.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableVpcClassicLink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableVpcClassicLinkRequest | ActionEnableVpcClassicLinkRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
