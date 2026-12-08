from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_verified_access_endpoint_port_range import (
    CreateVerifiedAccessEndpointPortRange,
    CreateVerifiedAccessEndpointPortRangeDict,
)
from .enums.protocol_variant_erathj import ProtocolVariantErathjOrStr


class CreateVerifiedAccessEndpointLoadBalancerOptions(SdkBaseModel):
    protocol: Optional[ProtocolVariantErathjOrStr] = Field(default=UNSET, alias="Protocol")
    """The IP protocol."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The IP port number."""

    load_balancer_arn: Optional[str] = Field(default=UNSET, alias="LoadBalancerArn")
    """The ARN of the load balancer."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The IDs of the subnets. You can specify only one subnet per Availability Zone."""

    port_ranges: Optional[list[CreateVerifiedAccessEndpointPortRange]] = Field(default=UNSET, alias="PortRanges")
    """The port ranges."""


class CreateVerifiedAccessEndpointLoadBalancerOptionsDict(TypedDict):
    protocol: NotRequired[ProtocolVariantErathjOrStr]
    port: NotRequired[int]
    load_balancer_arn: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    port_ranges: NotRequired[list[CreateVerifiedAccessEndpointPortRangeDict]]
