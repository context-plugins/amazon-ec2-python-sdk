from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ptr_update_status import PtrUpdateStatus, PtrUpdateStatusDict


class AddressAttribute(SdkBaseModel):
    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """The public IP address."""

    allocation_id: Optional[str] = Field(default=UNSET, alias="AllocationId")
    """[EC2-VPC] The allocation ID."""

    ptr_record: Optional[str] = Field(default=UNSET, alias="PtrRecord")
    """The pointer (PTR) record for the IP address."""

    ptr_record_update: Optional[PtrUpdateStatus] = Field(default=UNSET, alias="PtrRecordUpdate")


class AddressAttributeDict(TypedDict):
    public_ip: NotRequired[str]
    allocation_id: NotRequired[str]
    ptr_record: NotRequired[str]
    ptr_record_update: NotRequired[PtrUpdateStatusDict]
