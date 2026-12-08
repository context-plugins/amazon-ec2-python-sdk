from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .successful_association_response_object import (
    SuccessfulAssociationResponseObject,
    SuccessfulAssociationResponseObjectDict,
)
from .unsuccessful_association_response_object import (
    UnsuccessfulAssociationResponseObject,
    UnsuccessfulAssociationResponseObjectDict,
)


class AssociateApplicationStatusCheckResult(SdkBaseModel):
    successful_results: Optional[list[SuccessfulAssociationResponseObject]] = Field(
        default=UNSET, alias="SuccessfulResults"
    )
    """The associations that were successfully created."""

    unsuccessful_results: Optional[list[UnsuccessfulAssociationResponseObject]] = Field(
        default=UNSET, alias="UnsuccessfulResults"
    )
    """The associations that failed to be created."""


class AssociateApplicationStatusCheckResultDict(TypedDict):
    successful_results: NotRequired[list[SuccessfulAssociationResponseObjectDict]]
    unsuccessful_results: NotRequired[list[UnsuccessfulAssociationResponseObjectDict]]
