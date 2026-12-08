from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_data_result import MetricDataResult, MetricDataResultDict


class GetCapacityManagerMetricDataResult(SdkBaseModel):
    metric_data_results: Optional[list[MetricDataResult]] = Field(default=UNSET, alias="MetricDataResults")
    """The metric data points returned by the query. Each result contains dimension values, timestamp, and metric values
    with their associated statistics."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetCapacityManagerMetricDataResultDict(TypedDict):
    metric_data_results: NotRequired[list[MetricDataResultDict]]
    next_token: NotRequired[str]
