from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_volume_status_details import NameVolumeStatusDetailsOrStr


class VolumeStatusDetails(SdkBaseModel):
    name: Optional[NameVolumeStatusDetailsOrStr] = Field(default=UNSET, alias="Name")
    """The name of the volume status. io-enabled - Indicates the volume I/O status. For more information, see Amazon EBS
    volume status checks. io-performance - Indicates the volume performance status. For more information, see Amazon EBS
    volume status checks. initialization-state - Indicates the status of the volume initialization process. For more
    information, see Initialize Amazon EBS volumes."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The intended status of the volume status."""


class VolumeStatusDetailsDict(TypedDict):
    name: NotRequired[NameVolumeStatusDetailsOrStr]
    status: NotRequired[str]
