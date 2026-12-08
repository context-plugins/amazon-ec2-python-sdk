from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_card_info import EbsCardInfo, EbsCardInfoDict
from .ebs_optimized_info import EbsOptimizedInfo, EbsOptimizedInfoDict
from .enums.attachment_limit_type import AttachmentLimitTypeOrStr
from .enums.ebs_optimized_support import EbsOptimizedSupportOrStr
from .enums.encryption_support_ebs_info import EncryptionSupportEbsInfoOrStr
from .enums.nvme_support import NvmeSupportOrStr


class EbsInfo(SdkBaseModel):
    ebs_optimized_support: Optional[EbsOptimizedSupportOrStr] = Field(default=UNSET, alias="EbsOptimizedSupport")
    """Indicates whether the instance type is Amazon EBS-optimized. For more information, see Amazon EBS-optimized
    instances in Amazon EC2 User Guide."""

    encryption_support: Optional[EncryptionSupportEbsInfoOrStr] = Field(default=UNSET, alias="EncryptionSupport")
    """Indicates whether Amazon EBS encryption is supported."""

    ebs_optimized_info: Optional[EbsOptimizedInfo] = Field(default=UNSET, alias="EbsOptimizedInfo")
    nvme_support: Optional[NvmeSupportOrStr] = Field(default=UNSET, alias="NvmeSupport")
    """Indicates whether non-volatile memory express (NVMe) is supported."""

    maximum_ebs_attachments: Optional[int] = Field(default=UNSET, alias="MaximumEbsAttachments")
    """Indicates the maximum number of Amazon EBS volumes that can be attached to the instance type. For more
    information, see Amazon EBS volume limits for Amazon EC2 instances in the Amazon EC2 User Guide."""

    attachment_limit_type: Optional[AttachmentLimitTypeOrStr] = Field(default=UNSET, alias="AttachmentLimitType")
    """Indicates whether the instance type features a shared or dedicated Amazon EBS volume attachment limit. For more
    information, see Amazon EBS volume limits for Amazon EC2 instances in the Amazon EC2 User Guide."""

    maximum_ebs_cards: Optional[int] = Field(default=UNSET, alias="MaximumEbsCards")
    """Indicates the number of EBS cards supported by the instance type."""

    ebs_cards: Optional[list[EbsCardInfo]] = Field(default=UNSET, alias="EbsCards")
    """Describes the EBS cards available for the instance type."""


class EbsInfoDict(TypedDict):
    ebs_optimized_support: NotRequired[EbsOptimizedSupportOrStr]
    encryption_support: NotRequired[EncryptionSupportEbsInfoOrStr]
    ebs_optimized_info: NotRequired[EbsOptimizedInfoDict]
    nvme_support: NotRequired[NvmeSupportOrStr]
    maximum_ebs_attachments: NotRequired[int]
    attachment_limit_type: NotRequired[AttachmentLimitTypeOrStr]
    maximum_ebs_cards: NotRequired[int]
    ebs_cards: NotRequired[list[EbsCardInfoDict]]
