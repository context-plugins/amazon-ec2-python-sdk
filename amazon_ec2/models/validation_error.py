from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidationError(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The error code that indicates why the parameter or parameter combination is not valid. For more information about
    error codes, see Error codes."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The error message that describes why the parameter or parameter combination is not valid. For more information
    about error messages, see Error codes."""


class ValidationErrorDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
