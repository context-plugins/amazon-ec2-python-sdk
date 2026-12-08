from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApplicationStatusReason(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The reason code for the application status check result. Possible values: ResponseCodeMatched – The HTTP status
    code returned by the health check matched the configured StatusCodeMatcher. ResponseCodeMismatch – The HTTP status
    code returned by the health check did not match the configured StatusCodeMatcher. ConnectionTimeout – The connection
    to the target timed out. ResponseTimeout – The health check timed out while waiting for a response from the target.
    ConnectionRefused – The target refused the health check connection. ConnectionReset – The target reset the health
    check connection before re"""

    status_code: Optional[int] = Field(default=UNSET, alias="StatusCode")
    """The HTTP status code returned by the health check."""

    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The protocol used for the health check. Possible values: HTTP and HTTPS."""


class ApplicationStatusReasonDict(TypedDict):
    code: NotRequired[str]
    status_code: NotRequired[int]
    protocol: NotRequired[str]
