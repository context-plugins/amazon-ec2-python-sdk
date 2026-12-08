from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_public_address_tag import IpamPublicAddressTag, IpamPublicAddressTagDict


class IpamPublicAddressTags(SdkBaseModel):
    eip_tags: Optional[list[IpamPublicAddressTag]] = Field(default=UNSET, alias="EipTags")
    """Tags for an Elastic IP address."""


class IpamPublicAddressTagsDict(TypedDict):
    eip_tags: NotRequired[list[IpamPublicAddressTagDict]]
