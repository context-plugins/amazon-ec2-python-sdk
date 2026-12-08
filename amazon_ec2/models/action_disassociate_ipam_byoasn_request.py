from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisassociateIpamByoasnRequest(SdkBaseModel):
    action: Literal["DisassociateIpamByoasn"] = Field(default="DisassociateIpamByoasn", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    asn: str = Field(alias="Asn")
    """A public 2-byte or 4-byte ASN."""

    cidr: str = Field(alias="Cidr")
    """A BYOIP CIDR."""


class ActionDisassociateIpamByoasnRequestDict(TypedDict):
    action: Literal["DisassociateIpamByoasn"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    asn: str
    cidr: str
