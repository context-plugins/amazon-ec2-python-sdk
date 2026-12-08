from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_interface import NetworkInterface, NetworkInterfaceDict


class CreateNetworkInterfaceResult(SdkBaseModel):
    network_interface: Optional[NetworkInterface] = Field(default=UNSET, alias="NetworkInterface")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class CreateNetworkInterfaceResultDict(TypedDict):
    network_interface: NotRequired[NetworkInterfaceDict]
    client_token: NotRequired[str]
