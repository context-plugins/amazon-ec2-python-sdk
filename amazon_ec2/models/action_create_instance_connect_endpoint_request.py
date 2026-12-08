from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_address_type import IpAddressTypeOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateInstanceConnectEndpointRequest(SdkBaseModel):
    action: Literal["CreateInstanceConnectEndpoint"] = Field(default="CreateInstanceConnectEndpoint", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    subnet_id: str = Field(alias="SubnetId")
    """The ID of the subnet in which to create the EC2 Instance Connect Endpoint."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """One or more security groups to associate with the endpoint. If you don't specify a security group, the default
    security group for your VPC will be associated with the endpoint."""

    preserve_client_ip: Optional[bool] = Field(default=UNSET, alias="PreserveClientIp")
    """Indicates whether the client IP address is preserved as the source. The following are the possible values. true -
    Use the client IP address as the source. false - Use the network interface IP address as the source.
    PreserveClientIp is only supported on IPv4 EC2 Instance Connect Endpoints. To use PreserveClientIp, the value for
    IpAddressType must be ipv4. Default: false"""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the EC2 Instance Connect Endpoint during creation."""

    ip_address_type: Optional[IpAddressTypeOrStr] = Field(default=UNSET, alias="IpAddressType")
    """The IP address type of the endpoint. If no value is specified, the default value is determined by the IP address
    type of the subnet: dualstack - If the subnet has both IPv4 and IPv6 CIDRs ipv4 - If the subnet has only IPv4 CIDRs
    ipv6 - If the subnet has only IPv6 CIDRs PreserveClientIp is only supported on IPv4 EC2 Instance Connect Endpoints.
    To use PreserveClientIp, the value for IpAddressType must be ipv4."""


class ActionCreateInstanceConnectEndpointRequestDict(TypedDict):
    action: Literal["CreateInstanceConnectEndpoint"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    subnet_id: str
    security_group_ids: NotRequired[list[str]]
    preserve_client_ip: NotRequired[bool]
    client_token: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    ip_address_type: NotRequired[IpAddressTypeOrStr]
