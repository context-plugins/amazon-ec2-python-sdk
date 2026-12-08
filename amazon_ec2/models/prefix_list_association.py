from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrefixListAssociation(SdkBaseModel):
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_owner: Optional[str] = Field(default=UNSET, alias="ResourceOwner")
    """The owner of the resource."""


class PrefixListAssociationDict(TypedDict):
    resource_id: NotRequired[str]
    resource_owner: NotRequired[str]
