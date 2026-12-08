from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_query import DataQuery, DataQueryDict


class ActionGetAwsNetworkPerformanceDataRequest(SdkBaseModel):
    action: Literal["GetAwsNetworkPerformanceData"] = Field(default="GetAwsNetworkPerformanceData", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    data_queries: Optional[list[DataQuery]] = Field(default=UNSET, alias="DataQueries")
    """A list of network performance data queries."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The starting time for the performance data request. The starting time must be formatted as yyyy-mm-ddThh:mm:ss.
    For example, 2022-06-10T12:00:00.000Z."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The ending time for the performance data request. The end time must be formatted as yyyy-mm-ddThh:mm:ss. For
    example, 2022-06-12T12:00:00.000Z."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetAwsNetworkPerformanceDataRequestDict(TypedDict):
    action: Literal["GetAwsNetworkPerformanceData"]
    version: Literal["2016-11-15"]
    data_queries: NotRequired[list[DataQueryDict]]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
