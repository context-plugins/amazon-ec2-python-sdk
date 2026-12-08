from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_boolean_value import AttributeBooleanValue, AttributeBooleanValueDict


class ModifyVpcAttributeRequest(SdkBaseModel):
    enable_dns_hostnames: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="EnableDnsHostnames")
    enable_dns_support: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="EnableDnsSupport")
    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""

    enable_network_address_usage_metrics: Optional[AttributeBooleanValue] = Field(
        default=UNSET, alias="EnableNetworkAddressUsageMetrics"
    )


class ModifyVpcAttributeRequestDict(TypedDict):
    enable_dns_hostnames: NotRequired[AttributeBooleanValueDict]
    enable_dns_support: NotRequired[AttributeBooleanValueDict]
    vpc_id: str
    enable_network_address_usage_metrics: NotRequired[AttributeBooleanValueDict]
