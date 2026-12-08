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
from ..models.action_apply_security_groups_to_client_vpn_target_network_request import (
    ActionApplySecurityGroupsToClientVpnTargetNetworkRequest,
    ActionApplySecurityGroupsToClientVpnTargetNetworkRequestDict,
)
from ..models.action_authorize_security_group_ingress_request import (
    ActionAuthorizeSecurityGroupIngressRequest,
    ActionAuthorizeSecurityGroupIngressRequestDict,
)
from ..models.action_create_security_group_request import (
    ActionCreateSecurityGroupRequest,
    ActionCreateSecurityGroupRequestDict,
)
from ..models.action_delete_security_group_request import (
    ActionDeleteSecurityGroupRequest,
    ActionDeleteSecurityGroupRequestDict,
)
from ..models.action_describe_security_groups_request import (
    ActionDescribeSecurityGroupsRequest,
    ActionDescribeSecurityGroupsRequestDict,
)
from ..models.action_get_security_groups_for_vpc_request import (
    ActionGetSecurityGroupsForVpcRequest,
    ActionGetSecurityGroupsForVpcRequestDict,
)
from ..server.server import Server


class SecurityGroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SecurityGroupsWithRawResponse(client, server, auth)

    def apply_security_groups_to_client_vpn_target_network(
        self,
        body: (
            ActionApplySecurityGroupsToClientVpnTargetNetworkRequest
            | ActionApplySecurityGroupsToClientVpnTargetNetworkRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Applies a security group to the association between the target network and the Client VPN endpoint. This
        action replaces the existing security groups with the specified security groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.apply_security_groups_to_client_vpn_target_network(
                body, request_options=request_options
            ),
        )

    def authorize_security_group_ingress2(
        self,
        body: ActionAuthorizeSecurityGroupIngressRequest | ActionAuthorizeSecurityGroupIngressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified inbound (ingress) rules to a security group. An inbound rule permits instances to receive
        traffic from the specified IPv4 or IPv6 address range, the IP address ranges that are specified by a prefix
        list, or the instances that are associated with a destination security group. For more information, see Security
        group rules. You must specify exactly one of the following sources: an IPv4 or IPv6 address range, a prefix
        list, or a security group. You must specify a protocol for each rule (for example, TCP). If the protocol is TCP
        or UDP, you must also specify a port or port range. If the protocol is ICMP or ICMPv6, you must also specify the
        ICMP/ICMPv6 type and code. Rule changes are propagated to instances associated with the security group as
        quickly as possible. However, a small delay might occur. For examples of rules that you can add to security
        groups for specific access scenarios, see Security group rules for different use cases in the Amazon EC2 User
        Guide. For more information about security group quotas, see Amazon VPC quotas in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.authorize_security_group_ingress2(body, request_options=request_options))

    def create_security_group(
        self,
        body: ActionCreateSecurityGroupRequest | ActionCreateSecurityGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a security group. A security group acts as a virtual firewall for your instance to control inbound
        and outbound traffic. For more information, see Amazon EC2 security groups in the Amazon EC2 User Guide and
        Security groups for your VPC in the Amazon VPC User Guide. When you create a security group, you specify a
        friendly name of your choice. You can't have two security groups for the same VPC with the same name. You have a
        default security group for use in your VPC. If you don't specify a security group when you launch an instance,
        the instance is launched into the appropriate default security group. A default security group includes a
        default rule that grants instances unrestricted network access to each other. You can add or remove rules from
        your security groups using AuthorizeSecurityGroupIngress, AuthorizeSecurityGroupEgress,
        RevokeSecurityGroupIngress, and RevokeSecurityGroupEgress. For more information about VPC security group limits,
        see Amazon VPC Limits.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_security_group(body, request_options=request_options))

    def delete_security_group(
        self,
        body: ActionDeleteSecurityGroupRequest | ActionDeleteSecurityGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a security group. If you attempt to delete a security group that is associated with an instance or
        network interface, is referenced by another security group in the same VPC, or has a VPC association, the
        operation fails with DependencyViolation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_security_group(body, request_options=request_options))

    def describe_security_groups(
        self,
        body: ActionDescribeSecurityGroupsRequest | ActionDescribeSecurityGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified security groups or all of your security groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_security_groups(body, request_options=request_options))

    def get_security_groups_for_vpc(
        self,
        body: ActionGetSecurityGroupsForVpcRequest | ActionGetSecurityGroupsForVpcRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets security groups that can be associated by the Amazon Web Services account making the request with
        network interfaces in the specified VPC.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_security_groups_for_vpc(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SecurityGroupsWithRawResponse:
        return self._with_raw_response


class AsyncSecurityGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSecurityGroupsWithRawResponse(client, server, auth)

    async def apply_security_groups_to_client_vpn_target_network(
        self,
        body: (
            ActionApplySecurityGroupsToClientVpnTargetNetworkRequest
            | ActionApplySecurityGroupsToClientVpnTargetNetworkRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Applies a security group to the association between the target network and the Client VPN endpoint. This
        action replaces the existing security groups with the specified security groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.apply_security_groups_to_client_vpn_target_network(
                body, request_options=request_options
            ),
        )

    async def authorize_security_group_ingress2(
        self,
        body: ActionAuthorizeSecurityGroupIngressRequest | ActionAuthorizeSecurityGroupIngressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified inbound (ingress) rules to a security group. An inbound rule permits instances to receive
        traffic from the specified IPv4 or IPv6 address range, the IP address ranges that are specified by a prefix
        list, or the instances that are associated with a destination security group. For more information, see Security
        group rules. You must specify exactly one of the following sources: an IPv4 or IPv6 address range, a prefix
        list, or a security group. You must specify a protocol for each rule (for example, TCP). If the protocol is TCP
        or UDP, you must also specify a port or port range. If the protocol is ICMP or ICMPv6, you must also specify the
        ICMP/ICMPv6 type and code. Rule changes are propagated to instances associated with the security group as
        quickly as possible. However, a small delay might occur. For examples of rules that you can add to security
        groups for specific access scenarios, see Security group rules for different use cases in the Amazon EC2 User
        Guide. For more information about security group quotas, see Amazon VPC quotas in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.authorize_security_group_ingress2(body, request_options=request_options)
        )

    async def create_security_group(
        self,
        body: ActionCreateSecurityGroupRequest | ActionCreateSecurityGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a security group. A security group acts as a virtual firewall for your instance to control inbound
        and outbound traffic. For more information, see Amazon EC2 security groups in the Amazon EC2 User Guide and
        Security groups for your VPC in the Amazon VPC User Guide. When you create a security group, you specify a
        friendly name of your choice. You can't have two security groups for the same VPC with the same name. You have a
        default security group for use in your VPC. If you don't specify a security group when you launch an instance,
        the instance is launched into the appropriate default security group. A default security group includes a
        default rule that grants instances unrestricted network access to each other. You can add or remove rules from
        your security groups using AuthorizeSecurityGroupIngress, AuthorizeSecurityGroupEgress,
        RevokeSecurityGroupIngress, and RevokeSecurityGroupEgress. For more information about VPC security group limits,
        see Amazon VPC Limits.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_security_group(body, request_options=request_options))

    async def delete_security_group(
        self,
        body: ActionDeleteSecurityGroupRequest | ActionDeleteSecurityGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a security group. If you attempt to delete a security group that is associated with an instance or
        network interface, is referenced by another security group in the same VPC, or has a VPC association, the
        operation fails with DependencyViolation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_security_group(body, request_options=request_options))

    async def describe_security_groups(
        self,
        body: ActionDescribeSecurityGroupsRequest | ActionDescribeSecurityGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified security groups or all of your security groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_security_groups(body, request_options=request_options))

    async def get_security_groups_for_vpc(
        self,
        body: ActionGetSecurityGroupsForVpcRequest | ActionGetSecurityGroupsForVpcRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets security groups that can be associated by the Amazon Web Services account making the request with
        network interfaces in the specified VPC.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_security_groups_for_vpc(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSecurityGroupsWithRawResponse:
        return self._with_raw_response


class SecurityGroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def apply_security_groups_to_client_vpn_target_network(
        self,
        body: (
            ActionApplySecurityGroupsToClientVpnTargetNetworkRequest
            | ActionApplySecurityGroupsToClientVpnTargetNetworkRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Applies a security group to the association between the target network and the Client VPN endpoint. This
        action replaces the existing security groups with the specified security groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ApplySecurityGroupsToClientVpnTargetNetwork"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionApplySecurityGroupsToClientVpnTargetNetworkRequest
                        | ActionApplySecurityGroupsToClientVpnTargetNetworkRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def authorize_security_group_ingress2(
        self,
        body: ActionAuthorizeSecurityGroupIngressRequest | ActionAuthorizeSecurityGroupIngressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Adds the specified inbound (ingress) rules to a security group. An inbound rule permits instances to receive
        traffic from the specified IPv4 or IPv6 address range, the IP address ranges that are specified by a prefix
        list, or the instances that are associated with a destination security group. For more information, see Security
        group rules. You must specify exactly one of the following sources: an IPv4 or IPv6 address range, a prefix
        list, or a security group. You must specify a protocol for each rule (for example, TCP). If the protocol is TCP
        or UDP, you must also specify a port or port range. If the protocol is ICMP or ICMPv6, you must also specify the
        ICMP/ICMPv6 type and code. Rule changes are propagated to instances associated with the security group as
        quickly as possible. However, a small delay might occur. For examples of rules that you can add to security
        groups for specific access scenarios, see Security group rules for different use cases in the Amazon EC2 User
        Guide. For more information about security group quotas, see Amazon VPC quotas in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AuthorizeSecurityGroupIngress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAuthorizeSecurityGroupIngressRequest | ActionAuthorizeSecurityGroupIngressRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_security_group(
        self,
        body: ActionCreateSecurityGroupRequest | ActionCreateSecurityGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a security group. A security group acts as a virtual firewall for your instance to control inbound
        and outbound traffic. For more information, see Amazon EC2 security groups in the Amazon EC2 User Guide and
        Security groups for your VPC in the Amazon VPC User Guide. When you create a security group, you specify a
        friendly name of your choice. You can't have two security groups for the same VPC with the same name. You have a
        default security group for use in your VPC. If you don't specify a security group when you launch an instance,
        the instance is launched into the appropriate default security group. A default security group includes a
        default rule that grants instances unrestricted network access to each other. You can add or remove rules from
        your security groups using AuthorizeSecurityGroupIngress, AuthorizeSecurityGroupEgress,
        RevokeSecurityGroupIngress, and RevokeSecurityGroupEgress. For more information about VPC security group limits,
        see Amazon VPC Limits.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSecurityGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateSecurityGroupRequest | ActionCreateSecurityGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_security_group(
        self,
        body: ActionDeleteSecurityGroupRequest | ActionDeleteSecurityGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a security group. If you attempt to delete a security group that is associated with an instance or
        network interface, is referenced by another security group in the same VPC, or has a VPC association, the
        operation fails with DependencyViolation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSecurityGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteSecurityGroupRequest | ActionDeleteSecurityGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_security_groups(
        self,
        body: ActionDescribeSecurityGroupsRequest | ActionDescribeSecurityGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified security groups or all of your security groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSecurityGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSecurityGroupsRequest | ActionDescribeSecurityGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_security_groups_for_vpc(
        self,
        body: ActionGetSecurityGroupsForVpcRequest | ActionGetSecurityGroupsForVpcRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets security groups that can be associated by the Amazon Web Services account making the request with
        network interfaces in the specified VPC.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetSecurityGroupsForVpc"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetSecurityGroupsForVpcRequest | ActionGetSecurityGroupsForVpcRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncSecurityGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def apply_security_groups_to_client_vpn_target_network(
        self,
        body: (
            ActionApplySecurityGroupsToClientVpnTargetNetworkRequest
            | ActionApplySecurityGroupsToClientVpnTargetNetworkRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Applies a security group to the association between the target network and the Client VPN endpoint. This
        action replaces the existing security groups with the specified security groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ApplySecurityGroupsToClientVpnTargetNetwork"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionApplySecurityGroupsToClientVpnTargetNetworkRequest
                        | ActionApplySecurityGroupsToClientVpnTargetNetworkRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def authorize_security_group_ingress2(
        self,
        body: ActionAuthorizeSecurityGroupIngressRequest | ActionAuthorizeSecurityGroupIngressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Adds the specified inbound (ingress) rules to a security group. An inbound rule permits instances to receive
        traffic from the specified IPv4 or IPv6 address range, the IP address ranges that are specified by a prefix
        list, or the instances that are associated with a destination security group. For more information, see Security
        group rules. You must specify exactly one of the following sources: an IPv4 or IPv6 address range, a prefix
        list, or a security group. You must specify a protocol for each rule (for example, TCP). If the protocol is TCP
        or UDP, you must also specify a port or port range. If the protocol is ICMP or ICMPv6, you must also specify the
        ICMP/ICMPv6 type and code. Rule changes are propagated to instances associated with the security group as
        quickly as possible. However, a small delay might occur. For examples of rules that you can add to security
        groups for specific access scenarios, see Security group rules for different use cases in the Amazon EC2 User
        Guide. For more information about security group quotas, see Amazon VPC quotas in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AuthorizeSecurityGroupIngress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAuthorizeSecurityGroupIngressRequest | ActionAuthorizeSecurityGroupIngressRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_security_group(
        self,
        body: ActionCreateSecurityGroupRequest | ActionCreateSecurityGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a security group. A security group acts as a virtual firewall for your instance to control inbound
        and outbound traffic. For more information, see Amazon EC2 security groups in the Amazon EC2 User Guide and
        Security groups for your VPC in the Amazon VPC User Guide. When you create a security group, you specify a
        friendly name of your choice. You can't have two security groups for the same VPC with the same name. You have a
        default security group for use in your VPC. If you don't specify a security group when you launch an instance,
        the instance is launched into the appropriate default security group. A default security group includes a
        default rule that grants instances unrestricted network access to each other. You can add or remove rules from
        your security groups using AuthorizeSecurityGroupIngress, AuthorizeSecurityGroupEgress,
        RevokeSecurityGroupIngress, and RevokeSecurityGroupEgress. For more information about VPC security group limits,
        see Amazon VPC Limits.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSecurityGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateSecurityGroupRequest | ActionCreateSecurityGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_security_group(
        self,
        body: ActionDeleteSecurityGroupRequest | ActionDeleteSecurityGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a security group. If you attempt to delete a security group that is associated with an instance or
        network interface, is referenced by another security group in the same VPC, or has a VPC association, the
        operation fails with DependencyViolation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSecurityGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteSecurityGroupRequest | ActionDeleteSecurityGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_security_groups(
        self,
        body: ActionDescribeSecurityGroupsRequest | ActionDescribeSecurityGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified security groups or all of your security groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSecurityGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSecurityGroupsRequest | ActionDescribeSecurityGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_security_groups_for_vpc(
        self,
        body: ActionGetSecurityGroupsForVpcRequest | ActionGetSecurityGroupsForVpcRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Gets security groups that can be associated by the Amazon Web Services account making the request with
        network interfaces in the specified VPC.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetSecurityGroupsForVpc"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetSecurityGroupsForVpcRequest | ActionGetSecurityGroupsForVpcRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
