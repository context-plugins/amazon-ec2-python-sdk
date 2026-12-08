from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc import Vpc, VpcDict


class CreateDefaultVpcResult(SdkBaseModel):
    vpc: Optional[Vpc] = Field(default=UNSET, alias="Vpc")


class CreateDefaultVpcResultDict(TypedDict):
    vpc: NotRequired[VpcDict]
