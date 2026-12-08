from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_amazon_elastic_compute_cloud_verified_access_endpoint_api import (
    ProtocolAmazonElasticComputeCloudVerifiedAccessEndpointApiOrStr,
)
from .verified_access_endpoint_port_range import VerifiedAccessEndpointPortRange, VerifiedAccessEndpointPortRangeDict


class VerifiedAccessEndpointCidrOptions(SdkBaseModel):
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The CIDR."""

    port_ranges: Optional[list[VerifiedAccessEndpointPortRange]] = Field(default=UNSET, alias="PortRanges")
    """The port ranges."""

    protocol: Optional[ProtocolAmazonElasticComputeCloudVerifiedAccessEndpointApiOrStr] = Field(
        default=UNSET, alias="Protocol"
    )
    """The protocol."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The IDs of the subnets."""


class VerifiedAccessEndpointCidrOptionsDict(TypedDict):
    cidr: NotRequired[str]
    port_ranges: NotRequired[list[VerifiedAccessEndpointPortRangeDict]]
    protocol: NotRequired[ProtocolAmazonElasticComputeCloudVerifiedAccessEndpointApiOrStr]
    subnet_ids: NotRequired[list[str]]
