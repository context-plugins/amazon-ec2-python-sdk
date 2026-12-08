from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VerifiedAccessSseSpecificationRequest(SdkBaseModel):
    customer_managed_key_enabled: Optional[bool] = Field(default=UNSET, alias="CustomerManagedKeyEnabled")
    """Enable or disable the use of customer managed KMS keys for server side encryption. Valid values: True | False"""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The ARN of the KMS key."""


class VerifiedAccessSseSpecificationRequestDict(TypedDict):
    customer_managed_key_enabled: NotRequired[bool]
    kms_key_arn: NotRequired[str]
