from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_instance_profile_association import IamInstanceProfileAssociation, IamInstanceProfileAssociationDict


class ReplaceIamInstanceProfileAssociationResult(SdkBaseModel):
    iam_instance_profile_association: Optional[IamInstanceProfileAssociation] = Field(
        default=UNSET, alias="IamInstanceProfileAssociation"
    )


class ReplaceIamInstanceProfileAssociationResultDict(TypedDict):
    iam_instance_profile_association: NotRequired[IamInstanceProfileAssociationDict]
