from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .volume import Volume, VolumeDict


class CopyVolumesResult(SdkBaseModel):
    volumes: Optional[list[Volume]] = Field(default=UNSET, alias="Volumes")
    """Information about the volume copy."""


class CopyVolumesResultDict(TypedDict):
    volumes: NotRequired[list[VolumeDict]]
