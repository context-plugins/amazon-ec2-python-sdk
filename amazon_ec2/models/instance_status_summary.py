from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_instance_status_summary import StatusInstanceStatusSummaryOrStr
from .instance_status_details import InstanceStatusDetails, InstanceStatusDetailsDict


class InstanceStatusSummary(SdkBaseModel):
    details: Optional[list[InstanceStatusDetails]] = Field(default=UNSET, alias="Details")
    """The system instance health or application instance health."""

    status: Optional[StatusInstanceStatusSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The status."""


class InstanceStatusSummaryDict(TypedDict):
    details: NotRequired[list[InstanceStatusDetailsDict]]
    status: NotRequired[StatusInstanceStatusSummaryOrStr]
