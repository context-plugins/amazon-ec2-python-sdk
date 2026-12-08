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
from ..models.action_create_subnet_request import ActionCreateSubnetRequest, ActionCreateSubnetRequestDict
from ..models.action_delete_subnet_request import ActionDeleteSubnetRequest, ActionDeleteSubnetRequestDict
from ..models.action_describe_subnets_request import ActionDescribeSubnetsRequest, ActionDescribeSubnetsRequestDict
from ..server.server import Server


class SubnetApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SubnetApiWithRawResponse(client, server, auth)

    def create_subnet(
        self,
        body: ActionCreateSubnetRequest | ActionCreateSubnetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a subnet in the specified VPC. For an IPv4 only subnet, specify an IPv4 CIDR block. If the VPC has an
        IPv6 CIDR block, you can create an IPv6 only subnet or a dual stack subnet instead. For an IPv6 only subnet,
        specify an IPv6 CIDR block. For a dual stack subnet, specify both an IPv4 CIDR block and an IPv6 CIDR block. A
        subnet CIDR block must not overlap the CIDR block of an existing subnet in the VPC. After you create a subnet,
        you can't change its CIDR block. The allowed size for an IPv4 subnet is between a /28 netmask (16 IP addresses)
        and a /16 netmask (65,536 IP addresses). Amazon Web Services reserves both the first four and the last IPv4
        address in each subnet's CIDR block. They're not available for your use. If you've associated an IPv6 CIDR block
        with your VPC, you can associate an IPv6 CIDR block with a subnet when you create it. If you add more than one
        subnet to a VPC, they're set up in a star topology with a logical router in the middle. When you stop an
        instance in a subnet, it retains its private IPv4 address. It's therefore possible to have a subnet with no
        running instances (they're all stopped), but no remaining IP addresses available. For more information

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_subnet(body, request_options=request_options))

    def delete_subnet(
        self,
        body: ActionDeleteSubnetRequest | ActionDeleteSubnetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified subnet. You must terminate all running instances in the subnet before you can delete
        the subnet.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_subnet(body, request_options=request_options))

    def describe_subnets(
        self,
        body: ActionDescribeSubnetsRequest | ActionDescribeSubnetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your subnets. The default is to describe all your subnets. Alternatively, you can specify specific
        subnet IDs or filter the results to include only the subnets that match specific criteria. For more information,
        see Subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_subnets(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SubnetApiWithRawResponse:
        return self._with_raw_response


class AsyncSubnetApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSubnetApiWithRawResponse(client, server, auth)

    async def create_subnet(
        self,
        body: ActionCreateSubnetRequest | ActionCreateSubnetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a subnet in the specified VPC. For an IPv4 only subnet, specify an IPv4 CIDR block. If the VPC has an
        IPv6 CIDR block, you can create an IPv6 only subnet or a dual stack subnet instead. For an IPv6 only subnet,
        specify an IPv6 CIDR block. For a dual stack subnet, specify both an IPv4 CIDR block and an IPv6 CIDR block. A
        subnet CIDR block must not overlap the CIDR block of an existing subnet in the VPC. After you create a subnet,
        you can't change its CIDR block. The allowed size for an IPv4 subnet is between a /28 netmask (16 IP addresses)
        and a /16 netmask (65,536 IP addresses). Amazon Web Services reserves both the first four and the last IPv4
        address in each subnet's CIDR block. They're not available for your use. If you've associated an IPv6 CIDR block
        with your VPC, you can associate an IPv6 CIDR block with a subnet when you create it. If you add more than one
        subnet to a VPC, they're set up in a star topology with a logical router in the middle. When you stop an
        instance in a subnet, it retains its private IPv4 address. It's therefore possible to have a subnet with no
        running instances (they're all stopped), but no remaining IP addresses available. For more information

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_subnet(body, request_options=request_options))

    async def delete_subnet(
        self,
        body: ActionDeleteSubnetRequest | ActionDeleteSubnetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified subnet. You must terminate all running instances in the subnet before you can delete
        the subnet.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_subnet(body, request_options=request_options))

    async def describe_subnets(
        self,
        body: ActionDescribeSubnetsRequest | ActionDescribeSubnetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your subnets. The default is to describe all your subnets. Alternatively, you can specify specific
        subnet IDs or filter the results to include only the subnets that match specific criteria. For more information,
        see Subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_subnets(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSubnetApiWithRawResponse:
        return self._with_raw_response


class SubnetApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_subnet(
        self,
        body: ActionCreateSubnetRequest | ActionCreateSubnetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a subnet in the specified VPC. For an IPv4 only subnet, specify an IPv4 CIDR block. If the VPC has an
        IPv6 CIDR block, you can create an IPv6 only subnet or a dual stack subnet instead. For an IPv6 only subnet,
        specify an IPv6 CIDR block. For a dual stack subnet, specify both an IPv4 CIDR block and an IPv6 CIDR block. A
        subnet CIDR block must not overlap the CIDR block of an existing subnet in the VPC. After you create a subnet,
        you can't change its CIDR block. The allowed size for an IPv4 subnet is between a /28 netmask (16 IP addresses)
        and a /16 netmask (65,536 IP addresses). Amazon Web Services reserves both the first four and the last IPv4
        address in each subnet's CIDR block. They're not available for your use. If you've associated an IPv6 CIDR block
        with your VPC, you can associate an IPv6 CIDR block with a subnet when you create it. If you add more than one
        subnet to a VPC, they're set up in a star topology with a logical router in the middle. When you stop an
        instance in a subnet, it retains its private IPv4 address. It's therefore possible to have a subnet with no
        running instances (they're all stopped), but no remaining IP addresses available. For more information

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSubnet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateSubnetRequest | ActionCreateSubnetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_subnet(
        self,
        body: ActionDeleteSubnetRequest | ActionDeleteSubnetRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified subnet. You must terminate all running instances in the subnet before you can delete
        the subnet.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSubnet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteSubnetRequest | ActionDeleteSubnetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_subnets(
        self,
        body: ActionDescribeSubnetsRequest | ActionDescribeSubnetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your subnets. The default is to describe all your subnets. Alternatively, you can specify specific
        subnet IDs or filter the results to include only the subnets that match specific criteria. For more information,
        see Subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSubnets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeSubnetsRequest | ActionDescribeSubnetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncSubnetApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_subnet(
        self,
        body: ActionCreateSubnetRequest | ActionCreateSubnetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a subnet in the specified VPC. For an IPv4 only subnet, specify an IPv4 CIDR block. If the VPC has an
        IPv6 CIDR block, you can create an IPv6 only subnet or a dual stack subnet instead. For an IPv6 only subnet,
        specify an IPv6 CIDR block. For a dual stack subnet, specify both an IPv4 CIDR block and an IPv6 CIDR block. A
        subnet CIDR block must not overlap the CIDR block of an existing subnet in the VPC. After you create a subnet,
        you can't change its CIDR block. The allowed size for an IPv4 subnet is between a /28 netmask (16 IP addresses)
        and a /16 netmask (65,536 IP addresses). Amazon Web Services reserves both the first four and the last IPv4
        address in each subnet's CIDR block. They're not available for your use. If you've associated an IPv6 CIDR block
        with your VPC, you can associate an IPv6 CIDR block with a subnet when you create it. If you add more than one
        subnet to a VPC, they're set up in a star topology with a logical router in the middle. When you stop an
        instance in a subnet, it retains its private IPv4 address. It's therefore possible to have a subnet with no
        running instances (they're all stopped), but no remaining IP addresses available. For more information

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSubnet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateSubnetRequest | ActionCreateSubnetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_subnet(
        self,
        body: ActionDeleteSubnetRequest | ActionDeleteSubnetRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified subnet. You must terminate all running instances in the subnet before you can delete
        the subnet.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSubnet"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteSubnetRequest | ActionDeleteSubnetRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_subnets(
        self,
        body: ActionDescribeSubnetsRequest | ActionDescribeSubnetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your subnets. The default is to describe all your subnets. Alternatively, you can specify specific
        subnet IDs or filter the results to include only the subnets that match specific criteria. For more information,
        see Subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSubnets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeSubnetsRequest | ActionDescribeSubnetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
