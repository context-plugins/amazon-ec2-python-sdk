from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateVpcCidrBlockRequest(SdkBaseModel):
    association_id: str = Field(alias="AssociationId")
    """The association ID for the CIDR block."""


class DisassociateVpcCidrBlockRequestDict(TypedDict):
    association_id: str
