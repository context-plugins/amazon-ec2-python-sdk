from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateEnclaveCertificateIamRoleResult(SdkBaseModel):
    certificate_s3_bucket_name: Optional[str] = Field(default=UNSET, alias="CertificateS3BucketName")
    """The name of the Amazon S3 bucket to which the certificate was uploaded."""

    certificate_s3_object_key: Optional[str] = Field(default=UNSET, alias="CertificateS3ObjectKey")
    """The Amazon S3 object key where the certificate, certificate chain, and encrypted private key bundle are stored.
    The object key is formatted as follows: role_arn/certificate_arn."""

    encryption_kms_key_id: Optional[str] = Field(default=UNSET, alias="EncryptionKmsKeyId")
    """The ID of the KMS key used to encrypt the private key of the certificate."""


class AssociateEnclaveCertificateIamRoleResultDict(TypedDict):
    certificate_s3_bucket_name: NotRequired[str]
    certificate_s3_object_key: NotRequired[str]
    encryption_kms_key_id: NotRequired[str]
