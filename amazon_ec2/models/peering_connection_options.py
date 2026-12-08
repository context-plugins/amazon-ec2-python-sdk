from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PeeringConnectionOptions(SdkBaseModel):
    allow_dns_resolution_from_remote_vpc: Optional[bool] = Field(default=UNSET, alias="AllowDnsResolutionFromRemoteVpc")
    """If true, the public DNS hostnames of instances in the specified VPC resolve to private IP addresses when queried
    from instances in the peer VPC."""

    allow_egress_from_local_classic_link_to_remote_vpc: Optional[bool] = Field(
        default=UNSET, alias="AllowEgressFromLocalClassicLinkToRemoteVpc"
    )
    """Deprecated."""

    allow_egress_from_local_vpc_to_remote_classic_link: Optional[bool] = Field(
        default=UNSET, alias="AllowEgressFromLocalVpcToRemoteClassicLink"
    )
    """Deprecated."""


class PeeringConnectionOptionsDict(TypedDict):
    allow_dns_resolution_from_remote_vpc: NotRequired[bool]
    allow_egress_from_local_classic_link_to_remote_vpc: NotRequired[bool]
    allow_egress_from_local_vpc_to_remote_classic_link: NotRequired[bool]
