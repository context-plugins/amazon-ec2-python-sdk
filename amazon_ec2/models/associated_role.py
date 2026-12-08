from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociatedRole(SdkBaseModel):
    associated_role_arn: Optional[str] = Field(default=UNSET, alias="AssociatedRoleArn")
    """The ARN of the associated IAM role."""

    certificate_s3_bucket_name: Optional[str] = Field(default=UNSET, alias="CertificateS3BucketName")
    """The name of the Amazon S3 bucket in which the Amazon S3 object is stored."""

    certificate_s3_object_key: Optional[str] = Field(default=UNSET, alias="CertificateS3ObjectKey")
    """The key of the Amazon S3 object where the certificate, certificate chain, and encrypted private key bundle are
    stored. The object key is formatted as follows: role_arn/certificate_arn."""

    encryption_kms_key_id: Optional[str] = Field(default=UNSET, alias="EncryptionKmsKeyId")
    """The ID of the KMS key used to encrypt the private key."""


class AssociatedRoleDict(TypedDict):
    associated_role_arn: NotRequired[str]
    certificate_s3_bucket_name: NotRequired[str]
    certificate_s3_object_key: NotRequired[str]
    encryption_kms_key_id: NotRequired[str]
