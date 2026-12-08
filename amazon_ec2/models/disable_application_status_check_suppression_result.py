from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .successful_suppression_response_object import (
    SuccessfulSuppressionResponseObject,
    SuccessfulSuppressionResponseObjectDict,
)
from .unsuccessful_suppression_response_object import (
    UnsuccessfulSuppressionResponseObject,
    UnsuccessfulSuppressionResponseObjectDict,
)


class DisableApplicationStatusCheckSuppressionResult(SdkBaseModel):
    successful_results: Optional[list[SuccessfulSuppressionResponseObject]] = Field(
        default=UNSET, alias="SuccessfulResults"
    )
    """The instances for which suppression was successfully disabled."""

    unsuccessful_results: Optional[list[UnsuccessfulSuppressionResponseObject]] = Field(
        default=UNSET, alias="UnsuccessfulResults"
    )
    """The instances for which suppression failed to be disabled."""


class DisableApplicationStatusCheckSuppressionResultDict(TypedDict):
    successful_results: NotRequired[list[SuccessfulSuppressionResponseObjectDict]]
    unsuccessful_results: NotRequired[list[UnsuccessfulSuppressionResponseObjectDict]]
