from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .iam_instance_profile_specification import IamInstanceProfileSpecification, IamInstanceProfileSpecificationDict


class ActionAssociateIamInstanceProfileRequest(SdkBaseModel):
    action: Literal["AssociateIamInstanceProfile"] = Field(default="AssociateIamInstanceProfile", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    iam_instance_profile: IamInstanceProfileSpecification = Field(alias="IamInstanceProfile")
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""


class ActionAssociateIamInstanceProfileRequestDict(TypedDict):
    action: Literal["AssociateIamInstanceProfile"]
    version: Literal["2016-11-15"]
    iam_instance_profile: IamInstanceProfileSpecificationDict
    instance_id: str
