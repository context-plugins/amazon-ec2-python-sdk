from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_associating import StateAssociatingOrStr
from .iam_instance_profile import IamInstanceProfile, IamInstanceProfileDict


class IamInstanceProfileAssociation(SdkBaseModel):
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The ID of the association."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    iam_instance_profile: Optional[IamInstanceProfile] = Field(default=UNSET, alias="IamInstanceProfile")
    state: Optional[StateAssociatingOrStr] = Field(default=UNSET, alias="State")
    """The state of the association."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The time the IAM instance profile was associated with the instance."""


class IamInstanceProfileAssociationDict(TypedDict):
    association_id: NotRequired[str]
    instance_id: NotRequired[str]
    iam_instance_profile: NotRequired[IamInstanceProfileDict]
    state: NotRequired[StateAssociatingOrStr]
    timestamp: NotRequired[RFC3339DateTime]
