from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddIpamOperatingRegion(SdkBaseModel):
    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The name of the operating Region."""


class AddIpamOperatingRegionDict(TypedDict):
    region_name: NotRequired[str]
