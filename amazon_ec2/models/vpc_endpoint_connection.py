from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dns_entry import DnsEntry, DnsEntryDict
from .enums.ip_address_type_amazon_elastic_compute_cloud_vpc_endpoint_api import (
    IpAddressTypeAmazonElasticComputeCloudVpcEndpointApiOrStr,
)
from .enums.vpc_endpoint_state import VpcEndpointStateOrStr
from .payer_responsibility_entry import PayerResponsibilityEntry, PayerResponsibilityEntryDict
from .tag_model import TagModel, TagModelDict


class VpcEndpointConnection(SdkBaseModel):
    service_id: Optional[str] = Field(default=UNSET, alias="ServiceId")
    """The ID of the service to which the endpoint is connected."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The ID of the VPC endpoint."""

    vpc_endpoint_owner: Optional[str] = Field(default=UNSET, alias="VpcEndpointOwner")
    """The ID of the Amazon Web Services account that owns the VPC endpoint."""

    vpc_endpoint_state: Optional[VpcEndpointStateOrStr] = Field(default=UNSET, alias="VpcEndpointState")
    """The state of the VPC endpoint."""

    creation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTimestamp")
    """The date and time that the VPC endpoint was created."""

    dns_entries: Optional[list[DnsEntry]] = Field(default=UNSET, alias="DnsEntries")
    """The DNS entries for the VPC endpoint."""

    network_load_balancer_arns: Optional[list[str]] = Field(default=UNSET, alias="NetworkLoadBalancerArns")
    """The Amazon Resource Names (ARNs) of the network load balancers for the service."""

    gateway_load_balancer_arns: Optional[list[str]] = Field(default=UNSET, alias="GatewayLoadBalancerArns")
    """The Amazon Resource Names (ARNs) of the Gateway Load Balancers for the service."""

    ip_address_type: Optional[IpAddressTypeAmazonElasticComputeCloudVpcEndpointApiOrStr] = Field(
        default=UNSET, alias="IpAddressType"
    )
    """The IP address type for the endpoint."""

    vpc_endpoint_connection_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointConnectionId")
    """The ID of the VPC endpoint connection."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags."""

    vpc_endpoint_region: Optional[str] = Field(default=UNSET, alias="VpcEndpointRegion")
    """The Region of the endpoint."""

    payer_responsibilities: Optional[list[PayerResponsibilityEntry]] = Field(
        default=UNSET, alias="PayerResponsibilities"
    )
    """The payer responsibility settings for the endpoint."""


class VpcEndpointConnectionDict(TypedDict):
    service_id: NotRequired[str]
    vpc_endpoint_id: NotRequired[str]
    vpc_endpoint_owner: NotRequired[str]
    vpc_endpoint_state: NotRequired[VpcEndpointStateOrStr]
    creation_timestamp: NotRequired[RFC3339DateTime]
    dns_entries: NotRequired[list[DnsEntryDict]]
    network_load_balancer_arns: NotRequired[list[str]]
    gateway_load_balancer_arns: NotRequired[list[str]]
    ip_address_type: NotRequired[IpAddressTypeAmazonElasticComputeCloudVpcEndpointApiOrStr]
    vpc_endpoint_connection_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    vpc_endpoint_region: NotRequired[str]
    payer_responsibilities: NotRequired[list[PayerResponsibilityEntryDict]]
