from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .iam_instance_profile_specification import IamInstanceProfileSpecification, IamInstanceProfileSpecificationDict


class AssociateIamInstanceProfileRequest(SdkBaseModel):
    iam_instance_profile: IamInstanceProfileSpecification = Field(alias="IamInstanceProfile")
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""


class AssociateIamInstanceProfileRequestDict(TypedDict):
    iam_instance_profile: IamInstanceProfileSpecificationDict
    instance_id: str
