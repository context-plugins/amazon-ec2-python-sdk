from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .byoasn import Byoasn, ByoasnDict


class DeprovisionIpamByoasnResult(SdkBaseModel):
    byoasn: Optional[Byoasn] = Field(default=UNSET, alias="Byoasn")


class DeprovisionIpamByoasnResultDict(TypedDict):
    byoasn: NotRequired[ByoasnDict]
