from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_recovery_launch_template_instance_maintenance_options import (
    AutoRecoveryLaunchTemplateInstanceMaintenanceOptionsOrStr,
)


class LaunchTemplateInstanceMaintenanceOptions(SdkBaseModel):
    auto_recovery: Optional[AutoRecoveryLaunchTemplateInstanceMaintenanceOptionsOrStr] = Field(
        default=UNSET, alias="AutoRecovery"
    )
    """Disables the automatic recovery behavior of your instance or sets it to default."""


class LaunchTemplateInstanceMaintenanceOptionsDict(TypedDict):
    auto_recovery: NotRequired[AutoRecoveryLaunchTemplateInstanceMaintenanceOptionsOrStr]
