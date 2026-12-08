from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.target_environment import TargetEnvironmentOrStr


class InstanceExportDetails(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the resource being exported."""

    target_environment: Optional[TargetEnvironmentOrStr] = Field(default=UNSET, alias="TargetEnvironment")
    """The target virtualization environment."""


class InstanceExportDetailsDict(TypedDict):
    instance_id: NotRequired[str]
    target_environment: NotRequired[TargetEnvironmentOrStr]
