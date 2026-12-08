from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subnet import Subnet, SubnetDict


class CreateSubnetResult(SdkBaseModel):
    subnet: Optional[Subnet] = Field(default=UNSET, alias="Subnet")


class CreateSubnetResultDict(TypedDict):
    subnet: NotRequired[SubnetDict]
