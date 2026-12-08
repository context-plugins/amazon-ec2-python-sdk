from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_boolean_value import AttributeBooleanValue, AttributeBooleanValueDict


class ModifyVolumeAttributeRequest(SdkBaseModel):
    auto_enable_io: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="AutoEnableIO")
    volume_id: str = Field(alias="VolumeId")
    """The ID of the volume."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ModifyVolumeAttributeRequestDict(TypedDict):
    auto_enable_io: NotRequired[AttributeBooleanValueDict]
    volume_id: str
    dry_run: NotRequired[bool]
