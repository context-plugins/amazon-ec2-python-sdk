from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_manager_condition import CapacityManagerCondition, CapacityManagerConditionDict
from .enums.group_by import GroupByOrStr
from .enums.metric_name import MetricNameOrStr


class ActionGetCapacityManagerMetricDataRequest(SdkBaseModel):
    action: Literal["GetCapacityManagerMetricData"] = Field(default="GetCapacityManagerMetricData", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    metric_names: list[MetricNameOrStr] = Field(alias="MetricNames")
    """The names of the metrics to retrieve. Maximum of 10 metrics per request."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The start time for the metric data query, in ISO 8601 format. The time range (end time - start time) must be a
    multiple of the specified period."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The end time for the metric data query, in ISO 8601 format. If the end time is beyond the latest ingested data,
    it will be automatically adjusted to the latest available data point."""

    period: int = Field(alias="Period")
    """The granularity, in seconds, of the returned data points."""

    group_by: Optional[list[GroupByOrStr]] = Field(default=UNSET, alias="GroupBy")
    """The dimensions by which to group the metric data. This determines how the data is aggregated and returned."""

    filter_by: Optional[list[CapacityManagerCondition]] = Field(default=UNSET, alias="FilterBy")
    """Conditions to filter the metric data. Each filter specifies a dimension, comparison operator ('equals', 'in'),
    and values to match against."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of data points to return. Valid range is 1 to 100,000. Use with NextToken for pagination of
    large result sets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results. Use this value in a subsequent call to retrieve additional data
    points."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetCapacityManagerMetricDataRequestDict(TypedDict):
    action: Literal["GetCapacityManagerMetricData"]
    version: Literal["2016-11-15"]
    metric_names: list[MetricNameOrStr]
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    period: int
    group_by: NotRequired[list[GroupByOrStr]]
    filter_by: NotRequired[list[CapacityManagerConditionDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
