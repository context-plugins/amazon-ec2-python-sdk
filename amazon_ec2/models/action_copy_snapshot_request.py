from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCopySnapshotRequest(SdkBaseModel):
    action: Literal["CopySnapshot"] = Field(default="CopySnapshot", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the EBS snapshot."""

    destination_outpost_arn: Optional[str] = Field(default=UNSET, alias="DestinationOutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost to which to copy the snapshot. Only supported when copying a
    snapshot to an Outpost. For more information, see Copy snapshots from an Amazon Web Services Region to an Outpost in
    the Amazon EBS User Guide."""

    destination_region: Optional[str] = Field(default=UNSET, alias="DestinationRegion")
    """The destination Region to use in the PresignedUrl parameter of a snapshot copy operation. This parameter is only
    valid for specifying the destination Region in a PresignedUrl parameter, where it is required. The snapshot copy is
    sent to the regional endpoint that you sent the HTTP request to (for example, ec2.us-east-1.amazonaws.com). With the
    CLI, this is specified using the --region parameter or the default Region in your Amazon Web Services configuration
    file."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """To encrypt a copy of an unencrypted snapshot if encryption by default is not enabled, enable encryption using
    this parameter. Otherwise, omit this parameter. Copies of encrypted snapshots are encrypted, even if you omit this
    parameter and encryption by default is not enabled. You cannot set this parameter to false. For more information,
    see Amazon EBS encryption in the Amazon EBS User Guide."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The identifier of the KMS key to use for Amazon EBS encryption. If this parameter is not specified, your KMS key
    for Amazon EBS is used. If KmsKeyId is specified, the encrypted state must be true. You can specify the KMS key
    using any of the following: Key ID. For example, 1234abcd-12ab-34cd-56ef-1234567890ab. Key alias. For example,
    alias/ExampleAlias. Key ARN. For example,
    arn:aws:kms:us-east-1:012345678910:key/1234abcd-12ab-34cd-56ef-1234567890ab. Alias ARN. For example,
    arn:aws:kms:us-east-1:012345678910:alias/ExampleAlias. Amazon Web Services authenticates the KMS key asynchronously.
    Ther"""

    presigned_url: Optional[str] = Field(default=UNSET, alias="PresignedUrl")
    """When you copy an encrypted source snapshot using the Amazon EC2 Query API, you must supply a pre-signed URL. This
    parameter is optional for unencrypted snapshots. For more information, see Query requests. The PresignedUrl should
    use the snapshot source endpoint, the CopySnapshot action, and include the SourceRegion, SourceSnapshotId, and
    DestinationRegion parameters. The PresignedUrl must be signed using Amazon Web Services Signature Version 4. Because
    EBS snapshots are stored in Amazon S3, the signing algorithm for this parameter uses the same logic that is
    described in Authenticating Request"""

    source_region: str = Field(alias="SourceRegion")
    """The ID of the Region that contains the snapshot to be copied."""

    source_snapshot_id: str = Field(alias="SourceSnapshotId")
    """The ID of the EBS snapshot to copy."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the new snapshot."""

    completion_duration_minutes: Optional[int] = Field(default=UNSET, alias="CompletionDurationMinutes")
    """Not supported when copying snapshots to or from Local Zones or Outposts. Specify a completion duration, in 15
    minute increments, to initiate a time-based snapshot copy. Time-based snapshot copy operations complete within the
    specified duration. For more information, see Time-based copies. If you do not specify a value, the snapshot copy
    operation is completed on a best-effort basis."""

    destination_availability_zone: Optional[str] = Field(default=UNSET, alias="DestinationAvailabilityZone")
    """The Local Zone, for example, cn-north-1-pkx-1a to which to copy the snapshot. Only supported when copying a
    snapshot to a Local Zone."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCopySnapshotRequestDict(TypedDict):
    action: Literal["CopySnapshot"]
    version: Literal["2016-11-15"]
    description: NotRequired[str]
    destination_outpost_arn: NotRequired[str]
    destination_region: NotRequired[str]
    encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    presigned_url: NotRequired[str]
    source_region: str
    source_snapshot_id: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    completion_duration_minutes: NotRequired[int]
    destination_availability_zone: NotRequired[str]
    dry_run: NotRequired[bool]
