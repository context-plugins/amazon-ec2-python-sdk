from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_manager_dimension import CapacityManagerDimension, CapacityManagerDimensionDict


class GetCapacityManagerMetricDimensionsResult(SdkBaseModel):
    metric_dimension_results: Optional[list[CapacityManagerDimension]] = Field(
        default=UNSET, alias="MetricDimensionResults"
    )
    """The available dimension combinations that have data within the specified time range and filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetCapacityManagerMetricDimensionsResultDict(TypedDict):
    metric_dimension_results: NotRequired[list[CapacityManagerDimensionDict]]
    next_token: NotRequired[str]
