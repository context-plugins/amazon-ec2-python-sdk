from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateRouteTableRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    association_id: str = Field(alias="AssociationId")
    """The association ID representing the current association between the route table and subnet or gateway."""


class DisassociateRouteTableRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    association_id: str
