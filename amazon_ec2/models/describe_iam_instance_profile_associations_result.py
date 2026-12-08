from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_instance_profile_association import IamInstanceProfileAssociation, IamInstanceProfileAssociationDict


class DescribeIamInstanceProfileAssociationsResult(SdkBaseModel):
    iam_instance_profile_associations: Optional[list[IamInstanceProfileAssociation]] = Field(
        default=UNSET, alias="IamInstanceProfileAssociations"
    )
    """Information about the IAM instance profile associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeIamInstanceProfileAssociationsResultDict(TypedDict):
    iam_instance_profile_associations: NotRequired[list[IamInstanceProfileAssociationDict]]
    next_token: NotRequired[str]
