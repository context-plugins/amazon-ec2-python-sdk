from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ImageRecycleBinInfo(SdkBaseModel):
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the AMI."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the AMI."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the AMI."""

    recycle_bin_enter_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RecycleBinEnterTime")
    """The date and time when the AMI entered the Recycle Bin."""

    recycle_bin_exit_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RecycleBinExitTime")
    """The date and time when the AMI is to be permanently deleted from the Recycle Bin."""


class ImageRecycleBinInfoDict(TypedDict):
    image_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    recycle_bin_enter_time: NotRequired[RFC3339DateTime]
    recycle_bin_exit_time: NotRequired[RFC3339DateTime]
