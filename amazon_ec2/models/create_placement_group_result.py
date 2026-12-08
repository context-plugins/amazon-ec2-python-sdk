from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .placement_group import PlacementGroup, PlacementGroupDict


class CreatePlacementGroupResult(SdkBaseModel):
    placement_group: Optional[PlacementGroup] = Field(default=UNSET, alias="PlacementGroup")


class CreatePlacementGroupResultDict(TypedDict):
    placement_group: NotRequired[PlacementGroupDict]
