from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_volume_status_info import StatusVolumeStatusInfoOrStr
from .volume_status_details import VolumeStatusDetails, VolumeStatusDetailsDict


class VolumeStatusInfo(SdkBaseModel):
    details: Optional[list[VolumeStatusDetails]] = Field(default=UNSET, alias="Details")
    """The details of the volume status."""

    status: Optional[StatusVolumeStatusInfoOrStr] = Field(default=UNSET, alias="Status")
    """The status of the volume."""


class VolumeStatusInfoDict(TypedDict):
    details: NotRequired[list[VolumeStatusDetailsDict]]
    status: NotRequired[StatusVolumeStatusInfoOrStr]
