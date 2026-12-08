from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .health_check_path_destination_request_object import (
    HealthCheckPathDestinationRequestObject,
    HealthCheckPathDestinationRequestObjectDict,
)
from .health_check_path_source_request_object import (
    HealthCheckPathSourceRequestObject,
    HealthCheckPathSourceRequestObjectDict,
)


class HealthCheckPathRequestObject(SdkBaseModel):
    source: Optional[HealthCheckPathSourceRequestObject] = Field(default=UNSET, alias="Source")
    destinations: Optional[list[HealthCheckPathDestinationRequestObject]] = Field(default=UNSET, alias="Destinations")
    """The destinations for the health check path."""


class HealthCheckPathRequestObjectDict(TypedDict):
    source: NotRequired[HealthCheckPathSourceRequestObjectDict]
    destinations: NotRequired[list[HealthCheckPathDestinationRequestObjectDict]]
