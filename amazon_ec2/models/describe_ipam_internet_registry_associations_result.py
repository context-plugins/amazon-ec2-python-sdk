from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_internet_registry_association import IpamInternetRegistryAssociation, IpamInternetRegistryAssociationDict


class DescribeIpamInternetRegistryAssociationsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    ipam_internet_registry_associations: Optional[list[IpamInternetRegistryAssociation]] = Field(
        default=UNSET, alias="IpamInternetRegistryAssociations"
    )
    """The internet registry associations."""


class DescribeIpamInternetRegistryAssociationsResultDict(TypedDict):
    next_token: NotRequired[str]
    ipam_internet_registry_associations: NotRequired[list[IpamInternetRegistryAssociationDict]]
