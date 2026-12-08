from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .iam_instance_profile_specification import IamInstanceProfileSpecification, IamInstanceProfileSpecificationDict


class ActionReplaceIamInstanceProfileAssociationRequest(SdkBaseModel):
    action: Literal["ReplaceIamInstanceProfileAssociation"] = Field(
        default="ReplaceIamInstanceProfileAssociation", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    iam_instance_profile: IamInstanceProfileSpecification = Field(alias="IamInstanceProfile")
    association_id: str = Field(alias="AssociationId")
    """The ID of the existing IAM instance profile association."""


class ActionReplaceIamInstanceProfileAssociationRequestDict(TypedDict):
    action: Literal["ReplaceIamInstanceProfileAssociation"]
    version: Literal["2016-11-15"]
    iam_instance_profile: IamInstanceProfileSpecificationDict
    association_id: str
