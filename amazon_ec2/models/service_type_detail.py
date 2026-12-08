from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.service_type import ServiceTypeOrStr


class ServiceTypeDetail(SdkBaseModel):
    service_type: Optional[ServiceTypeOrStr] = Field(default=UNSET, alias="ServiceType")
    """The type of service."""


class ServiceTypeDetailDict(TypedDict):
    service_type: NotRequired[ServiceTypeOrStr]
