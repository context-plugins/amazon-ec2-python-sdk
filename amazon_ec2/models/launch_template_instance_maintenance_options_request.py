from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_recovery_instance_maintenance_options_request import AutoRecoveryInstanceMaintenanceOptionsRequestOrStr


class LaunchTemplateInstanceMaintenanceOptionsRequest(SdkBaseModel):
    auto_recovery: Optional[AutoRecoveryInstanceMaintenanceOptionsRequestOrStr] = Field(
        default=UNSET, alias="AutoRecovery"
    )
    """Disables the automatic recovery behavior of your instance or sets it to default. For more information, see
    Simplified automatic recovery."""


class LaunchTemplateInstanceMaintenanceOptionsRequestDict(TypedDict):
    auto_recovery: NotRequired[AutoRecoveryInstanceMaintenanceOptionsRequestOrStr]
