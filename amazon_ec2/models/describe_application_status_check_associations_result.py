from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_status_check_association_object import (
    ApplicationStatusCheckAssociationObject,
    ApplicationStatusCheckAssociationObjectDict,
)
from .tag_model import TagModel, TagModelDict


class DescribeApplicationStatusCheckAssociationsResult(SdkBaseModel):
    associations: Optional[list[ApplicationStatusCheckAssociationObject]] = Field(default=UNSET, alias="Associations")
    """The associations for the specified application status checks."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the application status checks."""


class DescribeApplicationStatusCheckAssociationsResultDict(TypedDict):
    associations: NotRequired[list[ApplicationStatusCheckAssociationObjectDict]]
    next_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
