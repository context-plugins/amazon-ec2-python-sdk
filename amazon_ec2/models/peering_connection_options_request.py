from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PeeringConnectionOptionsRequest(SdkBaseModel):
    allow_dns_resolution_from_remote_vpc: Optional[bool] = Field(default=UNSET, alias="AllowDnsResolutionFromRemoteVpc")
    """If true, enables a local VPC to resolve public DNS hostnames to private IP addresses when queried from instances
    in the peer VPC."""

    allow_egress_from_local_classic_link_to_remote_vpc: Optional[bool] = Field(
        default=UNSET, alias="AllowEgressFromLocalClassicLinkToRemoteVpc"
    )
    """Deprecated."""

    allow_egress_from_local_vpc_to_remote_classic_link: Optional[bool] = Field(
        default=UNSET, alias="AllowEgressFromLocalVpcToRemoteClassicLink"
    )
    """Deprecated."""


class PeeringConnectionOptionsRequestDict(TypedDict):
    allow_dns_resolution_from_remote_vpc: NotRequired[bool]
    allow_egress_from_local_classic_link_to_remote_vpc: NotRequired[bool]
    allow_egress_from_local_vpc_to_remote_classic_link: NotRequired[bool]
