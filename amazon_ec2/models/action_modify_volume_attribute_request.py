from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_boolean_value import AttributeBooleanValue, AttributeBooleanValueDict


class ActionModifyVolumeAttributeRequest(SdkBaseModel):
    action: Literal["ModifyVolumeAttribute"] = Field(default="ModifyVolumeAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    auto_enable_io: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="AutoEnableIO")
    volume_id: str = Field(alias="VolumeId")
    """The ID of the volume."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyVolumeAttributeRequestDict(TypedDict):
    action: Literal["ModifyVolumeAttribute"]
    version: Literal["2016-11-15"]
    auto_enable_io: NotRequired[AttributeBooleanValueDict]
    volume_id: str
    dry_run: NotRequired[bool]
