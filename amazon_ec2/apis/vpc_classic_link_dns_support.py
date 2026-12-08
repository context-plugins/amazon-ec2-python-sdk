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
from ..models.action_describe_vpc_classic_link_dns_support_request import (
    ActionDescribeVpcClassicLinkDnsSupportRequest,
    ActionDescribeVpcClassicLinkDnsSupportRequestDict,
)
from ..models.action_disable_vpc_classic_link_dns_support_request import (
    ActionDisableVpcClassicLinkDnsSupportRequest,
    ActionDisableVpcClassicLinkDnsSupportRequestDict,
)
from ..models.action_enable_vpc_classic_link_dns_support_request import (
    ActionEnableVpcClassicLinkDnsSupportRequest,
    ActionEnableVpcClassicLinkDnsSupportRequestDict,
)
from ..server.server import Server


class VpcClassicLinkDnsSupport:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpcClassicLinkDnsSupportWithRawResponse(client, server, auth)

    def describe_vpc_classic_link_dns_support(
        self,
        body: ActionDescribeVpcClassicLinkDnsSupportRequest | ActionDescribeVpcClassicLinkDnsSupportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This action is deprecated. Describes the ClassicLink DNS support status of one or more VPCs. If enabled, the
        DNS hostname of a linked EC2-Classic instance resolves to its private IP address when addressed from an instance
        in the VPC to which it's linked. Similarly, the DNS hostname of an instance in a VPC resolves to its private IP
        address when addressed from a linked EC2-Classic instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_vpc_classic_link_dns_support(body, request_options=request_options)
        )

    def disable_vpc_classic_link_dns_support(
        self,
        body: ActionDisableVpcClassicLinkDnsSupportRequest | ActionDisableVpcClassicLinkDnsSupportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This action is deprecated. Disables ClassicLink DNS support for a VPC. If disabled, DNS hostnames resolve to
        public IP addresses when addressed between a linked EC2-Classic instance and instances in the VPC to which it's
        linked. You must specify a VPC ID in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disable_vpc_classic_link_dns_support(body, request_options=request_options)
        )

    def enable_vpc_classic_link_dns_support(
        self,
        body: ActionEnableVpcClassicLinkDnsSupportRequest | ActionEnableVpcClassicLinkDnsSupportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This action is deprecated. Enables a VPC to support DNS hostname resolution for ClassicLink. If enabled, the
        DNS hostname of a linked EC2-Classic instance resolves to its private IP address when addressed from an instance
        in the VPC to which it's linked. Similarly, the DNS hostname of an instance in a VPC resolves to its private IP
        address when addressed from a linked EC2-Classic instance. You must specify a VPC ID in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.enable_vpc_classic_link_dns_support(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> VpcClassicLinkDnsSupportWithRawResponse:
        return self._with_raw_response


class AsyncVpcClassicLinkDnsSupport:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpcClassicLinkDnsSupportWithRawResponse(client, server, auth)

    async def describe_vpc_classic_link_dns_support(
        self,
        body: ActionDescribeVpcClassicLinkDnsSupportRequest | ActionDescribeVpcClassicLinkDnsSupportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This action is deprecated. Describes the ClassicLink DNS support status of one or more VPCs. If enabled, the
        DNS hostname of a linked EC2-Classic instance resolves to its private IP address when addressed from an instance
        in the VPC to which it's linked. Similarly, the DNS hostname of an instance in a VPC resolves to its private IP
        address when addressed from a linked EC2-Classic instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_vpc_classic_link_dns_support(body, request_options=request_options)
        )

    async def disable_vpc_classic_link_dns_support(
        self,
        body: ActionDisableVpcClassicLinkDnsSupportRequest | ActionDisableVpcClassicLinkDnsSupportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This action is deprecated. Disables ClassicLink DNS support for a VPC. If disabled, DNS hostnames resolve to
        public IP addresses when addressed between a linked EC2-Classic instance and instances in the VPC to which it's
        linked. You must specify a VPC ID in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_vpc_classic_link_dns_support(body, request_options=request_options)
        )

    async def enable_vpc_classic_link_dns_support(
        self,
        body: ActionEnableVpcClassicLinkDnsSupportRequest | ActionEnableVpcClassicLinkDnsSupportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This action is deprecated. Enables a VPC to support DNS hostname resolution for ClassicLink. If enabled, the
        DNS hostname of a linked EC2-Classic instance resolves to its private IP address when addressed from an instance
        in the VPC to which it's linked. Similarly, the DNS hostname of an instance in a VPC resolves to its private IP
        address when addressed from a linked EC2-Classic instance. You must specify a VPC ID in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_vpc_classic_link_dns_support(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVpcClassicLinkDnsSupportWithRawResponse:
        return self._with_raw_response


class VpcClassicLinkDnsSupportWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_vpc_classic_link_dns_support(
        self,
        body: ActionDescribeVpcClassicLinkDnsSupportRequest | ActionDescribeVpcClassicLinkDnsSupportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This action is deprecated. Describes the ClassicLink DNS support status of one or more VPCs. If enabled, the
        DNS hostname of a linked EC2-Classic instance resolves to its private IP address when addressed from an instance
        in the VPC to which it's linked. Similarly, the DNS hostname of an instance in a VPC resolves to its private IP
        address when addressed from a linked EC2-Classic instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcClassicLinkDnsSupport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeVpcClassicLinkDnsSupportRequest | ActionDescribeVpcClassicLinkDnsSupportRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disable_vpc_classic_link_dns_support(
        self,
        body: ActionDisableVpcClassicLinkDnsSupportRequest | ActionDisableVpcClassicLinkDnsSupportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This action is deprecated. Disables ClassicLink DNS support for a VPC. If disabled, DNS hostnames resolve to
        public IP addresses when addressed between a linked EC2-Classic instance and instances in the VPC to which it's
        linked. You must specify a VPC ID in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableVpcClassicLinkDnsSupport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableVpcClassicLinkDnsSupportRequest | ActionDisableVpcClassicLinkDnsSupportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def enable_vpc_classic_link_dns_support(
        self,
        body: ActionEnableVpcClassicLinkDnsSupportRequest | ActionEnableVpcClassicLinkDnsSupportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This action is deprecated. Enables a VPC to support DNS hostname resolution for ClassicLink. If enabled, the
        DNS hostname of a linked EC2-Classic instance resolves to its private IP address when addressed from an instance
        in the VPC to which it's linked. Similarly, the DNS hostname of an instance in a VPC resolves to its private IP
        address when addressed from a linked EC2-Classic instance. You must specify a VPC ID in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableVpcClassicLinkDnsSupport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableVpcClassicLinkDnsSupportRequest | ActionEnableVpcClassicLinkDnsSupportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVpcClassicLinkDnsSupportWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_vpc_classic_link_dns_support(
        self,
        body: ActionDescribeVpcClassicLinkDnsSupportRequest | ActionDescribeVpcClassicLinkDnsSupportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This action is deprecated. Describes the ClassicLink DNS support status of one or more VPCs. If enabled, the
        DNS hostname of a linked EC2-Classic instance resolves to its private IP address when addressed from an instance
        in the VPC to which it's linked. Similarly, the DNS hostname of an instance in a VPC resolves to its private IP
        address when addressed from a linked EC2-Classic instance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcClassicLinkDnsSupport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDescribeVpcClassicLinkDnsSupportRequest | ActionDescribeVpcClassicLinkDnsSupportRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disable_vpc_classic_link_dns_support(
        self,
        body: ActionDisableVpcClassicLinkDnsSupportRequest | ActionDisableVpcClassicLinkDnsSupportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This action is deprecated. Disables ClassicLink DNS support for a VPC. If disabled, DNS hostnames resolve to
        public IP addresses when addressed between a linked EC2-Classic instance and instances in the VPC to which it's
        linked. You must specify a VPC ID in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableVpcClassicLinkDnsSupport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableVpcClassicLinkDnsSupportRequest | ActionDisableVpcClassicLinkDnsSupportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def enable_vpc_classic_link_dns_support(
        self,
        body: ActionEnableVpcClassicLinkDnsSupportRequest | ActionEnableVpcClassicLinkDnsSupportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This action is deprecated. Enables a VPC to support DNS hostname resolution for ClassicLink. If enabled, the
        DNS hostname of a linked EC2-Classic instance resolves to its private IP address when addressed from an instance
        in the VPC to which it's linked. Similarly, the DNS hostname of an instance in a VPC resolves to its private IP
        address when addressed from a linked EC2-Classic instance. You must specify a VPC ID in the request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableVpcClassicLinkDnsSupport"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableVpcClassicLinkDnsSupportRequest | ActionEnableVpcClassicLinkDnsSupportRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
