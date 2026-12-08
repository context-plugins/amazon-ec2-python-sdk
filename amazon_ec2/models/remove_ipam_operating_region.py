from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RemoveIpamOperatingRegion(SdkBaseModel):
    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The name of the operating Region you want to remove."""


class RemoveIpamOperatingRegionDict(TypedDict):
    region_name: NotRequired[str]
