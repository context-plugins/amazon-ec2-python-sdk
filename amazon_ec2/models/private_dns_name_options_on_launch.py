from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.hostname_type_private_dns_name_options_request import HostnameTypePrivateDnsNameOptionsRequestOrStr


class PrivateDnsNameOptionsOnLaunch(SdkBaseModel):
    hostname_type: Optional[HostnameTypePrivateDnsNameOptionsRequestOrStr] = Field(default=UNSET, alias="HostnameType")
    """The type of hostname for EC2 instances. For IPv4 only subnets, an instance DNS name must be based on the instance
    IPv4 address. For IPv6 only subnets, an instance DNS name must be based on the instance ID. For dual-stack subnets,
    you can specify whether DNS names use the instance IPv4 address or the instance ID."""

    enable_resource_name_dns_a_record: Optional[bool] = Field(default=UNSET, alias="EnableResourceNameDnsARecord")
    """Indicates whether to respond to DNS queries for instance hostnames with DNS A records."""

    enable_resource_name_dns_aaaa_record: Optional[bool] = Field(default=UNSET, alias="EnableResourceNameDnsAAAARecord")
    """Indicates whether to respond to DNS queries for instance hostname with DNS AAAA records."""


class PrivateDnsNameOptionsOnLaunchDict(TypedDict):
    hostname_type: NotRequired[HostnameTypePrivateDnsNameOptionsRequestOrStr]
    enable_resource_name_dns_a_record: NotRequired[bool]
    enable_resource_name_dns_aaaa_record: NotRequired[bool]
