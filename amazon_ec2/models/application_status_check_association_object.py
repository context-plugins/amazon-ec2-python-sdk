from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.association_type import AssociationTypeOrStr


class ApplicationStatusCheckAssociationObject(SdkBaseModel):
    application_status_check_id: Optional[str] = Field(default=UNSET, alias="ApplicationStatusCheckId")
    """The ID of the application status check."""

    association_type: Optional[AssociationTypeOrStr] = Field(default=UNSET, alias="AssociationType")
    """The type of target that the application status check is associated with. Possible values: tag – The check applies
    to current and future instances with a matching tag key-value pair. instance-id – The check applies to a specific
    instance."""

    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key for the association. This value is present only for tag-based associations, where it contains the tag
    key. For instance-based associations, this value is absent."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value for the association target. For tag-based associations, this is the tag value. For instance-based
    associations, this is the instance ID (for example, i-0123456789abcdef0)."""


class ApplicationStatusCheckAssociationObjectDict(TypedDict):
    application_status_check_id: NotRequired[str]
    association_type: NotRequired[AssociationTypeOrStr]
    key: NotRequired[str]
    value: NotRequired[str]
