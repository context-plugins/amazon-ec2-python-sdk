from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScheduledInstancesEbs(SdkBaseModel):
    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the volume is deleted on instance termination."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether the volume is encrypted. You can attached encrypted volumes only to instances that support
    them."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """The number of I/O operations per second (IOPS) to provision for a gp3, io1, or io2 volume."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot."""

    volume_size: Optional[int] = Field(default=UNSET, alias="VolumeSize")
    """The size of the volume, in GiB. Default: If you're creating the volume from a snapshot and don't specify a volume
    size, the default is the snapshot size."""

    volume_type: Optional[str] = Field(default=UNSET, alias="VolumeType")
    """The volume type. Default: gp2"""


class ScheduledInstancesEbsDict(TypedDict):
    delete_on_termination: NotRequired[bool]
    encrypted: NotRequired[bool]
    iops: NotRequired[int]
    snapshot_id: NotRequired[str]
    volume_size: NotRequired[int]
    volume_type: NotRequired[str]
