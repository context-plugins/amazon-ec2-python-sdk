from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplaceRouteTableAssociationRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    association_id: str = Field(alias="AssociationId")
    """The association ID."""

    route_table_id: str = Field(alias="RouteTableId")
    """The ID of the new route table to associate with the subnet."""


class ReplaceRouteTableAssociationRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    association_id: str
    route_table_id: str
