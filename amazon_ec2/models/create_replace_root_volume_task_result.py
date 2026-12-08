from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replace_root_volume_task import ReplaceRootVolumeTask, ReplaceRootVolumeTaskDict


class CreateReplaceRootVolumeTaskResult(SdkBaseModel):
    replace_root_volume_task: Optional[ReplaceRootVolumeTask] = Field(default=UNSET, alias="ReplaceRootVolumeTask")


class CreateReplaceRootVolumeTaskResultDict(TypedDict):
    replace_root_volume_task: NotRequired[ReplaceRootVolumeTaskDict]
