from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetInstanceUefiDataResult(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance from which to retrieve the UEFI data."""

    uefi_data: Optional[str] = Field(default=UNSET, alias="UefiData")
    """Base64 representation of the non-volatile UEFI variable store."""


class GetInstanceUefiDataResultDict(TypedDict):
    instance_id: NotRequired[str]
    uefi_data: NotRequired[str]
