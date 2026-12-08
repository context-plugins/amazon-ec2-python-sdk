from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VerifiedAccessSseSpecificationResponse(SdkBaseModel):
    customer_managed_key_enabled: Optional[bool] = Field(default=UNSET, alias="CustomerManagedKeyEnabled")
    """Indicates whether customer managed KMS keys are in use for server side encryption. Valid values: True | False"""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The ARN of the KMS key."""


class VerifiedAccessSseSpecificationResponseDict(TypedDict):
    customer_managed_key_enabled: NotRequired[bool]
    kms_key_arn: NotRequired[str]
