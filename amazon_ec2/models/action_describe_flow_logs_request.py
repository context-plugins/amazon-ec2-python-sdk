from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeFlowLogsRequest(SdkBaseModel):
    action: Literal["DescribeFlowLogs"] = Field(default="DescribeFlowLogs", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filter: Optional[list[Filter]] = Field(default=UNSET, alias="Filter")
    """One or more filters. deliver-log-status - The status of the logs delivery (SUCCESS | FAILED).
    log-destination-type - The type of destination for the flow log data (cloud-watch-logs | s3 |
    kinesis-data-firehose). flow-log-id - The ID of the flow log. log-group-name - The name of the log group.
    resource-id - The ID of the VPC, subnet, or network interface. traffic-type - The type of traffic (ACCEPT | REJECT |
    ALL). tag: - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the
    tag value as the filter value. For example, to find all resources that h"""

    flow_log_ids: Optional[list[str]] = Field(default=UNSET, alias="FlowLogIds")
    """One or more flow log IDs. Constraint: Maximum of 1000 flow log IDs."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to request the next page of items. Pagination continues from the end of the items returned by the
    previous request."""


class ActionDescribeFlowLogsRequestDict(TypedDict):
    action: Literal["DescribeFlowLogs"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filter: NotRequired[list[FilterDict]]
    flow_log_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
