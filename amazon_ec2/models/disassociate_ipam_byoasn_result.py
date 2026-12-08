from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asn_association import AsnAssociation, AsnAssociationDict


class DisassociateIpamByoasnResult(SdkBaseModel):
    asn_association: Optional[AsnAssociation] = Field(default=UNSET, alias="AsnAssociation")


class DisassociateIpamByoasnResultDict(TypedDict):
    asn_association: NotRequired[AsnAssociationDict]
