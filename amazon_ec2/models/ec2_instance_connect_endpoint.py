from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.ip_address_type_ec2_instance_connect_endpoint import IpAddressTypeEc2InstanceConnectEndpointOrStr
from .enums.state_amazon_elastic_compute_cloud_instance_connect_endpoint_api import (
    StateAmazonElasticComputeCloudInstanceConnectEndpointApiOrStr,
)
from .instance_connect_endpoint_public_dns_names import (
    InstanceConnectEndpointPublicDnsNames,
    InstanceConnectEndpointPublicDnsNamesDict,
)
from .tag_model import TagModel, TagModelDict


class Ec2InstanceConnectEndpoint(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that created the EC2 Instance Connect Endpoint."""

    instance_connect_endpoint_id: Optional[str] = Field(default=UNSET, alias="InstanceConnectEndpointId")
    """The ID of the EC2 Instance Connect Endpoint."""

    instance_connect_endpoint_arn: Optional[str] = Field(default=UNSET, alias="InstanceConnectEndpointArn")
    """The Amazon Resource Name (ARN) of the EC2 Instance Connect Endpoint."""

    state: Optional[StateAmazonElasticComputeCloudInstanceConnectEndpointApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of the EC2 Instance Connect Endpoint."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """The message for the current state of the EC2 Instance Connect Endpoint. Can include a failure message."""

    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The DNS name of the EC2 Instance Connect Endpoint."""

    fips_dns_name: Optional[str] = Field(default=UNSET, alias="FipsDnsName")
    """The Federal Information Processing Standards (FIPS) compliant DNS name of the EC2 Instance Connect Endpoint."""

    network_interface_ids: Optional[list[str]] = Field(default=UNSET, alias="NetworkInterfaceIds")
    """The ID of the elastic network interface that Amazon EC2 automatically created when creating the EC2 Instance
    Connect Endpoint."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC in which the EC2 Instance Connect Endpoint was created."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the EC2 Instance Connect Endpoint."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that the EC2 Instance Connect Endpoint was created."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet in which the EC2 Instance Connect Endpoint was created."""

    preserve_client_ip: Optional[bool] = Field(default=UNSET, alias="PreserveClientIp")
    """Indicates whether your client's IP address is preserved as the source when you connect to a resource. The
    following are the possible values. true - Use the IP address of the client. Your instance must have an IPv4 address.
    false - Use the IP address of the network interface. Default: false"""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The security groups associated with the endpoint. If you didn't specify a security group, the default security
    group for your VPC is associated with the endpoint."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the EC2 Instance Connect Endpoint."""

    ip_address_type: Optional[IpAddressTypeEc2InstanceConnectEndpointOrStr] = Field(
        default=UNSET, alias="IpAddressType"
    )
    """The IP address type of the endpoint."""

    public_dns_names: Optional[InstanceConnectEndpointPublicDnsNames] = Field(default=UNSET, alias="PublicDnsNames")
    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone of the EC2 Instance Connect Endpoint."""


class Ec2InstanceConnectEndpointDict(TypedDict):
    owner_id: NotRequired[str]
    instance_connect_endpoint_id: NotRequired[str]
    instance_connect_endpoint_arn: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudInstanceConnectEndpointApiOrStr]
    state_message: NotRequired[str]
    dns_name: NotRequired[str]
    fips_dns_name: NotRequired[str]
    network_interface_ids: NotRequired[list[str]]
    vpc_id: NotRequired[str]
    availability_zone: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    subnet_id: NotRequired[str]
    preserve_client_ip: NotRequired[bool]
    security_group_ids: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    ip_address_type: NotRequired[IpAddressTypeEc2InstanceConnectEndpointOrStr]
    public_dns_names: NotRequired[InstanceConnectEndpointPublicDnsNamesDict]
    availability_zone_id: NotRequired[str]
