from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk_image_detail import DiskImageDetail, DiskImageDetailDict
from .volume_detail import VolumeDetail, VolumeDetailDict


class ImportVolumeRequest(SdkBaseModel):
    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone for the resulting EBS volume. Either AvailabilityZone or AvailabilityZoneId must
    be specified, but not both."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone for the resulting EBS volume. Either AvailabilityZone or AvailabilityZoneId must be
    specified, but not both."""

    image: DiskImageDetail = Field(alias="Image")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the volume."""

    volume: VolumeDetail = Field(alias="Volume")


class ImportVolumeRequestDict(TypedDict):
    availability_zone_id: NotRequired[str]
    dry_run: NotRequired[bool]
    availability_zone: NotRequired[str]
    image: DiskImageDetailDict
    description: NotRequired[str]
    volume: VolumeDetailDict
