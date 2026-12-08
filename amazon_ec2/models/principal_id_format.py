from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_format import IdFormat, IdFormatDict


class PrincipalIdFormat(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """PrincipalIdFormatARN description"""

    statuses: Optional[list[IdFormat]] = Field(default=UNSET, alias="Statuses")
    """PrincipalIdFormatStatuses description"""


class PrincipalIdFormatDict(TypedDict):
    arn: NotRequired[str]
    statuses: NotRequired[list[IdFormatDict]]
