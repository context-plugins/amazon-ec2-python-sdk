from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .fpga_image_state import FpgaImageState, FpgaImageStateDict
from .pci_id import PciId, PciIdDict
from .product_code import ProductCode, ProductCodeDict
from .tag_model import TagModel, TagModelDict


class FpgaImage(SdkBaseModel):
    fpga_image_id: Optional[str] = Field(default=UNSET, alias="FpgaImageId")
    """The FPGA image identifier (AFI ID)."""

    fpga_image_global_id: Optional[str] = Field(default=UNSET, alias="FpgaImageGlobalId")
    """The global FPGA image identifier (AGFI ID)."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the AFI."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the AFI."""

    shell_version: Optional[str] = Field(default=UNSET, alias="ShellVersion")
    """The version of the Amazon Web Services Shell that was used to create the bitstream."""

    pci_id: Optional[PciId] = Field(default=UNSET, alias="PciId")
    state: Optional[FpgaImageState] = Field(default=UNSET, alias="State")
    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The date and time the AFI was created."""

    update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateTime")
    """The time of the most recent update to the AFI."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the AFI."""

    owner_alias: Optional[str] = Field(default=UNSET, alias="OwnerAlias")
    """The alias of the AFI owner. Possible values include self, amazon, and aws-marketplace."""

    product_codes: Optional[list[ProductCode]] = Field(default=UNSET, alias="ProductCodes")
    """The product codes for the AFI."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the AFI."""

    public: Optional[bool] = Field(default=UNSET, alias="Public")
    """Indicates whether the AFI is public."""

    data_retention_support: Optional[bool] = Field(default=UNSET, alias="DataRetentionSupport")
    """Indicates whether data retention support is enabled for the AFI."""

    instance_types: Optional[list[str]] = Field(default=UNSET, alias="InstanceTypes")
    """The instance types supported by the AFI."""


class FpgaImageDict(TypedDict):
    fpga_image_id: NotRequired[str]
    fpga_image_global_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    shell_version: NotRequired[str]
    pci_id: NotRequired[PciIdDict]
    state: NotRequired[FpgaImageStateDict]
    create_time: NotRequired[RFC3339DateTime]
    update_time: NotRequired[RFC3339DateTime]
    owner_id: NotRequired[str]
    owner_alias: NotRequired[str]
    product_codes: NotRequired[list[ProductCodeDict]]
    tags: NotRequired[list[TagModelDict]]
    public: NotRequired[bool]
    data_retention_support: NotRequired[bool]
    instance_types: NotRequired[list[str]]
