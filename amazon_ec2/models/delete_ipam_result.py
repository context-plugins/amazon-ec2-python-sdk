from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam import Ipam, IpamDict


class DeleteIpamResult(SdkBaseModel):
    ipam: Optional[Ipam] = Field(default=UNSET, alias="Ipam")


class DeleteIpamResultDict(TypedDict):
    ipam: NotRequired[IpamDict]
