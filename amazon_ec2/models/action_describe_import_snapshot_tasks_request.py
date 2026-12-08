from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeImportSnapshotTasksRequest(SdkBaseModel):
    action: Literal["DescribeImportSnapshotTasks"] = Field(default="DescribeImportSnapshotTasks", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters."""

    import_task_ids: Optional[list[str]] = Field(default=UNSET, alias="ImportTaskIds")
    """A list of import snapshot task IDs."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned NextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the next page of results."""


class ActionDescribeImportSnapshotTasksRequestDict(TypedDict):
    action: Literal["DescribeImportSnapshotTasks"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    import_task_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
