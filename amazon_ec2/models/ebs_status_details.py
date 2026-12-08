from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.name_ebs_status_details import NameEbsStatusDetailsOrStr
from .enums.status_ebs_status_details import StatusEbsStatusDetailsOrStr


class EbsStatusDetails(SdkBaseModel):
    impaired_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ImpairedSince")
    """The date and time when the attached EBS status check failed."""

    name: Optional[NameEbsStatusDetailsOrStr] = Field(default=UNSET, alias="Name")
    """The name of the attached EBS status check."""

    status: Optional[StatusEbsStatusDetailsOrStr] = Field(default=UNSET, alias="Status")
    """The result of the attached EBS status check."""


class EbsStatusDetailsDict(TypedDict):
    impaired_since: NotRequired[RFC3339DateTime]
    name: NotRequired[NameEbsStatusDetailsOrStr]
    status: NotRequired[StatusEbsStatusDetailsOrStr]
