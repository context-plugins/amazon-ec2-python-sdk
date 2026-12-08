from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bundle_task import BundleTask, BundleTaskDict


class CancelBundleTaskResult(SdkBaseModel):
    bundle_task: Optional[BundleTask] = Field(default=UNSET, alias="BundleTask")


class CancelBundleTaskResultDict(TypedDict):
    bundle_task: NotRequired[BundleTaskDict]
