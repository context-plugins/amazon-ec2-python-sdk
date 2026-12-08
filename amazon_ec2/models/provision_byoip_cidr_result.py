from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .byoip_cidr import ByoipCidr, ByoipCidrDict


class ProvisionByoipCidrResult(SdkBaseModel):
    byoip_cidr: Optional[ByoipCidr] = Field(default=UNSET, alias="ByoipCidr")


class ProvisionByoipCidrResultDict(TypedDict):
    byoip_cidr: NotRequired[ByoipCidrDict]
