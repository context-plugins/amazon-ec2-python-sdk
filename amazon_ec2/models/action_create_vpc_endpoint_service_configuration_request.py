from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateVpcEndpointServiceConfigurationRequest(SdkBaseModel):
    action: Literal["CreateVpcEndpointServiceConfiguration"] = Field(
        default="CreateVpcEndpointServiceConfiguration", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    acceptance_required: Optional[bool] = Field(default=UNSET, alias="AcceptanceRequired")
    """Indicates whether requests from service consumers to create an endpoint to your service must be accepted
    manually."""

    private_dns_name: Optional[str] = Field(default=UNSET, alias="PrivateDnsName")
    """(Interface endpoint configuration) The private DNS name to assign to the VPC endpoint service."""

    network_load_balancer_arns: Optional[list[str]] = Field(default=UNSET, alias="NetworkLoadBalancerArns")
    """The Amazon Resource Names (ARNs) of the Network Load Balancers."""

    gateway_load_balancer_arns: Optional[list[str]] = Field(default=UNSET, alias="GatewayLoadBalancerArns")
    """The Amazon Resource Names (ARNs) of the Gateway Load Balancers."""

    supported_ip_address_types: Optional[list[str]] = Field(default=UNSET, alias="SupportedIpAddressTypes")
    """The supported IP address types. The possible values are ipv4 and ipv6."""

    supported_regions: Optional[list[str]] = Field(default=UNSET, alias="SupportedRegions")
    """The Regions from which service consumers can access the service."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to associate with the service."""


class ActionCreateVpcEndpointServiceConfigurationRequestDict(TypedDict):
    action: Literal["CreateVpcEndpointServiceConfiguration"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    acceptance_required: NotRequired[bool]
    private_dns_name: NotRequired[str]
    network_load_balancer_arns: NotRequired[list[str]]
    gateway_load_balancer_arns: NotRequired[list[str]]
    supported_ip_address_types: NotRequired[list[str]]
    supported_regions: NotRequired[list[str]]
    client_token: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
