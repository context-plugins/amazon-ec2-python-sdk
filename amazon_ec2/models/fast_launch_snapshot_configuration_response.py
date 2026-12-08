from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FastLaunchSnapshotConfigurationResponse(SdkBaseModel):
    target_resource_count: Optional[int] = Field(default=UNSET, alias="TargetResourceCount")
    """The number of pre-provisioned snapshots requested to keep on hand for a Windows fast launch enabled AMI."""


class FastLaunchSnapshotConfigurationResponseDict(TypedDict):
    target_resource_count: NotRequired[int]
