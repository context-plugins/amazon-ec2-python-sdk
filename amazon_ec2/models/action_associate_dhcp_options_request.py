from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssociateDhcpOptionsRequest(SdkBaseModel):
    action: Literal["AssociateDhcpOptions"] = Field(default="AssociateDhcpOptions", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dhcp_options_id: str = Field(alias="DhcpOptionsId")
    """The ID of the DHCP options set, or default to associate no DHCP options with the VPC."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAssociateDhcpOptionsRequestDict(TypedDict):
    action: Literal["AssociateDhcpOptions"]
    version: Literal["2016-11-15"]
    dhcp_options_id: str
    vpc_id: str
    dry_run: NotRequired[bool]
