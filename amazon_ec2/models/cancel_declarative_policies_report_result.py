from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelDeclarativePoliciesReportResult(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """Is true if the request succeeds, and an error otherwise."""


class CancelDeclarativePoliciesReportResultDict(TypedDict):
    return_: NotRequired[bool]
