from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeMacModificationTasksRequest(SdkBaseModel):
    action: Literal["DescribeMacModificationTasks"] = Field(default="DescribeMacModificationTasks", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Specifies one or more filters for the request: instance-id - The ID of the instance for which the task was
    created. task-state - The state of the task (successful | failed | in-progress | pending).
    mac-system-integrity-protection-configuration.sip-status - The overall SIP state requested in the task (enabled |
    disabled). start-time - The date and time the task was created. task-type - The type of task (sip-modification |
    volume-ownership-delegation)."""

    mac_modification_task_ids: Optional[list[str]] = Field(default=UNSET, alias="MacModificationTaskIds")
    """The ID of task."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results can be seen by
    sending another request with the returned nextToken value. This value can be between 5 and 500. If maxResults is
    given a larger value than 500, you receive an error."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""


class ActionDescribeMacModificationTasksRequestDict(TypedDict):
    action: Literal["DescribeMacModificationTasks"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    mac_modification_task_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
