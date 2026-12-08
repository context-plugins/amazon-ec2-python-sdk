from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.hostname_type_amazon_elastic_compute_cloud_launch_template_version_api import (
    HostnameTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr,
)


class LaunchTemplatePrivateDnsNameOptionsRequest(SdkBaseModel):
    hostname_type: Optional[HostnameTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr] = Field(
        default=UNSET, alias="HostnameType"
    )
    """The type of hostname for Amazon EC2 instances. For IPv4 only subnets, an instance DNS name must be based on the
    instance IPv4 address. For IPv6 native subnets, an instance DNS name must be based on the instance ID. For
    dual-stack subnets, you can specify whether DNS names use the instance IPv4 address or the instance ID."""

    enable_resource_name_dns_a_record: Optional[bool] = Field(default=UNSET, alias="EnableResourceNameDnsARecord")
    """Indicates whether to respond to DNS queries for instance hostnames with DNS A records."""

    enable_resource_name_dns_aaaa_record: Optional[bool] = Field(default=UNSET, alias="EnableResourceNameDnsAAAARecord")
    """Indicates whether to respond to DNS queries for instance hostnames with DNS AAAA records."""


class LaunchTemplatePrivateDnsNameOptionsRequestDict(TypedDict):
    hostname_type: NotRequired[HostnameTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr]
    enable_resource_name_dns_a_record: NotRequired[bool]
    enable_resource_name_dns_aaaa_record: NotRequired[bool]
