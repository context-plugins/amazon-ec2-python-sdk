from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateIpamByoasnRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    asn: str = Field(alias="Asn")
    """A public 2-byte or 4-byte ASN."""

    cidr: str = Field(alias="Cidr")
    """The BYOIP CIDR you want to associate with an ASN."""


class AssociateIpamByoasnRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    asn: str
    cidr: str
