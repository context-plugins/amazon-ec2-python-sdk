from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trunk_interface_association import TrunkInterfaceAssociation, TrunkInterfaceAssociationDict


class AssociateTrunkInterfaceResult(SdkBaseModel):
    interface_association: Optional[TrunkInterfaceAssociation] = Field(default=UNSET, alias="InterfaceAssociation")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""


class AssociateTrunkInterfaceResultDict(TypedDict):
    interface_association: NotRequired[TrunkInterfaceAssociationDict]
    client_token: NotRequired[str]
