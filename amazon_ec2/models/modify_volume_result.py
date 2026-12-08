from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .volume_modification import VolumeModification, VolumeModificationDict


class ModifyVolumeResult(SdkBaseModel):
    volume_modification: Optional[VolumeModification] = Field(default=UNSET, alias="VolumeModification")


class ModifyVolumeResultDict(TypedDict):
    volume_modification: NotRequired[VolumeModificationDict]
