from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.score import ScoreOrStr


class CapacityManagerSupportabilityScore(SdkBaseModel):
    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone."""

    score: Optional[ScoreOrStr] = Field(default=UNSET, alias="Score")
    """How well the combination can support the requested capacity right now. high means that the combination holds
    several times the requested amount. medium means that it can cover the request with little to spare. low means that
    it holds less than the requested amount."""


class CapacityManagerSupportabilityScoreDict(TypedDict):
    instance_type: NotRequired[str]
    availability_zone_id: NotRequired[str]
    score: NotRequired[ScoreOrStr]
