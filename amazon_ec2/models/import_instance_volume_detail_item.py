from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk_image_description import DiskImageDescription, DiskImageDescriptionDict
from .disk_image_volume_description import DiskImageVolumeDescription, DiskImageVolumeDescriptionDict


class ImportInstanceVolumeDetailItem(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone where the resulting instance will reside."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone where the resulting instance will reside."""

    bytes_converted: Optional[int] = Field(default=UNSET, alias="BytesConverted")
    """The number of bytes converted so far."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the task."""

    image: Optional[DiskImageDescription] = Field(default=UNSET, alias="Image")
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the import of this particular disk image."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status information or errors related to the disk image."""

    volume: Optional[DiskImageVolumeDescription] = Field(default=UNSET, alias="Volume")


class ImportInstanceVolumeDetailItemDict(TypedDict):
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    bytes_converted: NotRequired[int]
    description: NotRequired[str]
    image: NotRequired[DiskImageDescriptionDict]
    status: NotRequired[str]
    status_message: NotRequired[str]
    volume: NotRequired[DiskImageVolumeDescriptionDict]
