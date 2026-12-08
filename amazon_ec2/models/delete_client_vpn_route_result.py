from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_route_status import ClientVpnRouteStatus, ClientVpnRouteStatusDict


class DeleteClientVpnRouteResult(SdkBaseModel):
    status: Optional[ClientVpnRouteStatus] = Field(default=UNSET, alias="Status")


class DeleteClientVpnRouteResultDict(TypedDict):
    status: NotRequired[ClientVpnRouteStatusDict]
