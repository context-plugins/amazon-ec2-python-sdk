from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ipv6CidrAssociation(SdkBaseModel):
    ipv6_cidr: Optional[str] = Field(default=UNSET, alias="Ipv6Cidr")
    """The IPv6 CIDR block."""

    associated_resource: Optional[str] = Field(default=UNSET, alias="AssociatedResource")
    """The resource that's associated with the IPv6 CIDR block."""


class Ipv6CidrAssociationDict(TypedDict):
    ipv6_cidr: NotRequired[str]
    associated_resource: NotRequired[str]
