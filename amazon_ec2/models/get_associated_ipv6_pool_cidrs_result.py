from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipv6_cidr_association import Ipv6CidrAssociation, Ipv6CidrAssociationDict


class GetAssociatedIpv6PoolCidrsResult(SdkBaseModel):
    ipv6_cidr_associations: Optional[list[Ipv6CidrAssociation]] = Field(default=UNSET, alias="Ipv6CidrAssociations")
    """Information about the IPv6 CIDR block associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetAssociatedIpv6PoolCidrsResultDict(TypedDict):
    ipv6_cidr_associations: NotRequired[list[Ipv6CidrAssociationDict]]
    next_token: NotRequired[str]
