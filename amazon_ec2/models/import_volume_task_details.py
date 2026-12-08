from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk_image_description import DiskImageDescription, DiskImageDescriptionDict
from .disk_image_volume_description import DiskImageVolumeDescription, DiskImageVolumeDescriptionDict


class ImportVolumeTaskDetails(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone where the resulting volume will reside."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone where the resulting volume will reside."""

    bytes_converted: Optional[int] = Field(default=UNSET, alias="BytesConverted")
    """The number of bytes converted so far."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description you provided when starting the import volume task."""

    image: Optional[DiskImageDescription] = Field(default=UNSET, alias="Image")
    volume: Optional[DiskImageVolumeDescription] = Field(default=UNSET, alias="Volume")


class ImportVolumeTaskDetailsDict(TypedDict):
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    bytes_converted: NotRequired[int]
    description: NotRequired[str]
    image: NotRequired[DiskImageDescriptionDict]
    volume: NotRequired[DiskImageVolumeDescriptionDict]
