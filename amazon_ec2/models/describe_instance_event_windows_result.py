from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_event_window import InstanceEventWindow, InstanceEventWindowDict


class DescribeInstanceEventWindowsResult(SdkBaseModel):
    instance_event_windows: Optional[list[InstanceEventWindow]] = Field(default=UNSET, alias="InstanceEventWindows")
    """Information about the event windows."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeInstanceEventWindowsResultDict(TypedDict):
    instance_event_windows: NotRequired[list[InstanceEventWindowDict]]
    next_token: NotRequired[str]
