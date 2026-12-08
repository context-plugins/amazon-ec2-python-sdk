from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_without_capacityreservation import ResourceTypeWithoutCapacityreservationOrStr


class IpamPoolSourceResourceRequest(SdkBaseModel):
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The source resource ID."""

    resource_type: Optional[ResourceTypeWithoutCapacityreservationOrStr] = Field(default=UNSET, alias="ResourceType")
    """The source resource type."""

    resource_region: Optional[str] = Field(default=UNSET, alias="ResourceRegion")
    """The source resource Region."""

    resource_owner: Optional[str] = Field(default=UNSET, alias="ResourceOwner")
    """The source resource owner."""


class IpamPoolSourceResourceRequestDict(TypedDict):
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeWithoutCapacityreservationOrStr]
    resource_region: NotRequired[str]
    resource_owner: NotRequired[str]
