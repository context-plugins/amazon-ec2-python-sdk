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
from ..models.action_create_vpc_request import ActionCreateVpcRequest, ActionCreateVpcRequestDict
from ..models.action_delete_vpc_request import ActionDeleteVpcRequest, ActionDeleteVpcRequestDict
from ..models.action_describe_vpcs_request import ActionDescribeVpcsRequest, ActionDescribeVpcsRequestDict
from ..server.server import Server


class VpcApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpcApiWithRawResponse(client, server, auth)

    def create_vpc(
        self,
        body: ActionCreateVpcRequest | ActionCreateVpcRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a VPC with the specified CIDR blocks. A VPC must have an associated IPv4 CIDR block. You can choose
        an IPv4 CIDR block or an IPAM-allocated IPv4 CIDR block. You can optionally associate an IPv6 CIDR block with a
        VPC. You can choose an IPv6 CIDR block, an Amazon-provided IPv6 CIDR block, an IPAM-allocated IPv6 CIDR block,
        or an IPv6 CIDR block that you brought to Amazon Web Services. For more information, see IP addressing for your
        VPCs and subnets in the Amazon VPC User Guide. By default, each instance that you launch in the VPC has the
        default DHCP options, which include only a default DNS server that we provide (AmazonProvidedDNS). For more
        information, see DHCP option sets in the Amazon VPC User Guide. You can specify DNS options and tenancy for a
        VPC when you create it. You can't change the tenancy of a VPC after you create it. For more information, see VPC
        configuration options in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_vpc(body, request_options=request_options))

    def delete_vpc(
        self,
        body: ActionDeleteVpcRequest | ActionDeleteVpcRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPC. You must detach or delete all gateways and resources that are associated with the
        VPC before you can delete it. For example, you must terminate all instances running in the VPC, delete all
        security groups associated with the VPC (except the default one), delete all route tables associated with the
        VPC (except the default one), and so on. When you delete the VPC, it deletes the default security group, network
        ACL, and route table for the VPC. If you created a flow log for the VPC that you are deleting, note that flow
        logs for deleted VPCs are eventually automatically removed.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_vpc(body, request_options=request_options))

    def describe_vpcs(
        self,
        body: ActionDescribeVpcsRequest | ActionDescribeVpcsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your VPCs. The default is to describe all your VPCs. Alternatively, you can specify specific VPC
        IDs or filter the results to include only the VPCs that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_vpcs(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VpcApiWithRawResponse:
        return self._with_raw_response


class AsyncVpcApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpcApiWithRawResponse(client, server, auth)

    async def create_vpc(
        self,
        body: ActionCreateVpcRequest | ActionCreateVpcRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a VPC with the specified CIDR blocks. A VPC must have an associated IPv4 CIDR block. You can choose
        an IPv4 CIDR block or an IPAM-allocated IPv4 CIDR block. You can optionally associate an IPv6 CIDR block with a
        VPC. You can choose an IPv6 CIDR block, an Amazon-provided IPv6 CIDR block, an IPAM-allocated IPv6 CIDR block,
        or an IPv6 CIDR block that you brought to Amazon Web Services. For more information, see IP addressing for your
        VPCs and subnets in the Amazon VPC User Guide. By default, each instance that you launch in the VPC has the
        default DHCP options, which include only a default DNS server that we provide (AmazonProvidedDNS). For more
        information, see DHCP option sets in the Amazon VPC User Guide. You can specify DNS options and tenancy for a
        VPC when you create it. You can't change the tenancy of a VPC after you create it. For more information, see VPC
        configuration options in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_vpc(body, request_options=request_options))

    async def delete_vpc(
        self,
        body: ActionDeleteVpcRequest | ActionDeleteVpcRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified VPC. You must detach or delete all gateways and resources that are associated with the
        VPC before you can delete it. For example, you must terminate all instances running in the VPC, delete all
        security groups associated with the VPC (except the default one), delete all route tables associated with the
        VPC (except the default one), and so on. When you delete the VPC, it deletes the default security group, network
        ACL, and route table for the VPC. If you created a flow log for the VPC that you are deleting, note that flow
        logs for deleted VPCs are eventually automatically removed.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_vpc(body, request_options=request_options))

    async def describe_vpcs(
        self,
        body: ActionDescribeVpcsRequest | ActionDescribeVpcsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your VPCs. The default is to describe all your VPCs. Alternatively, you can specify specific VPC
        IDs or filter the results to include only the VPCs that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_vpcs(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncVpcApiWithRawResponse:
        return self._with_raw_response


class VpcApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_vpc(
        self,
        body: ActionCreateVpcRequest | ActionCreateVpcRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a VPC with the specified CIDR blocks. A VPC must have an associated IPv4 CIDR block. You can choose
        an IPv4 CIDR block or an IPAM-allocated IPv4 CIDR block. You can optionally associate an IPv6 CIDR block with a
        VPC. You can choose an IPv6 CIDR block, an Amazon-provided IPv6 CIDR block, an IPAM-allocated IPv6 CIDR block,
        or an IPv6 CIDR block that you brought to Amazon Web Services. For more information, see IP addressing for your
        VPCs and subnets in the Amazon VPC User Guide. By default, each instance that you launch in the VPC has the
        default DHCP options, which include only a default DNS server that we provide (AmazonProvidedDNS). For more
        information, see DHCP option sets in the Amazon VPC User Guide. You can specify DNS options and tenancy for a
        VPC when you create it. You can't change the tenancy of a VPC after you create it. For more information, see VPC
        configuration options in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpc"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateVpcRequest | ActionCreateVpcRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_vpc(
        self,
        body: ActionDeleteVpcRequest | ActionDeleteVpcRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPC. You must detach or delete all gateways and resources that are associated with the
        VPC before you can delete it. For example, you must terminate all instances running in the VPC, delete all
        security groups associated with the VPC (except the default one), delete all route tables associated with the
        VPC (except the default one), and so on. When you delete the VPC, it deletes the default security group, network
        ACL, and route table for the VPC. If you created a flow log for the VPC that you are deleting, note that flow
        logs for deleted VPCs are eventually automatically removed.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpc"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteVpcRequest | ActionDeleteVpcRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_vpcs(
        self,
        body: ActionDescribeVpcsRequest | ActionDescribeVpcsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your VPCs. The default is to describe all your VPCs. Alternatively, you can specify specific VPC
        IDs or filter the results to include only the VPCs that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeVpcsRequest | ActionDescribeVpcsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVpcApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_vpc(
        self,
        body: ActionCreateVpcRequest | ActionCreateVpcRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a VPC with the specified CIDR blocks. A VPC must have an associated IPv4 CIDR block. You can choose
        an IPv4 CIDR block or an IPAM-allocated IPv4 CIDR block. You can optionally associate an IPv6 CIDR block with a
        VPC. You can choose an IPv6 CIDR block, an Amazon-provided IPv6 CIDR block, an IPAM-allocated IPv6 CIDR block,
        or an IPv6 CIDR block that you brought to Amazon Web Services. For more information, see IP addressing for your
        VPCs and subnets in the Amazon VPC User Guide. By default, each instance that you launch in the VPC has the
        default DHCP options, which include only a default DNS server that we provide (AmazonProvidedDNS). For more
        information, see DHCP option sets in the Amazon VPC User Guide. You can specify DNS options and tenancy for a
        VPC when you create it. You can't change the tenancy of a VPC after you create it. For more information, see VPC
        configuration options in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpc"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateVpcRequest | ActionCreateVpcRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_vpc(
        self,
        body: ActionDeleteVpcRequest | ActionDeleteVpcRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified VPC. You must detach or delete all gateways and resources that are associated with the
        VPC before you can delete it. For example, you must terminate all instances running in the VPC, delete all
        security groups associated with the VPC (except the default one), delete all route tables associated with the
        VPC (except the default one), and so on. When you delete the VPC, it deletes the default security group, network
        ACL, and route table for the VPC. If you created a flow log for the VPC that you are deleting, note that flow
        logs for deleted VPCs are eventually automatically removed.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpc"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteVpcRequest | ActionDeleteVpcRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_vpcs(
        self,
        body: ActionDescribeVpcsRequest | ActionDescribeVpcsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your VPCs. The default is to describe all your VPCs. Alternatively, you can specify specific VPC
        IDs or filter the results to include only the VPCs that match specific criteria.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeVpcsRequest | ActionDescribeVpcsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
