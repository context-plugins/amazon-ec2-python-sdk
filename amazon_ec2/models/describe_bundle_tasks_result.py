from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bundle_task import BundleTask, BundleTaskDict


class DescribeBundleTasksResult(SdkBaseModel):
    bundle_tasks: Optional[list[BundleTask]] = Field(default=UNSET, alias="BundleTasks")
    """Information about the bundle tasks."""


class DescribeBundleTasksResultDict(TypedDict):
    bundle_tasks: NotRequired[list[BundleTaskDict]]
