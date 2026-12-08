from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .principal_id_format import PrincipalIdFormat, PrincipalIdFormatDict


class DescribePrincipalIdFormatResult(SdkBaseModel):
    principals: Optional[list[PrincipalIdFormat]] = Field(default=UNSET, alias="Principals")
    """Information about the ID format settings for the ARN."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribePrincipalIdFormatResultDict(TypedDict):
    principals: NotRequired[list[PrincipalIdFormatDict]]
    next_token: NotRequired[str]
