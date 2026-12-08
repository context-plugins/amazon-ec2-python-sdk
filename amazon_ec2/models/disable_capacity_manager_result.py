from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.capacity_manager_status import CapacityManagerStatusOrStr


class DisableCapacityManagerResult(SdkBaseModel):
    capacity_manager_status: Optional[CapacityManagerStatusOrStr] = Field(default=UNSET, alias="CapacityManagerStatus")
    """The current status of Capacity Manager after the disable operation."""

    organizations_access: Optional[bool] = Field(default=UNSET, alias="OrganizationsAccess")
    """Indicates whether Organizations access is enabled. This will be false after disabling Capacity Manager."""


class DisableCapacityManagerResultDict(TypedDict):
    capacity_manager_status: NotRequired[CapacityManagerStatusOrStr]
    organizations_access: NotRequired[bool]
