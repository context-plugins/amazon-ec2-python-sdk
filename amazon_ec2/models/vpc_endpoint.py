from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dns_entry import DnsEntry, DnsEntryDict
from .dns_options import DnsOptions, DnsOptionsDict
from .enums.ip_address_type_amazon_elastic_compute_cloud_vpc_endpoint_api import (
    IpAddressTypeAmazonElasticComputeCloudVpcEndpointApiOrStr,
)
from .enums.state_amazon_elastic_compute_cloud_vpc_endpoint_api import StateAmazonElasticComputeCloudVpcEndpointApiOrStr
from .enums.vpc_endpoint_type_vpc_endpoint import VpcEndpointTypeVpcEndpointOrStr
from .last_error import LastError, LastErrorDict
from .payer_responsibility_entry import PayerResponsibilityEntry, PayerResponsibilityEntryDict
from .security_group_identifier import SecurityGroupIdentifier, SecurityGroupIdentifierDict
from .subnet_ip_prefixes import SubnetIpPrefixes, SubnetIpPrefixesDict
from .tag_model import TagModel, TagModelDict


class VpcEndpoint(SdkBaseModel):
    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The ID of the endpoint."""

    vpc_endpoint_type: Optional[VpcEndpointTypeVpcEndpointOrStr] = Field(default=UNSET, alias="VpcEndpointType")
    """The type of endpoint. For more information about the types of VPC endpoints, see VPC endpoints in the Amazon Web
    Services PrivateLink User Guide."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC to which the endpoint is associated."""

    service_name: Optional[str] = Field(default=UNSET, alias="ServiceName")
    """The name of the service to which the endpoint is associated."""

    state: Optional[StateAmazonElasticComputeCloudVpcEndpointApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the endpoint."""

    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """The policy document associated with the endpoint, if applicable."""

    route_table_ids: Optional[list[str]] = Field(default=UNSET, alias="RouteTableIds")
    """(Gateway endpoint) The IDs of the route tables associated with the endpoint."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """(Interface, Gateway Load Balancer endpoints, Resource, ServiceNetwork, and Tunnel endpoints only) The subnets for
    the endpoint."""

    groups: Optional[list[SecurityGroupIdentifier]] = Field(default=UNSET, alias="Groups")
    """(Interface, Resource, ServiceNetwork, and Tunnel endpoints only) Information about the security groups that are
    associated with the network interface."""

    ip_address_type: Optional[IpAddressTypeAmazonElasticComputeCloudVpcEndpointApiOrStr] = Field(
        default=UNSET, alias="IpAddressType"
    )
    """The IP address type for the endpoint."""

    dns_options: Optional[DnsOptions] = Field(default=UNSET, alias="DnsOptions")
    private_dns_enabled: Optional[bool] = Field(default=UNSET, alias="PrivateDnsEnabled")
    """(Interface endpoint) Indicates whether the VPC is associated with a private hosted zone."""

    requester_managed: Optional[bool] = Field(default=UNSET, alias="RequesterManaged")
    """Indicates whether the endpoint is being managed by its service."""

    network_interface_ids: Optional[list[str]] = Field(default=UNSET, alias="NetworkInterfaceIds")
    """(Interface, Gateway Load Balancer endpoints, Resource, ServiceNetwork, and Tunnel endpoints only) The network
    interfaces for the endpoint."""

    dns_entries: Optional[list[DnsEntry]] = Field(default=UNSET, alias="DnsEntries")
    """(Interface endpoint) The DNS entries for the endpoint."""

    creation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTimestamp")
    """The date and time that the endpoint was created."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the endpoint."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the endpoint."""

    last_error: Optional[LastError] = Field(default=UNSET, alias="LastError")
    ipv4_prefixes: Optional[list[SubnetIpPrefixes]] = Field(default=UNSET, alias="Ipv4Prefixes")
    """Array of IPv4 prefixes."""

    ipv6_prefixes: Optional[list[SubnetIpPrefixes]] = Field(default=UNSET, alias="Ipv6Prefixes")
    """Array of IPv6 prefixes."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """Reason for the failure."""

    service_network_arn: Optional[str] = Field(default=UNSET, alias="ServiceNetworkArn")
    """The Amazon Resource Name (ARN) of the service network."""

    resource_configuration_arn: Optional[str] = Field(default=UNSET, alias="ResourceConfigurationArn")
    """The Amazon Resource Name (ARN) of the resource configuration."""

    service_region: Optional[str] = Field(default=UNSET, alias="ServiceRegion")
    """The Region where the service is hosted."""

    payer_responsibilities: Optional[list[PayerResponsibilityEntry]] = Field(
        default=UNSET, alias="PayerResponsibilities"
    )
    """The payer responsibility settings for the endpoint."""


class VpcEndpointDict(TypedDict):
    vpc_endpoint_id: NotRequired[str]
    vpc_endpoint_type: NotRequired[VpcEndpointTypeVpcEndpointOrStr]
    vpc_id: NotRequired[str]
    service_name: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudVpcEndpointApiOrStr]
    policy_document: NotRequired[str]
    route_table_ids: NotRequired[list[str]]
    subnet_ids: NotRequired[list[str]]
    groups: NotRequired[list[SecurityGroupIdentifierDict]]
    ip_address_type: NotRequired[IpAddressTypeAmazonElasticComputeCloudVpcEndpointApiOrStr]
    dns_options: NotRequired[DnsOptionsDict]
    private_dns_enabled: NotRequired[bool]
    requester_managed: NotRequired[bool]
    network_interface_ids: NotRequired[list[str]]
    dns_entries: NotRequired[list[DnsEntryDict]]
    creation_timestamp: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
    owner_id: NotRequired[str]
    last_error: NotRequired[LastErrorDict]
    ipv4_prefixes: NotRequired[list[SubnetIpPrefixesDict]]
    ipv6_prefixes: NotRequired[list[SubnetIpPrefixesDict]]
    failure_reason: NotRequired[str]
    service_network_arn: NotRequired[str]
    resource_configuration_arn: NotRequired[str]
    service_region: NotRequired[str]
    payer_responsibilities: NotRequired[list[PayerResponsibilityEntryDict]]
