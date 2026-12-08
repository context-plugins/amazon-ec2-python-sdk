from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dns_options_specification import DnsOptionsSpecification, DnsOptionsSpecificationDict
from .enums.ip_address_type_amazon_elastic_compute_cloud_vpc_endpoint_api import (
    IpAddressTypeAmazonElasticComputeCloudVpcEndpointApiOrStr,
)
from .subnet_configuration import SubnetConfiguration, SubnetConfigurationDict


class ActionModifyVpcEndpointRequest(SdkBaseModel):
    action: Literal["ModifyVpcEndpoint"] = Field(default="ModifyVpcEndpoint", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    vpc_endpoint_id: str = Field(alias="VpcEndpointId")
    """The ID of the endpoint."""

    reset_policy: Optional[bool] = Field(default=UNSET, alias="ResetPolicy")
    """(Gateway endpoint) Specify true to reset the policy document to the default policy. The default policy allows
    full access to the service."""

    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """(Interface and gateway endpoints) A policy to attach to the endpoint that controls access to the service. The
    policy must be in valid JSON format."""

    add_route_table_ids: Optional[list[str]] = Field(default=UNSET, alias="AddRouteTableIds")
    """(Gateway endpoint) The IDs of the route tables to associate with the endpoint."""

    remove_route_table_ids: Optional[list[str]] = Field(default=UNSET, alias="RemoveRouteTableIds")
    """(Gateway endpoint) The IDs of the route tables to disassociate from the endpoint."""

    add_subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="AddSubnetIds")
    """(Interface and Gateway Load Balancer endpoints) The IDs of the subnets in which to serve the endpoint. For a
    Gateway Load Balancer endpoint, you can specify only one subnet."""

    remove_subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="RemoveSubnetIds")
    """(Interface endpoint) The IDs of the subnets from which to remove the endpoint."""

    add_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="AddSecurityGroupIds")
    """(Interface endpoint) The IDs of the security groups to associate with the endpoint network interfaces."""

    remove_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="RemoveSecurityGroupIds")
    """(Interface endpoint) The IDs of the security groups to disassociate from the endpoint network interfaces."""

    ip_address_type: Optional[IpAddressTypeAmazonElasticComputeCloudVpcEndpointApiOrStr] = Field(
        default=UNSET, alias="IpAddressType"
    )
    """The IP address type for the endpoint."""

    dns_options: Optional[DnsOptionsSpecification] = Field(default=UNSET, alias="DnsOptions")
    private_dns_enabled: Optional[bool] = Field(default=UNSET, alias="PrivateDnsEnabled")
    """(Interface endpoint) Indicates whether a private hosted zone is associated with the VPC."""

    subnet_configurations: Optional[list[SubnetConfiguration]] = Field(default=UNSET, alias="SubnetConfigurations")
    """The subnet configurations for the endpoint."""


class ActionModifyVpcEndpointRequestDict(TypedDict):
    action: Literal["ModifyVpcEndpoint"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    vpc_endpoint_id: str
    reset_policy: NotRequired[bool]
    policy_document: NotRequired[str]
    add_route_table_ids: NotRequired[list[str]]
    remove_route_table_ids: NotRequired[list[str]]
    add_subnet_ids: NotRequired[list[str]]
    remove_subnet_ids: NotRequired[list[str]]
    add_security_group_ids: NotRequired[list[str]]
    remove_security_group_ids: NotRequired[list[str]]
    ip_address_type: NotRequired[IpAddressTypeAmazonElasticComputeCloudVpcEndpointApiOrStr]
    dns_options: NotRequired[DnsOptionsSpecificationDict]
    private_dns_enabled: NotRequired[bool]
    subnet_configurations: NotRequired[list[SubnetConfigurationDict]]
