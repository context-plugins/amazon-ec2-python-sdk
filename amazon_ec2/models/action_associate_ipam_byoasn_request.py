from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssociateIpamByoasnRequest(SdkBaseModel):
    action: Literal["AssociateIpamByoasn"] = Field(default="AssociateIpamByoasn", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    asn: str = Field(alias="Asn")
    """A public 2-byte or 4-byte ASN."""

    cidr: str = Field(alias="Cidr")
    """The BYOIP CIDR you want to associate with an ASN."""


class ActionAssociateIpamByoasnRequestDict(TypedDict):
    action: Literal["AssociateIpamByoasn"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    asn: str
    cidr: str
