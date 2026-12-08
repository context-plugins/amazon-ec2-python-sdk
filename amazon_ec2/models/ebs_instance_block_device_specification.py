from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EbsInstanceBlockDeviceSpecification(SdkBaseModel):
    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The ID of the EBS volume."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the volume is deleted on instance termination."""


class EbsInstanceBlockDeviceSpecificationDict(TypedDict):
    volume_id: NotRequired[str]
    delete_on_termination: NotRequired[bool]
