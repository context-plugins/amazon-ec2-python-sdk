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


class DisassociateApplicationStatusCheckResult(SdkBaseModel):
    successful_results: Optional[list[SuccessfulAssociationResponseObject]] = Field(
        default=UNSET, alias="SuccessfulResults"
    )
    """The associations that were successfully removed."""

    unsuccessful_results: Optional[list[UnsuccessfulAssociationResponseObject]] = Field(
        default=UNSET, alias="UnsuccessfulResults"
    )
    """The associations that failed to be removed."""


class DisassociateApplicationStatusCheckResultDict(TypedDict):
    successful_results: NotRequired[list[SuccessfulAssociationResponseObjectDict]]
    unsuccessful_results: NotRequired[list[UnsuccessfulAssociationResponseObjectDict]]
