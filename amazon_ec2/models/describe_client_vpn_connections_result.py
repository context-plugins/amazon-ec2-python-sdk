from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_connection import ClientVpnConnection, ClientVpnConnectionDict


class DescribeClientVpnConnectionsResult(SdkBaseModel):
    connections: Optional[list[ClientVpnConnection]] = Field(default=UNSET, alias="Connections")
    """Information about the active and terminated client connections."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeClientVpnConnectionsResultDict(TypedDict):
    connections: NotRequired[list[ClientVpnConnectionDict]]
    next_token: NotRequired[str]
