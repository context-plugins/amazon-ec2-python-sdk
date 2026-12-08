from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mac_modification_task import MacModificationTask, MacModificationTaskDict


class DescribeMacModificationTasksResult(SdkBaseModel):
    mac_modification_tasks: Optional[list[MacModificationTask]] = Field(default=UNSET, alias="MacModificationTasks")
    """Information about the tasks."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeMacModificationTasksResultDict(TypedDict):
    mac_modification_tasks: NotRequired[list[MacModificationTaskDict]]
    next_token: NotRequired[str]
