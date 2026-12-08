from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplaceNetworkAclAssociationResult(SdkBaseModel):
    new_association_id: Optional[str] = Field(default=UNSET, alias="NewAssociationId")
    """The ID of the new association."""


class ReplaceNetworkAclAssociationResultDict(TypedDict):
    new_association_id: NotRequired[str]
