from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDisassociateIamInstanceProfileRequest(SdkBaseModel):
    action: Literal["DisassociateIamInstanceProfile"] = Field(default="DisassociateIamInstanceProfile", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    association_id: str = Field(alias="AssociationId")
    """The ID of the IAM instance profile association."""


class ActionDisassociateIamInstanceProfileRequestDict(TypedDict):
    action: Literal["DisassociateIamInstanceProfile"]
    version: Literal["2016-11-15"]
    association_id: str
