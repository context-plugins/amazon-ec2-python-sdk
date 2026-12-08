from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_error import ValidationError, ValidationErrorDict


class ValidationWarning(SdkBaseModel):
    errors: Optional[list[ValidationError]] = Field(default=UNSET, alias="Errors")
    """The error codes and error messages."""


class ValidationWarningDict(TypedDict):
    errors: NotRequired[list[ValidationErrorDict]]
