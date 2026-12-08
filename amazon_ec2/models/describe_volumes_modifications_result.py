from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .volume_modification import VolumeModification, VolumeModificationDict


class DescribeVolumesModificationsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    volumes_modifications: Optional[list[VolumeModification]] = Field(default=UNSET, alias="VolumesModifications")
    """Information about the volume modifications."""


class DescribeVolumesModificationsResultDict(TypedDict):
    next_token: NotRequired[str]
    volumes_modifications: NotRequired[list[VolumeModificationDict]]
