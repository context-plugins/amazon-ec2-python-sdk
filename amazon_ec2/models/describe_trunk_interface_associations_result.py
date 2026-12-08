from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trunk_interface_association import TrunkInterfaceAssociation, TrunkInterfaceAssociationDict


class DescribeTrunkInterfaceAssociationsResult(SdkBaseModel):
    interface_associations: Optional[list[TrunkInterfaceAssociation]] = Field(
        default=UNSET, alias="InterfaceAssociations"
    )
    """Information about the trunk associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeTrunkInterfaceAssociationsResultDict(TypedDict):
    interface_associations: NotRequired[list[TrunkInterfaceAssociationDict]]
    next_token: NotRequired[str]
