from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_family import InstanceFamilyOrStr


class InstanceFamilyCreditSpecification(SdkBaseModel):
    instance_family: Optional[InstanceFamilyOrStr] = Field(default=UNSET, alias="InstanceFamily")
    """The instance family."""

    cpu_credits: Optional[str] = Field(default=UNSET, alias="CpuCredits")
    """The default credit option for CPU usage of the instance family. Valid values are standard and unlimited."""


class InstanceFamilyCreditSpecificationDict(TypedDict):
    instance_family: NotRequired[InstanceFamilyOrStr]
    cpu_credits: NotRequired[str]
