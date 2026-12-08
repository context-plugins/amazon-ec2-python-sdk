from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VolumeStatusAttachmentStatus(SdkBaseModel):
    io_performance: Optional[str] = Field(default=UNSET, alias="IoPerformance")
    """The maximum IOPS supported by the attached instance."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the attached instance."""


class VolumeStatusAttachmentStatusDict(TypedDict):
    io_performance: NotRequired[str]
    instance_id: NotRequired[str]
