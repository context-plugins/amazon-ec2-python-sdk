from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyEbsDefaultKmsKeyIdRequest(SdkBaseModel):
    action: Literal["ModifyEbsDefaultKmsKeyId"] = Field(default="ModifyEbsDefaultKmsKeyId", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    kms_key_id: str = Field(alias="KmsKeyId")
    """The identifier of the KMS key to use for Amazon EBS encryption. If this parameter is not specified, your KMS key
    for Amazon EBS is used. If KmsKeyId is specified, the encrypted state must be true. You can specify the KMS key
    using any of the following: Key ID. For example, 1234abcd-12ab-34cd-56ef-1234567890ab. Key alias. For example,
    alias/ExampleAlias. Key ARN. For example,
    arn:aws:kms:us-east-1:012345678910:key/1234abcd-12ab-34cd-56ef-1234567890ab. Alias ARN. For example,
    arn:aws:kms:us-east-1:012345678910:alias/ExampleAlias. Amazon Web Services authenticates the KMS key asynchronously.
    Ther"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyEbsDefaultKmsKeyIdRequestDict(TypedDict):
    action: Literal["ModifyEbsDefaultKmsKeyId"]
    version: Literal["2016-11-15"]
    kms_key_id: str
    dry_run: NotRequired[bool]
