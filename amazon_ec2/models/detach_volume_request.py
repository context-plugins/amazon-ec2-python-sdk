from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetachVolumeRequest(SdkBaseModel):
    device: Optional[str] = Field(default=UNSET, alias="Device")
    """The device name."""

    force: Optional[bool] = Field(default=UNSET, alias="Force")
    """Forces detachment if the previous detachment attempt did not occur cleanly (for example, logging into an
    instance, unmounting the volume, and detaching normally). This option can lead to data loss or a corrupted file
    system. Use this option only as a last resort to detach a volume from a failed instance. The instance won't have an
    opportunity to flush file system caches or file system metadata. If you use this option, you must perform file
    system check and repair procedures."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance. If you are detaching a Multi-Attach enabled volume, you must specify an instance ID."""

    volume_id: str = Field(alias="VolumeId")
    """The ID of the volume."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DetachVolumeRequestDict(TypedDict):
    device: NotRequired[str]
    force: NotRequired[bool]
    instance_id: NotRequired[str]
    volume_id: str
    dry_run: NotRequired[bool]
