from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyVpcEndpointServiceConfigurationRequest(SdkBaseModel):
    action: Literal["ModifyVpcEndpointServiceConfiguration"] = Field(
        default="ModifyVpcEndpointServiceConfiguration", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    service_id: str = Field(alias="ServiceId")
    """The ID of the service."""

    private_dns_name: Optional[str] = Field(default=UNSET, alias="PrivateDnsName")
    """(Interface endpoint configuration) The private DNS name to assign to the endpoint service."""

    remove_private_dns_name: Optional[bool] = Field(default=UNSET, alias="RemovePrivateDnsName")
    """(Interface endpoint configuration) Removes the private DNS name of the endpoint service."""

    acceptance_required: Optional[bool] = Field(default=UNSET, alias="AcceptanceRequired")
    """Indicates whether requests to create an endpoint to the service must be accepted."""

    add_network_load_balancer_arns: Optional[list[str]] = Field(default=UNSET, alias="AddNetworkLoadBalancerArns")
    """The Amazon Resource Names (ARNs) of Network Load Balancers to add to the service configuration."""

    remove_network_load_balancer_arns: Optional[list[str]] = Field(default=UNSET, alias="RemoveNetworkLoadBalancerArns")
    """The Amazon Resource Names (ARNs) of Network Load Balancers to remove from the service configuration."""

    add_gateway_load_balancer_arns: Optional[list[str]] = Field(default=UNSET, alias="AddGatewayLoadBalancerArns")
    """The Amazon Resource Names (ARNs) of Gateway Load Balancers to add to the service configuration."""

    remove_gateway_load_balancer_arns: Optional[list[str]] = Field(default=UNSET, alias="RemoveGatewayLoadBalancerArns")
    """The Amazon Resource Names (ARNs) of Gateway Load Balancers to remove from the service configuration."""

    add_supported_ip_address_types: Optional[list[str]] = Field(default=UNSET, alias="AddSupportedIpAddressTypes")
    """The IP address types to add to the service configuration."""

    remove_supported_ip_address_types: Optional[list[str]] = Field(default=UNSET, alias="RemoveSupportedIpAddressTypes")
    """The IP address types to remove from the service configuration."""

    add_supported_regions: Optional[list[str]] = Field(default=UNSET, alias="AddSupportedRegions")
    """The supported Regions to add to the service configuration."""

    remove_supported_regions: Optional[list[str]] = Field(default=UNSET, alias="RemoveSupportedRegions")
    """The supported Regions to remove from the service configuration."""


class ActionModifyVpcEndpointServiceConfigurationRequestDict(TypedDict):
    action: Literal["ModifyVpcEndpointServiceConfiguration"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    service_id: str
    private_dns_name: NotRequired[str]
    remove_private_dns_name: NotRequired[bool]
    acceptance_required: NotRequired[bool]
    add_network_load_balancer_arns: NotRequired[list[str]]
    remove_network_load_balancer_arns: NotRequired[list[str]]
    add_gateway_load_balancer_arns: NotRequired[list[str]]
    remove_gateway_load_balancer_arns: NotRequired[list[str]]
    add_supported_ip_address_types: NotRequired[list[str]]
    remove_supported_ip_address_types: NotRequired[list[str]]
    add_supported_regions: NotRequired[list[str]]
    remove_supported_regions: NotRequired[list[str]]
