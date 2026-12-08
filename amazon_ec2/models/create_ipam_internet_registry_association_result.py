from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_internet_registry_association import IpamInternetRegistryAssociation, IpamInternetRegistryAssociationDict


class CreateIpamInternetRegistryAssociationResult(SdkBaseModel):
    ipam_internet_registry_association: Optional[IpamInternetRegistryAssociation] = Field(
        default=UNSET, alias="IpamInternetRegistryAssociation"
    )


class CreateIpamInternetRegistryAssociationResultDict(TypedDict):
    ipam_internet_registry_association: NotRequired[IpamInternetRegistryAssociationDict]
