from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_status_check_response_object import (
    ApplicationStatusCheckResponseObject,
    ApplicationStatusCheckResponseObjectDict,
)


class CreateApplicationStatusCheckResult(SdkBaseModel):
    application_status_check: Optional[ApplicationStatusCheckResponseObject] = Field(
        default=UNSET, alias="ApplicationStatusCheck"
    )


class CreateApplicationStatusCheckResultDict(TypedDict):
    application_status_check: NotRequired[ApplicationStatusCheckResponseObjectDict]
