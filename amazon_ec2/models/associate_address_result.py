from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateAddressResult(SdkBaseModel):
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The ID that represents the association of the Elastic IP address with an instance."""


class AssociateAddressResultDict(TypedDict):
    association_id: NotRequired[str]
