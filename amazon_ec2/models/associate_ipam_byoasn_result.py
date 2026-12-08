from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asn_association import AsnAssociation, AsnAssociationDict


class AssociateIpamByoasnResult(SdkBaseModel):
    asn_association: Optional[AsnAssociation] = Field(default=UNSET, alias="AsnAssociation")


class AssociateIpamByoasnResultDict(TypedDict):
    asn_association: NotRequired[AsnAssociationDict]
