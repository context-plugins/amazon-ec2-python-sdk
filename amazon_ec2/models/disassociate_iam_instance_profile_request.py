from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateIamInstanceProfileRequest(SdkBaseModel):
    association_id: str = Field(alias="AssociationId")
    """The ID of the IAM instance profile association."""


class DisassociateIamInstanceProfileRequestDict(TypedDict):
    association_id: str
