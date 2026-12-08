from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .placement_group import PlacementGroup, PlacementGroupDict


class DescribePlacementGroupsResult(SdkBaseModel):
    placement_groups: Optional[list[PlacementGroup]] = Field(default=UNSET, alias="PlacementGroups")
    """Information about the placement groups."""


class DescribePlacementGroupsResultDict(TypedDict):
    placement_groups: NotRequired[list[PlacementGroupDict]]
