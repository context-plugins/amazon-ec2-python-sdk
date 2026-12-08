from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coip_cidr import CoipCidr, CoipCidrDict


class CreateCoipCidrResult(SdkBaseModel):
    coip_cidr: Optional[CoipCidr] = Field(default=UNSET, alias="CoipCidr")


class CreateCoipCidrResultDict(TypedDict):
    coip_cidr: NotRequired[CoipCidrDict]
