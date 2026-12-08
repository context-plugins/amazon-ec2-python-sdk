from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_manager_supportability_score import (
    CapacityManagerSupportabilityScore,
    CapacityManagerSupportabilityScoreDict,
)
from .enums.aggregate_score import AggregateScoreOrStr


class GetCapacityManagerSupportabilityScoresResult(SdkBaseModel):
    aggregate_score: Optional[AggregateScoreOrStr] = Field(default=UNSET, alias="AggregateScore")
    """The score for all instance type and Availability Zone combinations in the request together. A high aggregate
    score with lower individual scores means that no single combination can support the full request, but the
    combinations together can."""

    capacity_manager_supportability_scores: Optional[list[CapacityManagerSupportabilityScore]] = Field(
        default=UNSET, alias="CapacityManagerSupportabilityScores"
    )
    """The score for each instance type and Availability Zone combination in the request."""


class GetCapacityManagerSupportabilityScoresResultDict(TypedDict):
    aggregate_score: NotRequired[AggregateScoreOrStr]
    capacity_manager_supportability_scores: NotRequired[list[CapacityManagerSupportabilityScoreDict]]
