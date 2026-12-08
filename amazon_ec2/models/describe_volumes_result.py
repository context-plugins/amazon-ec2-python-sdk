from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .volume import Volume, VolumeDict


class DescribeVolumesResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    volumes: Optional[list[Volume]] = Field(default=UNSET, alias="Volumes")
    """Information about the volumes."""


class DescribeVolumesResultDict(TypedDict):
    next_token: NotRequired[str]
    volumes: NotRequired[list[VolumeDict]]
