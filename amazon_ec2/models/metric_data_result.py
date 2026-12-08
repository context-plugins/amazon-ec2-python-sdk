from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_manager_dimension import CapacityManagerDimension, CapacityManagerDimensionDict
from .metric_value import MetricValue, MetricValueDict


class MetricDataResult(SdkBaseModel):
    dimension: Optional[CapacityManagerDimension] = Field(default=UNSET, alias="Dimension")
    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The timestamp for this data point, indicating when the capacity usage occurred."""

    metric_values: Optional[list[MetricValue]] = Field(default=UNSET, alias="MetricValues")
    """The metric values and statistics for this data point, containing the actual capacity usage numbers."""


class MetricDataResultDict(TypedDict):
    dimension: NotRequired[CapacityManagerDimensionDict]
    timestamp: NotRequired[RFC3339DateTime]
    metric_values: NotRequired[list[MetricValueDict]]
