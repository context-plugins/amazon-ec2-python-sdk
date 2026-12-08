from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDisassociateSubnetCidrBlockRequest(SdkBaseModel):
    action: Literal["DisassociateSubnetCidrBlock"] = Field(default="DisassociateSubnetCidrBlock", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    association_id: str = Field(alias="AssociationId")
    """The association ID for the CIDR block."""


class ActionDisassociateSubnetCidrBlockRequestDict(TypedDict):
    action: Literal["DisassociateSubnetCidrBlock"]
    version: Literal["2016-11-15"]
    association_id: str
