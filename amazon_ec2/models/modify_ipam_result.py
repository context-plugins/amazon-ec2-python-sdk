from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam import Ipam, IpamDict


class ModifyIpamResult(SdkBaseModel):
    ipam: Optional[Ipam] = Field(default=UNSET, alias="Ipam")


class ModifyIpamResultDict(TypedDict):
    ipam: NotRequired[IpamDict]
