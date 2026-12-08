from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_variant_erathj import ProtocolVariantErathjOrStr
from .verified_access_endpoint_port_range import VerifiedAccessEndpointPortRange, VerifiedAccessEndpointPortRangeDict


class VerifiedAccessEndpointLoadBalancerOptions(SdkBaseModel):
    protocol: Optional[ProtocolVariantErathjOrStr] = Field(default=UNSET, alias="Protocol")
    """The IP protocol."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The IP port number."""

    load_balancer_arn: Optional[str] = Field(default=UNSET, alias="LoadBalancerArn")
    """The ARN of the load balancer."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The IDs of the subnets."""

    port_ranges: Optional[list[VerifiedAccessEndpointPortRange]] = Field(default=UNSET, alias="PortRanges")
    """The port ranges."""


class VerifiedAccessEndpointLoadBalancerOptionsDict(TypedDict):
    protocol: NotRequired[ProtocolVariantErathjOrStr]
    port: NotRequired[int]
    load_balancer_arn: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    port_ranges: NotRequired[list[VerifiedAccessEndpointPortRangeDict]]
