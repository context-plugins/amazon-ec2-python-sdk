from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_log import FlowLog, FlowLogDict


class DescribeFlowLogsResult(SdkBaseModel):
    flow_logs: Optional[list[FlowLog]] = Field(default=UNSET, alias="FlowLogs")
    """Information about the flow logs."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to request the next page of items. This value is null when there are no more items to return."""


class DescribeFlowLogsResultDict(TypedDict):
    flow_logs: NotRequired[list[FlowLogDict]]
    next_token: NotRequired[str]
