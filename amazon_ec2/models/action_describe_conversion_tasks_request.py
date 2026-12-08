from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeConversionTasksRequest(SdkBaseModel):
    action: Literal["DescribeConversionTasks"] = Field(default="DescribeConversionTasks", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    conversion_task_ids: Optional[list[str]] = Field(default=UNSET, alias="ConversionTaskIds")
    """The conversion task IDs."""


class ActionDescribeConversionTasksRequestDict(TypedDict):
    action: Literal["DescribeConversionTasks"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    conversion_task_ids: NotRequired[list[str]]
