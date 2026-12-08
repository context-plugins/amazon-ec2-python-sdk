from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceTypeInfoFromInstanceRequirements(SdkBaseModel):
    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The matching instance type."""


class InstanceTypeInfoFromInstanceRequirementsDict(TypedDict):
    instance_type: NotRequired[str]
