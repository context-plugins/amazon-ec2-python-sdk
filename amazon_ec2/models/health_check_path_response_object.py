from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .health_check_path_destination_response_object import (
    HealthCheckPathDestinationResponseObject,
    HealthCheckPathDestinationResponseObjectDict,
)
from .health_check_path_source_response_object import (
    HealthCheckPathSourceResponseObject,
    HealthCheckPathSourceResponseObjectDict,
)


class HealthCheckPathResponseObject(SdkBaseModel):
    source: Optional[HealthCheckPathSourceResponseObject] = Field(default=UNSET, alias="Source")
    destinations: Optional[list[HealthCheckPathDestinationResponseObject]] = Field(default=UNSET, alias="Destinations")
    """The destinations for the health check path."""


class HealthCheckPathResponseObjectDict(TypedDict):
    source: NotRequired[HealthCheckPathSourceResponseObjectDict]
    destinations: NotRequired[list[HealthCheckPathDestinationResponseObjectDict]]
