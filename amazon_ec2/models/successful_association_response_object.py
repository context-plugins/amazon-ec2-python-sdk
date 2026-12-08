from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuccessfulAssociationResponseObject(SdkBaseModel):
    application_status_check_id: Optional[str] = Field(default=UNSET, alias="ApplicationStatusCheckId")
    """The ID of the application status check."""

    association_type: Optional[str] = Field(default=UNSET, alias="AssociationType")
    """The type of association. Valid values: EC2TAG and INSTANCE_ID."""

    association_value: Optional[str] = Field(default=UNSET, alias="AssociationValue")
    """The association value. For EC2TAG, the value is formatted as key=value. For INSTANCE_ID, the value is the
    instance ID."""


class SuccessfulAssociationResponseObjectDict(TypedDict):
    application_status_check_id: NotRequired[str]
    association_type: NotRequired[str]
    association_value: NotRequired[str]
