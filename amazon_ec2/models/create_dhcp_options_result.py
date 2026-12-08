from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dhcp_options import DhcpOptions, DhcpOptionsDict


class CreateDhcpOptionsResult(SdkBaseModel):
    dhcp_options: Optional[DhcpOptions] = Field(default=UNSET, alias="DhcpOptions")


class CreateDhcpOptionsResultDict(TypedDict):
    dhcp_options: NotRequired[DhcpOptionsDict]
