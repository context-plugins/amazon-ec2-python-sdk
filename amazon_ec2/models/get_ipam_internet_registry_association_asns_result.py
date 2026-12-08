from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_internet_registry_association_asn import (
    IpamInternetRegistryAssociationAsn,
    IpamInternetRegistryAssociationAsnDict,
)


class GetIpamInternetRegistryAssociationAsnsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    ipam_internet_registry_association_asns: Optional[list[IpamInternetRegistryAssociationAsn]] = Field(
        default=UNSET, alias="IpamInternetRegistryAssociationAsns"
    )
    """The ASNs registered with the internet registry."""


class GetIpamInternetRegistryAssociationAsnsResultDict(TypedDict):
    next_token: NotRequired[str]
    ipam_internet_registry_association_asns: NotRequired[list[IpamInternetRegistryAssociationAsnDict]]
