from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.capacity_manager_status_enable_capacity_manager_result import (
    CapacityManagerStatusEnableCapacityManagerResultOrStr,
)


class EnableCapacityManagerResult(SdkBaseModel):
    capacity_manager_status: Optional[CapacityManagerStatusEnableCapacityManagerResultOrStr] = Field(
        default=UNSET, alias="CapacityManagerStatus"
    )
    """The current status of Capacity Manager after the enable operation."""

    organizations_access: Optional[bool] = Field(default=UNSET, alias="OrganizationsAccess")
    """Indicates whether Organizations access is enabled for cross-account data aggregation."""


class EnableCapacityManagerResultDict(TypedDict):
    capacity_manager_status: NotRequired[CapacityManagerStatusEnableCapacityManagerResultOrStr]
    organizations_access: NotRequired[bool]
