from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.capacity_manager_status_update_capacity_manager_organizations_access_result import (
    CapacityManagerStatusUpdateCapacityManagerOrganizationsAccessResultOrStr,
)


class UpdateCapacityManagerOrganizationsAccessResult(SdkBaseModel):
    capacity_manager_status: Optional[CapacityManagerStatusUpdateCapacityManagerOrganizationsAccessResultOrStr] = Field(
        default=UNSET, alias="CapacityManagerStatus"
    )
    """The current status of Capacity Manager after the update operation."""

    organizations_access: Optional[bool] = Field(default=UNSET, alias="OrganizationsAccess")
    """The updated Organizations access setting indicating whether cross-account data aggregation is enabled."""


class UpdateCapacityManagerOrganizationsAccessResultDict(TypedDict):
    capacity_manager_status: NotRequired[CapacityManagerStatusUpdateCapacityManagerOrganizationsAccessResultOrStr]
    organizations_access: NotRequired[bool]
