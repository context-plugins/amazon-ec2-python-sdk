from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_internet_registry_association_cidr import (
    IpamInternetRegistryAssociationCidr,
    IpamInternetRegistryAssociationCidrDict,
)


class GetIpamInternetRegistryAssociationCidrsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    ipam_internet_registry_association_cidrs: Optional[list[IpamInternetRegistryAssociationCidr]] = Field(
        default=UNSET, alias="IpamInternetRegistryAssociationCidrs"
    )
    """The CIDRs registered with the internet registry."""


class GetIpamInternetRegistryAssociationCidrsResultDict(TypedDict):
    next_token: NotRequired[str]
    ipam_internet_registry_association_cidrs: NotRequired[list[IpamInternetRegistryAssociationCidrDict]]
