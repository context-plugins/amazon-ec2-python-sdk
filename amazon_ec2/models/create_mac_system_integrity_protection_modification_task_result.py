from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mac_modification_task import MacModificationTask, MacModificationTaskDict


class CreateMacSystemIntegrityProtectionModificationTaskResult(SdkBaseModel):
    mac_modification_task: Optional[MacModificationTask] = Field(default=UNSET, alias="MacModificationTask")


class CreateMacSystemIntegrityProtectionModificationTaskResultDict(TypedDict):
    mac_modification_task: NotRequired[MacModificationTaskDict]
