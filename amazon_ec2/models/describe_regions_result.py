from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .region import Region, RegionDict


class DescribeRegionsResult(SdkBaseModel):
    regions: Optional[list[Region]] = Field(default=UNSET, alias="Regions")
    """Information about the Regions."""


class DescribeRegionsResultDict(TypedDict):
    regions: NotRequired[list[RegionDict]]
