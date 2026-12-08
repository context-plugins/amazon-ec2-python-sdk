from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_application_status import InstanceApplicationStatus, InstanceApplicationStatusDict


class ApplicationStatusesResponseType(SdkBaseModel):
    instances: Optional[list[InstanceApplicationStatus]] = Field(default=UNSET, alias="Instances")
    """The application status information for the instances."""


class ApplicationStatusesResponseTypeDict(TypedDict):
    instances: NotRequired[list[InstanceApplicationStatusDict]]
