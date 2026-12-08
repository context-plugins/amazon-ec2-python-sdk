from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prefix_list_association import PrefixListAssociation, PrefixListAssociationDict


class GetManagedPrefixListAssociationsResult(SdkBaseModel):
    prefix_list_associations: Optional[list[PrefixListAssociation]] = Field(
        default=UNSET, alias="PrefixListAssociations"
    )
    """Information about the associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetManagedPrefixListAssociationsResultDict(TypedDict):
    prefix_list_associations: NotRequired[list[PrefixListAssociationDict]]
    next_token: NotRequired[str]
