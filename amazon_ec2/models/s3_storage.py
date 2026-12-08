from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Storage(SdkBaseModel):
    aws_access_key_id: Optional[str] = Field(default=UNSET, alias="AWSAccessKeyId")
    """The access key ID of the owner of the bucket. Before you specify a value for your access key ID, review and
    follow the guidance in Best Practices for Amazon Web Services accounts in the Account ManagementReference Guide."""

    bucket: Optional[str] = Field(default=UNSET, alias="Bucket")
    """The bucket in which to store the AMI. You can specify a bucket that you already own or a new bucket that Amazon
    EC2 creates on your behalf. If you specify a bucket that belongs to someone else, Amazon EC2 returns an error."""

    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """The beginning of the file name of the AMI."""

    upload_policy: Optional[str] = Field(default=UNSET, alias="UploadPolicy")
    """An Amazon S3 upload policy that gives Amazon EC2 permission to upload items into Amazon S3 on your behalf."""

    upload_policy_signature: Optional[str] = Field(default=UNSET, alias="UploadPolicySignature")
    """The signature of the JSON document."""


class S3StorageDict(TypedDict):
    aws_access_key_id: NotRequired[str]
    bucket: NotRequired[str]
    prefix: NotRequired[str]
    upload_policy: NotRequired[str]
    upload_policy_signature: NotRequired[str]
