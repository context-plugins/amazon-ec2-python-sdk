from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_client_vpn_connection_status import CodeClientVpnConnectionStatusOrStr


class ClientVpnConnectionStatus(SdkBaseModel):
    code: Optional[CodeClientVpnConnectionStatusOrStr] = Field(default=UNSET, alias="Code")
    """The state of the client connection."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message about the status of the client connection, if applicable."""


class ClientVpnConnectionStatusDict(TypedDict):
    code: NotRequired[CodeClientVpnConnectionStatusOrStr]
    message: NotRequired[str]
