from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .reserved_instances_id import ReservedInstancesId, ReservedInstancesIdDict
from .reserved_instances_modification_result import (
    ReservedInstancesModificationResult,
    ReservedInstancesModificationResultDict,
)


class ReservedInstancesModification(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive key supplied by the client to ensure that the request is idempotent. For more
    information, see Ensuring Idempotency."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The time when the modification request was created."""

    effective_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EffectiveDate")
    """The time for the modification to become effective."""

    modification_results: Optional[list[ReservedInstancesModificationResult]] = Field(
        default=UNSET, alias="ModificationResults"
    )
    """Contains target configurations along with their corresponding new Reserved Instance IDs."""

    reserved_instances_ids: Optional[list[ReservedInstancesId]] = Field(default=UNSET, alias="ReservedInstancesIds")
    """The IDs of one or more Reserved Instances."""

    reserved_instances_modification_id: Optional[str] = Field(default=UNSET, alias="ReservedInstancesModificationId")
    """A unique ID for the Reserved Instance modification."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the Reserved Instances modification request."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The reason for the status."""

    update_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateDate")
    """The time when the modification request was last updated."""


class ReservedInstancesModificationDict(TypedDict):
    client_token: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    effective_date: NotRequired[RFC3339DateTime]
    modification_results: NotRequired[list[ReservedInstancesModificationResultDict]]
    reserved_instances_ids: NotRequired[list[ReservedInstancesIdDict]]
    reserved_instances_modification_id: NotRequired[str]
    status: NotRequired[str]
    status_message: NotRequired[str]
    update_date: NotRequired[RFC3339DateTime]
