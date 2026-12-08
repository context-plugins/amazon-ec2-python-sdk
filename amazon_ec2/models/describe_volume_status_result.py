from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .volume_status_item import VolumeStatusItem, VolumeStatusItemDict


class DescribeVolumeStatusResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    volume_statuses: Optional[list[VolumeStatusItem]] = Field(default=UNSET, alias="VolumeStatuses")
    """Information about the status of the volumes."""


class DescribeVolumeStatusResultDict(TypedDict):
    next_token: NotRequired[str]
    volume_statuses: NotRequired[list[VolumeStatusItemDict]]
