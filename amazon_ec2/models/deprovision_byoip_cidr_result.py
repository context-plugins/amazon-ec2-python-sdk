from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .byoip_cidr import ByoipCidr, ByoipCidrDict


class DeprovisionByoipCidrResult(SdkBaseModel):
    byoip_cidr: Optional[ByoipCidr] = Field(default=UNSET, alias="ByoipCidr")


class DeprovisionByoipCidrResultDict(TypedDict):
    byoip_cidr: NotRequired[ByoipCidrDict]
