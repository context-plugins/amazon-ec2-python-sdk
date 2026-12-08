from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_boolean_value import AttributeBooleanValue, AttributeBooleanValueDict


class DescribeVpcAttributeResult(SdkBaseModel):
    enable_dns_hostnames: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="EnableDnsHostnames")
    enable_dns_support: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="EnableDnsSupport")
    enable_network_address_usage_metrics: Optional[AttributeBooleanValue] = Field(
        default=UNSET, alias="EnableNetworkAddressUsageMetrics"
    )
    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""


class DescribeVpcAttributeResultDict(TypedDict):
    enable_dns_hostnames: NotRequired[AttributeBooleanValueDict]
    enable_dns_support: NotRequired[AttributeBooleanValueDict]
    enable_network_address_usage_metrics: NotRequired[AttributeBooleanValueDict]
    vpc_id: NotRequired[str]
