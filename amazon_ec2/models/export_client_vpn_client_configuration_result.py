from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportClientVpnClientConfigurationResult(SdkBaseModel):
    client_configuration: Optional[str] = Field(default=UNSET, alias="ClientConfiguration")
    """The contents of the Client VPN endpoint configuration file."""


class ExportClientVpnClientConfigurationResultDict(TypedDict):
    client_configuration: NotRequired[str]
