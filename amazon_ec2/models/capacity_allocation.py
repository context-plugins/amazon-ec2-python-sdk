from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_allocation_metadata_entry import CapacityAllocationMetadataEntry, CapacityAllocationMetadataEntryDict
from .enums.allocation_type import AllocationTypeOrStr


class CapacityAllocation(SdkBaseModel):
    allocation_type: Optional[AllocationTypeOrStr] = Field(default=UNSET, alias="AllocationType")
    """The usage type. used indicates that the instance capacity is in use by instances that are running in the Capacity
    Reservation."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The amount of instance capacity associated with the usage. For example a value of 4 indicates that instance
    capacity for 4 instances is currently in use."""

    allocation_metadata: Optional[list[CapacityAllocationMetadataEntry]] = Field(
        default=UNSET, alias="AllocationMetadata"
    )
    """Additional metadata associated with the capacity allocation. Each entry contains a key-value pair providing
    context about the allocation."""


class CapacityAllocationDict(TypedDict):
    allocation_type: NotRequired[AllocationTypeOrStr]
    count: NotRequired[int]
    allocation_metadata: NotRequired[list[CapacityAllocationMetadataEntryDict]]
