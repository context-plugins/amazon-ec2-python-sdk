from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_manager_condition import CapacityManagerCondition, CapacityManagerConditionDict
from .enums.group_by import GroupByOrStr
from .enums.metric_name import MetricNameOrStr


class ActionGetCapacityManagerMetricDimensionsRequest(SdkBaseModel):
    action: Literal["GetCapacityManagerMetricDimensions"] = Field(
        default="GetCapacityManagerMetricDimensions", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    group_by: list[GroupByOrStr] = Field(alias="GroupBy")
    """The dimensions to group by when retrieving available dimension values. This determines which dimension
    combinations are returned. Required parameter."""

    filter_by: Optional[list[CapacityManagerCondition]] = Field(default=UNSET, alias="FilterBy")
    """Conditions to filter which dimension values are returned. Each filter specifies a dimension, comparison operator,
    and values to match against."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The start time for the dimension query, in ISO 8601 format. Only dimensions with data in this time range will be
    returned."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The end time for the dimension query, in ISO 8601 format. Only dimensions with data in this time range will be
    returned."""

    metric_names: list[MetricNameOrStr] = Field(alias="MetricNames")
    """The metric names to use as an additional filter when retrieving dimensions. Only dimensions that have data for
    these metrics will be returned. Required parameter with maximum size of 1 for v1."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of dimension combinations to return. Valid range is 1 to 1000. Use with NextToken for
    pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results. Use this value in a subsequent call to retrieve additional dimension
    values."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetCapacityManagerMetricDimensionsRequestDict(TypedDict):
    action: Literal["GetCapacityManagerMetricDimensions"]
    version: Literal["2016-11-15"]
    group_by: list[GroupByOrStr]
    filter_by: NotRequired[list[CapacityManagerConditionDict]]
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    metric_names: list[MetricNameOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
