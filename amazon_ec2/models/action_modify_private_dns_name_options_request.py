from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.private_dns_hostname_type import PrivateDnsHostnameTypeOrStr


class ActionModifyPrivateDnsNameOptionsRequest(SdkBaseModel):
    action: Literal["ModifyPrivateDnsNameOptions"] = Field(default="ModifyPrivateDnsNameOptions", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    private_dns_hostname_type: Optional[PrivateDnsHostnameTypeOrStr] = Field(
        default=UNSET, alias="PrivateDnsHostnameType"
    )
    """The type of hostname for EC2 instances. For IPv4 only subnets, an instance DNS name must be based on the instance
    IPv4 address. For IPv6 only subnets, an instance DNS name must be based on the instance ID. For dual-stack subnets,
    you can specify whether DNS names use the instance IPv4 address or the instance ID."""

    enable_resource_name_dns_a_record: Optional[bool] = Field(default=UNSET, alias="EnableResourceNameDnsARecord")
    """Indicates whether to respond to DNS queries for instance hostnames with DNS A records."""

    enable_resource_name_dns_aaaa_record: Optional[bool] = Field(default=UNSET, alias="EnableResourceNameDnsAAAARecord")
    """Indicates whether to respond to DNS queries for instance hostnames with DNS AAAA records."""


class ActionModifyPrivateDnsNameOptionsRequestDict(TypedDict):
    action: Literal["ModifyPrivateDnsNameOptions"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    instance_id: str
    private_dns_hostname_type: NotRequired[PrivateDnsHostnameTypeOrStr]
    enable_resource_name_dns_a_record: NotRequired[bool]
    enable_resource_name_dns_aaaa_record: NotRequired[bool]
