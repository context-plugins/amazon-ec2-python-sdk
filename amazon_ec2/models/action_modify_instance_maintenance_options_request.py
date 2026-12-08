from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_recovery_launch_template_instance_maintenance_options import (
    AutoRecoveryLaunchTemplateInstanceMaintenanceOptionsOrStr,
)
from .enums.reboot_migration import RebootMigrationOrStr


class ActionModifyInstanceMaintenanceOptionsRequest(SdkBaseModel):
    action: Literal["ModifyInstanceMaintenanceOptions"] = Field(
        default="ModifyInstanceMaintenanceOptions", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    auto_recovery: Optional[AutoRecoveryLaunchTemplateInstanceMaintenanceOptionsOrStr] = Field(
        default=UNSET, alias="AutoRecovery"
    )
    """Disables the automatic recovery behavior of your instance or sets it to default."""

    reboot_migration: Optional[RebootMigrationOrStr] = Field(default=UNSET, alias="RebootMigration")
    """Specifies whether to attempt reboot migration during a user-initiated reboot of an instance that has a scheduled
    system-reboot event: default - Amazon EC2 attempts to migrate the instance to new hardware (reboot migration). If
    successful, the system-reboot event is cleared. If unsuccessful, an in-place reboot occurs and the event remains
    scheduled. disabled - Amazon EC2 keeps the instance on the same hardware (in-place reboot). The system-reboot event
    remains scheduled. This setting only applies to supported instances that have a scheduled reboot event. For more
    information, see Enable or disa"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyInstanceMaintenanceOptionsRequestDict(TypedDict):
    action: Literal["ModifyInstanceMaintenanceOptions"]
    version: Literal["2016-11-15"]
    instance_id: str
    auto_recovery: NotRequired[AutoRecoveryLaunchTemplateInstanceMaintenanceOptionsOrStr]
    reboot_migration: NotRequired[RebootMigrationOrStr]
    dry_run: NotRequired[bool]
