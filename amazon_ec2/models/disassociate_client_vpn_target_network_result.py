from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .association_status import AssociationStatus, AssociationStatusDict


class DisassociateClientVpnTargetNetworkResult(SdkBaseModel):
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The ID of the target network association."""

    status: Optional[AssociationStatus] = Field(default=UNSET, alias="Status")


class DisassociateClientVpnTargetNetworkResultDict(TypedDict):
    association_id: NotRequired[str]
    status: NotRequired[AssociationStatusDict]
