from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceSpecification(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The instance to specify which volumes should be snapshotted."""

    exclude_boot_volume: Optional[bool] = Field(default=UNSET, alias="ExcludeBootVolume")
    """Excludes the root volume from being snapshotted."""

    exclude_data_volume_ids: Optional[list[str]] = Field(default=UNSET, alias="ExcludeDataVolumeIds")
    """The IDs of the data (non-root) volumes to exclude from the multi-volume snapshot set. If you specify the ID of
    the root volume, the request fails. To exclude the root volume, use ExcludeBootVolume. You can specify up to 40
    volume IDs per request."""


class InstanceSpecificationDict(TypedDict):
    instance_id: str
    exclude_boot_volume: NotRequired[bool]
    exclude_data_volume_ids: NotRequired[list[str]]
