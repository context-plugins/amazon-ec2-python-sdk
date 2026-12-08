from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bundle_task import BundleTask, BundleTaskDict


class BundleInstanceResult(SdkBaseModel):
    bundle_task: Optional[BundleTask] = Field(default=UNSET, alias="BundleTask")


class BundleInstanceResultDict(TypedDict):
    bundle_task: NotRequired[BundleTaskDict]
