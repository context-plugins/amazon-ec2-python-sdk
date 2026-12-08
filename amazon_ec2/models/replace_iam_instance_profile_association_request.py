from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .iam_instance_profile_specification import IamInstanceProfileSpecification, IamInstanceProfileSpecificationDict


class ReplaceIamInstanceProfileAssociationRequest(SdkBaseModel):
    iam_instance_profile: IamInstanceProfileSpecification = Field(alias="IamInstanceProfile")
    association_id: str = Field(alias="AssociationId")
    """The ID of the existing IAM instance profile association."""


class ReplaceIamInstanceProfileAssociationRequestDict(TypedDict):
    iam_instance_profile: IamInstanceProfileSpecificationDict
    association_id: str
