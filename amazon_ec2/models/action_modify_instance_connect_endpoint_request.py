from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_address_type_variant_rtdrcj import IpAddressTypeVariantRtdrcjOrStr


class ActionModifyInstanceConnectEndpointRequest(SdkBaseModel):
    action: Literal["ModifyInstanceConnectEndpoint"] = Field(default="ModifyInstanceConnectEndpoint", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_connect_endpoint_id: str = Field(alias="InstanceConnectEndpointId")
    """The ID of the EC2 Instance Connect Endpoint to modify."""

    ip_address_type: Optional[IpAddressTypeVariantRtdrcjOrStr] = Field(default=UNSET, alias="IpAddressType")
    """The new IP address type for the EC2 Instance Connect Endpoint. PreserveClientIp is only supported on IPv4 EC2
    Instance Connect Endpoints. To use PreserveClientIp, the value for IpAddressType must be ipv4."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """Changes the security groups for the EC2 Instance Connect Endpoint. The new set of groups you specify replaces the
    current set. You must specify at least one group, even if it's just the default security group in the VPC. You must
    specify the ID of the security group, not the name."""

    preserve_client_ip: Optional[bool] = Field(default=UNSET, alias="PreserveClientIp")
    """Indicates whether the client IP address is preserved as the source when you connect to a resource. The following
    are the possible values. true - Use the IP address of the client. Your instance must have an IPv4 address. false -
    Use the IP address of the network interface."""


class ActionModifyInstanceConnectEndpointRequestDict(TypedDict):
    action: Literal["ModifyInstanceConnectEndpoint"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    instance_connect_endpoint_id: str
    ip_address_type: NotRequired[IpAddressTypeVariantRtdrcjOrStr]
    security_group_ids: NotRequired[list[str]]
    preserve_client_ip: NotRequired[bool]
