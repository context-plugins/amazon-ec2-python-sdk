from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.hostname_type_launch_template_private_dns_name_options import (
    HostnameTypeLaunchTemplatePrivateDnsNameOptionsOrStr,
)


class LaunchTemplatePrivateDnsNameOptions(SdkBaseModel):
    hostname_type: Optional[HostnameTypeLaunchTemplatePrivateDnsNameOptionsOrStr] = Field(
        default=UNSET, alias="HostnameType"
    )
    """The type of hostname to assign to an instance."""

    enable_resource_name_dns_a_record: Optional[bool] = Field(default=UNSET, alias="EnableResourceNameDnsARecord")
    """Indicates whether to respond to DNS queries for instance hostnames with DNS A records."""

    enable_resource_name_dns_aaaa_record: Optional[bool] = Field(default=UNSET, alias="EnableResourceNameDnsAAAARecord")
    """Indicates whether to respond to DNS queries for instance hostnames with DNS AAAA records."""


class LaunchTemplatePrivateDnsNameOptionsDict(TypedDict):
    hostname_type: NotRequired[HostnameTypeLaunchTemplatePrivateDnsNameOptionsOrStr]
    enable_resource_name_dns_a_record: NotRequired[bool]
    enable_resource_name_dns_aaaa_record: NotRequired[bool]
