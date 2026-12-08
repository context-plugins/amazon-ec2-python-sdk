from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_recovery_modify_instance_maintenance_options_result import (
    AutoRecoveryModifyInstanceMaintenanceOptionsResultOrStr,
)
from .enums.reboot_migration import RebootMigrationOrStr


class ModifyInstanceMaintenanceOptionsResult(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    auto_recovery: Optional[AutoRecoveryModifyInstanceMaintenanceOptionsResultOrStr] = Field(
        default=UNSET, alias="AutoRecovery"
    )
    """Provides information on the current automatic recovery behavior of your instance."""

    reboot_migration: Optional[RebootMigrationOrStr] = Field(default=UNSET, alias="RebootMigration")
    """Specifies whether to attempt reboot migration during a user-initiated reboot of an instance that has a scheduled
    system-reboot event: default - Amazon EC2 attempts to migrate the instance to new hardware (reboot migration). If
    successful, the system-reboot event is cleared. If unsuccessful, an in-place reboot occurs and the event remains
    scheduled. disabled - Amazon EC2 keeps the instance on the same hardware (in-place reboot). The system-reboot event
    remains scheduled. This setting only applies to supported instances that have a scheduled reboot event. For more
    information, see Enable or disa"""


class ModifyInstanceMaintenanceOptionsResultDict(TypedDict):
    instance_id: NotRequired[str]
    auto_recovery: NotRequired[AutoRecoveryModifyInstanceMaintenanceOptionsResultOrStr]
    reboot_migration: NotRequired[RebootMigrationOrStr]
