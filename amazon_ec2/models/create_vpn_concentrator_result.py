from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpn_concentrator import VpnConcentrator, VpnConcentratorDict


class CreateVpnConcentratorResult(SdkBaseModel):
    vpn_concentrator: Optional[VpnConcentrator] = Field(default=UNSET, alias="VpnConcentrator")


class CreateVpnConcentratorResultDict(TypedDict):
    vpn_concentrator: NotRequired[VpnConcentratorDict]
