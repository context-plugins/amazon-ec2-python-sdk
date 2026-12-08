from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk_info import DiskInfo, DiskInfoDict
from .enums.encryption_support import EncryptionSupportOrStr
from .enums.nvme_support import NvmeSupportOrStr


class InstanceStorageInfo(SdkBaseModel):
    total_size_in_gb: Optional[int] = Field(default=UNSET, alias="TotalSizeInGB")
    """The total size of the disks, in GB."""

    disks: Optional[list[DiskInfo]] = Field(default=UNSET, alias="Disks")
    """Describes the disks that are available for the instance type."""

    nvme_support: Optional[NvmeSupportOrStr] = Field(default=UNSET, alias="NvmeSupport")
    """Indicates whether non-volatile memory express (NVMe) is supported."""

    encryption_support: Optional[EncryptionSupportOrStr] = Field(default=UNSET, alias="EncryptionSupport")
    """Indicates whether data is encrypted at rest."""


class InstanceStorageInfoDict(TypedDict):
    total_size_in_gb: NotRequired[int]
    disks: NotRequired[list[DiskInfoDict]]
    nvme_support: NotRequired[NvmeSupportOrStr]
    encryption_support: NotRequired[EncryptionSupportOrStr]
