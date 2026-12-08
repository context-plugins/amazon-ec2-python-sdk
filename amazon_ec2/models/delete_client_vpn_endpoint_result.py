from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_endpoint_status import ClientVpnEndpointStatus, ClientVpnEndpointStatusDict


class DeleteClientVpnEndpointResult(SdkBaseModel):
    status: Optional[ClientVpnEndpointStatus] = Field(default=UNSET, alias="Status")


class DeleteClientVpnEndpointResultDict(TypedDict):
    status: NotRequired[ClientVpnEndpointStatusDict]
