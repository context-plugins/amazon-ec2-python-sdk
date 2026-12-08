from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_format import IdFormat, IdFormatDict


class DescribeIdentityIdFormatResult(SdkBaseModel):
    statuses: Optional[list[IdFormat]] = Field(default=UNSET, alias="Statuses")
    """Information about the ID format for the resources."""


class DescribeIdentityIdFormatResultDict(TypedDict):
    statuses: NotRequired[list[IdFormatDict]]
