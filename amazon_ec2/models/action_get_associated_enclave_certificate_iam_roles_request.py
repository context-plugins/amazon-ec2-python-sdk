from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetAssociatedEnclaveCertificateIamRolesRequest(SdkBaseModel):
    action: Literal["GetAssociatedEnclaveCertificateIamRoles"] = Field(
        default="GetAssociatedEnclaveCertificateIamRoles", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    certificate_arn: str = Field(alias="CertificateArn")
    """The ARN of the ACM certificate for which to view the associated IAM roles, encryption keys, and Amazon S3 object
    information."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetAssociatedEnclaveCertificateIamRolesRequestDict(TypedDict):
    action: Literal["GetAssociatedEnclaveCertificateIamRoles"]
    version: Literal["2016-11-15"]
    certificate_arn: str
    dry_run: NotRequired[bool]
