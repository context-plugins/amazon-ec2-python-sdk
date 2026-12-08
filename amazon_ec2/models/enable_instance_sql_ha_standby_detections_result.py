from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .registered_instance import RegisteredInstance, RegisteredInstanceDict


class EnableInstanceSqlHaStandbyDetectionsResult(SdkBaseModel):
    instances: Optional[list[RegisteredInstance]] = Field(default=UNSET, alias="Instances")
    """Information about the instances that were enabled for SQL Server High Availability standby detection
    monitoring."""


class EnableInstanceSqlHaStandbyDetectionsResultDict(TypedDict):
    instances: NotRequired[list[RegisteredInstanceDict]]
