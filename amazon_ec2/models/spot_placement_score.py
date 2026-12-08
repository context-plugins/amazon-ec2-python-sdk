from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SpotPlacementScore(SdkBaseModel):
    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Region."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The Availability Zone."""

    score: Optional[int] = Field(default=UNSET, alias="Score")
    """The placement score, on a scale from 1 to 10. A score of 10 indicates that your Spot request is highly likely to
    succeed in this Region or Availability Zone. A score of 1 indicates that your Spot request is not likely to
    succeed."""


class SpotPlacementScoreDict(TypedDict):
    region: NotRequired[str]
    availability_zone_id: NotRequired[str]
    score: NotRequired[int]
