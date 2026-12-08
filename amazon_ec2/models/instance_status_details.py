from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.name_instance_status_details import NameInstanceStatusDetailsOrStr
from .enums.status_instance_status_details import StatusInstanceStatusDetailsOrStr


class InstanceStatusDetails(SdkBaseModel):
    impaired_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ImpairedSince")
    """The time when a status check failed. For an instance that was launched and impaired, this is the time when the
    instance was launched."""

    name: Optional[NameInstanceStatusDetailsOrStr] = Field(default=UNSET, alias="Name")
    """The type of instance status."""

    status: Optional[StatusInstanceStatusDetailsOrStr] = Field(default=UNSET, alias="Status")
    """The status."""


class InstanceStatusDetailsDict(TypedDict):
    impaired_since: NotRequired[RFC3339DateTime]
    name: NotRequired[NameInstanceStatusDetailsOrStr]
    status: NotRequired[StatusInstanceStatusDetailsOrStr]
