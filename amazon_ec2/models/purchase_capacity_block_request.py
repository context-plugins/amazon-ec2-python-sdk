from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_platform_variant_fjzewc import InstancePlatformVariantFjzewcOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class PurchaseCapacityBlockRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the Capacity Block during launch."""

    capacity_block_offering_id: str = Field(alias="CapacityBlockOfferingId")
    """The ID of the Capacity Block offering."""

    instance_platform: InstancePlatformVariantFjzewcOrStr = Field(alias="InstancePlatform")
    """The type of operating system for which to reserve capacity."""


class PurchaseCapacityBlockRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    capacity_block_offering_id: str
    instance_platform: InstancePlatformVariantFjzewcOrStr
