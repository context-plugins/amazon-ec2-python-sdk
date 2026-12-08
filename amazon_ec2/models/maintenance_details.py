from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class MaintenanceDetails(SdkBaseModel):
    pending_maintenance: Optional[str] = Field(default=UNSET, alias="PendingMaintenance")
    """Verify existence of a pending maintenance."""

    maintenance_auto_applied_after: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="MaintenanceAutoAppliedAfter"
    )
    """The timestamp after which Amazon Web Services will automatically apply maintenance."""

    last_maintenance_applied: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastMaintenanceApplied")
    """Timestamp of last applied maintenance."""


class MaintenanceDetailsDict(TypedDict):
    pending_maintenance: NotRequired[str]
    maintenance_auto_applied_after: NotRequired[RFC3339DateTime]
    last_maintenance_applied: NotRequired[RFC3339DateTime]
