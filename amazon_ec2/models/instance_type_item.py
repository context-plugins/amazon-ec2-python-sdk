from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceTypeItem(SdkBaseModel):
    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type or wildcard pattern (for example, t3.* or m5.large)."""


class InstanceTypeItemDict(TypedDict):
    instance_type: NotRequired[str]
