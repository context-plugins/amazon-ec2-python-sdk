from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..models.action_create_image_request import ActionCreateImageRequest, ActionCreateImageRequestDict
from ..models.action_deregister_image_request import ActionDeregisterImageRequest, ActionDeregisterImageRequestDict
from ..models.action_describe_images_request import ActionDescribeImagesRequest, ActionDescribeImagesRequestDict
from ..models.action_disable_image_request import ActionDisableImageRequest, ActionDisableImageRequestDict
from ..models.action_enable_image_request import ActionEnableImageRequest, ActionEnableImageRequestDict
from ..models.action_export_image_request import ActionExportImageRequest, ActionExportImageRequestDict
from ..models.action_import_image_request import ActionImportImageRequest, ActionImportImageRequestDict
from ..models.action_list_images_in_recycle_bin_request import (
    ActionListImagesInRecycleBinRequest,
    ActionListImagesInRecycleBinRequestDict,
)
from ..models.action_register_image_request import ActionRegisterImageRequest, ActionRegisterImageRequestDict
from ..models.action_restore_image_from_recycle_bin_request import (
    ActionRestoreImageFromRecycleBinRequest,
    ActionRestoreImageFromRecycleBinRequestDict,
)
from ..server.server import Server


class ImageApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ImageApiWithRawResponse(client, server, auth)

    def create_image2(
        self,
        body: ActionCreateImageRequest | ActionCreateImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon EBS-backed AMI from an Amazon EBS-backed instance that is either running or stopped. If you
        customized your instance with instance store volumes or Amazon EBS volumes in addition to the root device
        volume, the new AMI contains block device mapping information for those volumes. When you launch an instance
        from this new AMI, the instance automatically launches with those additional volumes. The location of the source
        instance determines where you can create the snapshots of the AMI: If the source instance is in a Region, you
        must create the snapshots in the same Region as the instance. If the source instance is in a Local Zone, you can
        create the snapshots in the same Local Zone or in its parent Region. If the source instance is on an Outpost
        that supports local snapshots, you can create the snapshots on the same Outpost or in the parent Region of that
        Outpost. In this case, you must use the SnapshotLocation parameter to specify where to create the snapshots. For
        more information, see Create an Amazon EBS-backed AMI in the Amazon Elastic Compute Cloud User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_image2(body, request_options=request_options))

    def deregister_image2(
        self,
        body: ActionDeregisterImageRequest | ActionDeregisterImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters the specified AMI. A deregistered AMI can't be used to launch new instances. If a deregistered
        EBS-backed AMI matches a Recycle Bin retention rule, it moves to the Recycle Bin for the specified retention
        period. It can be restored before its retention period expires, after which it is permanently deleted. If the
        deregistered AMI doesn't match a retention rule, it is permanently deleted immediately. For more information,
        see Recover deleted Amazon EBS snapshots and EBS-backed AMIs with Recycle Bin in the Amazon EBS User Guide. When
        deregistering an EBS-backed AMI, you can optionally delete its associated snapshots at the same time. However,
        if a snapshot is associated with multiple AMIs, it won't be deleted even if specified for deletion, although the
        AMI will still be deregistered. Deregistering an AMI does not delete the following: Instances already launched
        from the AMI. You'll continue to incur usage costs for the instances until you terminate them. For EBS-backed
        AMIs: Snapshots that are associated with multiple AMIs. You'll continue to incur snapshot storage costs. For
        instance store-backed AMIs: The files uploaded to Amazon S3 during AMI creation. You'll continue

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.deregister_image2(body, request_options=request_options))

    def describe_images2(
        self,
        body: ActionDescribeImagesRequest | ActionDescribeImagesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified images (AMIs, AKIs, and ARIs) available to you or all of the images available to you.
        The images available to you include public images, private images that you own, and private images owned by
        other Amazon Web Services accounts for which you have explicit launch permissions. Recently deregistered images
        appear in the returned results for a short interval and then return empty results. After all instances that
        reference a deregistered AMI are terminated, specifying the ID of the image will eventually return an error
        indicating that the AMI ID cannot be found. When Allowed AMIs is set to enabled, only allowed images are
        returned in the results, with the imageAllowed field set to true for each image. In audit-mode, the imageAllowed
        field is set to true for images that meet the account's Allowed AMIs criteria, and false for images that don't
        meet the criteria. For more information, see Allowed AMIs. The Amazon EC2 API follows an eventual consistency
        model. This means that the result of an API command you run that creates or modifies resources might not be
        immediately available to all subsequent commands you run. For guidance on how to manage eventual consistenc

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_images2(body, request_options=request_options))

    def disable_image(
        self,
        body: ActionDisableImageRequest | ActionDisableImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the AMI state to disabled and removes all launch permissions from the AMI. A disabled AMI can't be used
        for instance launches. A disabled AMI can't be shared. If an AMI was public or previously shared, it is made
        private. If an AMI was shared with an Amazon Web Services account, organization, or Organizational Unit, they
        lose access to the disabled AMI. A disabled AMI does not appear in DescribeImages API calls by default. Only the
        AMI owner can disable an AMI. You can re-enable a disabled AMI using EnableImage. For more information, see
        Disable an AMI in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_image(body, request_options=request_options))

    def enable_image(
        self,
        body: ActionEnableImageRequest | ActionEnableImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Re-enables a disabled AMI. The re-enabled AMI is marked as available and can be used for instance launches,
        appears in describe operations, and can be shared. Amazon Web Services accounts, organizations, and
        Organizational Units that lost access to the AMI when it was disabled do not regain access automatically. Once
        the AMI is available, it can be shared with them again. Only the AMI owner can re-enable a disabled AMI. For
        more information, see Disable an Amazon EC2 AMI in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_image(body, request_options=request_options))

    def export_image(
        self,
        body: ActionExportImageRequest | ActionExportImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Exports an Amazon Machine Image (AMI) to a VM file. For more information, see Exporting a VM directly from an
        Amazon Machine Image (AMI) in the VM Import/Export User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.export_image(body, request_options=request_options))

    def import_image(
        self,
        body: ActionImportImageRequest | ActionImportImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """To import your virtual machines (VMs) with a console-based experience, you can use the Import virtual machine
        images to Amazon Web Services template in the Migration Hub Orchestrator console. For more information, see the
        Migration Hub Orchestrator User Guide . Import single or multi-volume disk images or EBS snapshots into an
        Amazon Machine Image (AMI). Amazon Web Services VM Import/Export strongly recommends specifying a value for
        either the --license-type or --usage-operation parameter when you create a new VM Import task. This ensures your
        operating system is licensed appropriately and your billing is optimized. For more information, see Importing a
        VM as an image using VM Import/Export in the VM Import/Export User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.import_image(body, request_options=request_options))

    def list_images_in_recycle_bin(
        self,
        body: ActionListImagesInRecycleBinRequest | ActionListImagesInRecycleBinRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists one or more AMIs that are currently in the Recycle Bin. For more information, see Recycle Bin in the
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_images_in_recycle_bin(body, request_options=request_options))

    def register_image(
        self,
        body: ActionRegisterImageRequest | ActionRegisterImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Registers an AMI. When you're creating an instance-store backed AMI, registering the AMI is the final step in
        the creation process. For more information about creating AMIs, see Create an AMI from a snapshot and Create an
        instance-store backed AMI in the Amazon EC2 User Guide. If needed, you can deregister an AMI at any time. Any
        modifications you make to an AMI backed by an instance store volume invalidates its registration. If you make
        changes to an image, deregister the previous image and register the new image. Register a snapshot of a root
        device volume You can use RegisterImage to create an Amazon EBS-backed Linux AMI from a snapshot of a root
        device volume. You specify the snapshot using a block device mapping. You can't set the encryption state of the
        volume using the block device mapping. If the snapshot is encrypted, or encryption by default is enabled, the
        root volume of an instance launched from the AMI is encrypted. For more information, see Create an AMI from a
        snapshot and Use encryption with EBS-backed AMIs in the Amazon EC2 User Guide. Amazon Web Services Marketplace
        product codes If any snapshots have Amazon Web Services Marketplace product codes, they are copied

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.register_image(body, request_options=request_options))

    def restore_image_from_recycle_bin(
        self,
        body: ActionRestoreImageFromRecycleBinRequest | ActionRestoreImageFromRecycleBinRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Restores an AMI from the Recycle Bin. For more information, see Recover deleted Amazon EBS snapshots and
        EBS-back AMIs with Recycle Bin in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.restore_image_from_recycle_bin(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ImageApiWithRawResponse:
        return self._with_raw_response


class AsyncImageApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncImageApiWithRawResponse(client, server, auth)

    async def create_image2(
        self,
        body: ActionCreateImageRequest | ActionCreateImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon EBS-backed AMI from an Amazon EBS-backed instance that is either running or stopped. If you
        customized your instance with instance store volumes or Amazon EBS volumes in addition to the root device
        volume, the new AMI contains block device mapping information for those volumes. When you launch an instance
        from this new AMI, the instance automatically launches with those additional volumes. The location of the source
        instance determines where you can create the snapshots of the AMI: If the source instance is in a Region, you
        must create the snapshots in the same Region as the instance. If the source instance is in a Local Zone, you can
        create the snapshots in the same Local Zone or in its parent Region. If the source instance is on an Outpost
        that supports local snapshots, you can create the snapshots on the same Outpost or in the parent Region of that
        Outpost. In this case, you must use the SnapshotLocation parameter to specify where to create the snapshots. For
        more information, see Create an Amazon EBS-backed AMI in the Amazon Elastic Compute Cloud User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_image2(body, request_options=request_options))

    async def deregister_image2(
        self,
        body: ActionDeregisterImageRequest | ActionDeregisterImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters the specified AMI. A deregistered AMI can't be used to launch new instances. If a deregistered
        EBS-backed AMI matches a Recycle Bin retention rule, it moves to the Recycle Bin for the specified retention
        period. It can be restored before its retention period expires, after which it is permanently deleted. If the
        deregistered AMI doesn't match a retention rule, it is permanently deleted immediately. For more information,
        see Recover deleted Amazon EBS snapshots and EBS-backed AMIs with Recycle Bin in the Amazon EBS User Guide. When
        deregistering an EBS-backed AMI, you can optionally delete its associated snapshots at the same time. However,
        if a snapshot is associated with multiple AMIs, it won't be deleted even if specified for deletion, although the
        AMI will still be deregistered. Deregistering an AMI does not delete the following: Instances already launched
        from the AMI. You'll continue to incur usage costs for the instances until you terminate them. For EBS-backed
        AMIs: Snapshots that are associated with multiple AMIs. You'll continue to incur snapshot storage costs. For
        instance store-backed AMIs: The files uploaded to Amazon S3 during AMI creation. You'll continue

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.deregister_image2(body, request_options=request_options))

    async def describe_images2(
        self,
        body: ActionDescribeImagesRequest | ActionDescribeImagesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified images (AMIs, AKIs, and ARIs) available to you or all of the images available to you.
        The images available to you include public images, private images that you own, and private images owned by
        other Amazon Web Services accounts for which you have explicit launch permissions. Recently deregistered images
        appear in the returned results for a short interval and then return empty results. After all instances that
        reference a deregistered AMI are terminated, specifying the ID of the image will eventually return an error
        indicating that the AMI ID cannot be found. When Allowed AMIs is set to enabled, only allowed images are
        returned in the results, with the imageAllowed field set to true for each image. In audit-mode, the imageAllowed
        field is set to true for images that meet the account's Allowed AMIs criteria, and false for images that don't
        meet the criteria. For more information, see Allowed AMIs. The Amazon EC2 API follows an eventual consistency
        model. This means that the result of an API command you run that creates or modifies resources might not be
        immediately available to all subsequent commands you run. For guidance on how to manage eventual consistenc

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_images2(body, request_options=request_options))

    async def disable_image(
        self,
        body: ActionDisableImageRequest | ActionDisableImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the AMI state to disabled and removes all launch permissions from the AMI. A disabled AMI can't be used
        for instance launches. A disabled AMI can't be shared. If an AMI was public or previously shared, it is made
        private. If an AMI was shared with an Amazon Web Services account, organization, or Organizational Unit, they
        lose access to the disabled AMI. A disabled AMI does not appear in DescribeImages API calls by default. Only the
        AMI owner can disable an AMI. You can re-enable a disabled AMI using EnableImage. For more information, see
        Disable an AMI in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disable_image(body, request_options=request_options))

    async def enable_image(
        self,
        body: ActionEnableImageRequest | ActionEnableImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Re-enables a disabled AMI. The re-enabled AMI is marked as available and can be used for instance launches,
        appears in describe operations, and can be shared. Amazon Web Services accounts, organizations, and
        Organizational Units that lost access to the AMI when it was disabled do not regain access automatically. Once
        the AMI is available, it can be shared with them again. Only the AMI owner can re-enable a disabled AMI. For
        more information, see Disable an Amazon EC2 AMI in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_image(body, request_options=request_options))

    async def export_image(
        self,
        body: ActionExportImageRequest | ActionExportImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Exports an Amazon Machine Image (AMI) to a VM file. For more information, see Exporting a VM directly from an
        Amazon Machine Image (AMI) in the VM Import/Export User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.export_image(body, request_options=request_options))

    async def import_image(
        self,
        body: ActionImportImageRequest | ActionImportImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """To import your virtual machines (VMs) with a console-based experience, you can use the Import virtual machine
        images to Amazon Web Services template in the Migration Hub Orchestrator console. For more information, see the
        Migration Hub Orchestrator User Guide . Import single or multi-volume disk images or EBS snapshots into an
        Amazon Machine Image (AMI). Amazon Web Services VM Import/Export strongly recommends specifying a value for
        either the --license-type or --usage-operation parameter when you create a new VM Import task. This ensures your
        operating system is licensed appropriately and your billing is optimized. For more information, see Importing a
        VM as an image using VM Import/Export in the VM Import/Export User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.import_image(body, request_options=request_options))

    async def list_images_in_recycle_bin(
        self,
        body: ActionListImagesInRecycleBinRequest | ActionListImagesInRecycleBinRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists one or more AMIs that are currently in the Recycle Bin. For more information, see Recycle Bin in the
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_images_in_recycle_bin(body, request_options=request_options))

    async def register_image(
        self,
        body: ActionRegisterImageRequest | ActionRegisterImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers an AMI. When you're creating an instance-store backed AMI, registering the AMI is the final step in
        the creation process. For more information about creating AMIs, see Create an AMI from a snapshot and Create an
        instance-store backed AMI in the Amazon EC2 User Guide. If needed, you can deregister an AMI at any time. Any
        modifications you make to an AMI backed by an instance store volume invalidates its registration. If you make
        changes to an image, deregister the previous image and register the new image. Register a snapshot of a root
        device volume You can use RegisterImage to create an Amazon EBS-backed Linux AMI from a snapshot of a root
        device volume. You specify the snapshot using a block device mapping. You can't set the encryption state of the
        volume using the block device mapping. If the snapshot is encrypted, or encryption by default is enabled, the
        root volume of an instance launched from the AMI is encrypted. For more information, see Create an AMI from a
        snapshot and Use encryption with EBS-backed AMIs in the Amazon EC2 User Guide. Amazon Web Services Marketplace
        product codes If any snapshots have Amazon Web Services Marketplace product codes, they are copied

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.register_image(body, request_options=request_options))

    async def restore_image_from_recycle_bin(
        self,
        body: ActionRestoreImageFromRecycleBinRequest | ActionRestoreImageFromRecycleBinRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Restores an AMI from the Recycle Bin. For more information, see Recover deleted Amazon EBS snapshots and
        EBS-back AMIs with Recycle Bin in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.restore_image_from_recycle_bin(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncImageApiWithRawResponse:
        return self._with_raw_response


class ImageApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_image2(
        self,
        body: ActionCreateImageRequest | ActionCreateImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an Amazon EBS-backed AMI from an Amazon EBS-backed instance that is either running or stopped. If you
        customized your instance with instance store volumes or Amazon EBS volumes in addition to the root device
        volume, the new AMI contains block device mapping information for those volumes. When you launch an instance
        from this new AMI, the instance automatically launches with those additional volumes. The location of the source
        instance determines where you can create the snapshots of the AMI: If the source instance is in a Region, you
        must create the snapshots in the same Region as the instance. If the source instance is in a Local Zone, you can
        create the snapshots in the same Local Zone or in its parent Region. If the source instance is on an Outpost
        that supports local snapshots, you can create the snapshots on the same Outpost or in the parent Region of that
        Outpost. In this case, you must use the SnapshotLocation parameter to specify where to create the snapshots. For
        more information, see Create an Amazon EBS-backed AMI in the Amazon Elastic Compute Cloud User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateImageRequest | ActionCreateImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def deregister_image2(
        self,
        body: ActionDeregisterImageRequest | ActionDeregisterImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deregisters the specified AMI. A deregistered AMI can't be used to launch new instances. If a deregistered
        EBS-backed AMI matches a Recycle Bin retention rule, it moves to the Recycle Bin for the specified retention
        period. It can be restored before its retention period expires, after which it is permanently deleted. If the
        deregistered AMI doesn't match a retention rule, it is permanently deleted immediately. For more information,
        see Recover deleted Amazon EBS snapshots and EBS-backed AMIs with Recycle Bin in the Amazon EBS User Guide. When
        deregistering an EBS-backed AMI, you can optionally delete its associated snapshots at the same time. However,
        if a snapshot is associated with multiple AMIs, it won't be deleted even if specified for deletion, although the
        AMI will still be deregistered. Deregistering an AMI does not delete the following: Instances already launched
        from the AMI. You'll continue to incur usage costs for the instances until you terminate them. For EBS-backed
        AMIs: Snapshots that are associated with multiple AMIs. You'll continue to incur snapshot storage costs. For
        instance store-backed AMIs: The files uploaded to Amazon S3 during AMI creation. You'll continue

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeregisterImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeregisterImageRequest | ActionDeregisterImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_images2(
        self,
        body: ActionDescribeImagesRequest | ActionDescribeImagesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified images (AMIs, AKIs, and ARIs) available to you or all of the images available to you.
        The images available to you include public images, private images that you own, and private images owned by
        other Amazon Web Services accounts for which you have explicit launch permissions. Recently deregistered images
        appear in the returned results for a short interval and then return empty results. After all instances that
        reference a deregistered AMI are terminated, specifying the ID of the image will eventually return an error
        indicating that the AMI ID cannot be found. When Allowed AMIs is set to enabled, only allowed images are
        returned in the results, with the imageAllowed field set to true for each image. In audit-mode, the imageAllowed
        field is set to true for images that meet the account's Allowed AMIs criteria, and false for images that don't
        meet the criteria. For more information, see Allowed AMIs. The Amazon EC2 API follows an eventual consistency
        model. This means that the result of an API command you run that creates or modifies resources might not be
        immediately available to all subsequent commands you run. For guidance on how to manage eventual consistenc

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeImages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeImagesRequest | ActionDescribeImagesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disable_image(
        self,
        body: ActionDisableImageRequest | ActionDisableImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Sets the AMI state to disabled and removes all launch permissions from the AMI. A disabled AMI can't be used
        for instance launches. A disabled AMI can't be shared. If an AMI was public or previously shared, it is made
        private. If an AMI was shared with an Amazon Web Services account, organization, or Organizational Unit, they
        lose access to the disabled AMI. A disabled AMI does not appear in DescribeImages API calls by default. Only the
        AMI owner can disable an AMI. You can re-enable a disabled AMI using EnableImage. For more information, see
        Disable an AMI in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDisableImageRequest | ActionDisableImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def enable_image(
        self,
        body: ActionEnableImageRequest | ActionEnableImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Re-enables a disabled AMI. The re-enabled AMI is marked as available and can be used for instance launches,
        appears in describe operations, and can be shared. Amazon Web Services accounts, organizations, and
        Organizational Units that lost access to the AMI when it was disabled do not regain access automatically. Once
        the AMI is available, it can be shared with them again. Only the AMI owner can re-enable a disabled AMI. For
        more information, see Disable an Amazon EC2 AMI in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionEnableImageRequest | ActionEnableImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def export_image(
        self,
        body: ActionExportImageRequest | ActionExportImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Exports an Amazon Machine Image (AMI) to a VM file. For more information, see Exporting a VM directly from an
        Amazon Machine Image (AMI) in the VM Import/Export User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExportImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionExportImageRequest | ActionExportImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def import_image(
        self,
        body: ActionImportImageRequest | ActionImportImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """To import your virtual machines (VMs) with a console-based experience, you can use the Import virtual machine
        images to Amazon Web Services template in the Migration Hub Orchestrator console. For more information, see the
        Migration Hub Orchestrator User Guide . Import single or multi-volume disk images or EBS snapshots into an
        Amazon Machine Image (AMI). Amazon Web Services VM Import/Export strongly recommends specifying a value for
        either the --license-type or --usage-operation parameter when you create a new VM Import task. This ensures your
        operating system is licensed appropriately and your billing is optimized. For more information, see Importing a
        VM as an image using VM Import/Export in the VM Import/Export User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ImportImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionImportImageRequest | ActionImportImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_images_in_recycle_bin(
        self,
        body: ActionListImagesInRecycleBinRequest | ActionListImagesInRecycleBinRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists one or more AMIs that are currently in the Recycle Bin. For more information, see Recycle Bin in the
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListImagesInRecycleBin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListImagesInRecycleBinRequest | ActionListImagesInRecycleBinRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def register_image(
        self,
        body: ActionRegisterImageRequest | ActionRegisterImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Registers an AMI. When you're creating an instance-store backed AMI, registering the AMI is the final step in
        the creation process. For more information about creating AMIs, see Create an AMI from a snapshot and Create an
        instance-store backed AMI in the Amazon EC2 User Guide. If needed, you can deregister an AMI at any time. Any
        modifications you make to an AMI backed by an instance store volume invalidates its registration. If you make
        changes to an image, deregister the previous image and register the new image. Register a snapshot of a root
        device volume You can use RegisterImage to create an Amazon EBS-backed Linux AMI from a snapshot of a root
        device volume. You specify the snapshot using a block device mapping. You can't set the encryption state of the
        volume using the block device mapping. If the snapshot is encrypted, or encryption by default is enabled, the
        root volume of an instance launched from the AMI is encrypted. For more information, see Create an AMI from a
        snapshot and Use encryption with EBS-backed AMIs in the Amazon EC2 User Guide. Amazon Web Services Marketplace
        product codes If any snapshots have Amazon Web Services Marketplace product codes, they are copied

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RegisterImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRegisterImageRequest | ActionRegisterImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def restore_image_from_recycle_bin(
        self,
        body: ActionRestoreImageFromRecycleBinRequest | ActionRestoreImageFromRecycleBinRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Restores an AMI from the Recycle Bin. For more information, see Recover deleted Amazon EBS snapshots and
        EBS-back AMIs with Recycle Bin in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RestoreImageFromRecycleBin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRestoreImageFromRecycleBinRequest | ActionRestoreImageFromRecycleBinRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncImageApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_image2(
        self,
        body: ActionCreateImageRequest | ActionCreateImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an Amazon EBS-backed AMI from an Amazon EBS-backed instance that is either running or stopped. If you
        customized your instance with instance store volumes or Amazon EBS volumes in addition to the root device
        volume, the new AMI contains block device mapping information for those volumes. When you launch an instance
        from this new AMI, the instance automatically launches with those additional volumes. The location of the source
        instance determines where you can create the snapshots of the AMI: If the source instance is in a Region, you
        must create the snapshots in the same Region as the instance. If the source instance is in a Local Zone, you can
        create the snapshots in the same Local Zone or in its parent Region. If the source instance is on an Outpost
        that supports local snapshots, you can create the snapshots on the same Outpost or in the parent Region of that
        Outpost. In this case, you must use the SnapshotLocation parameter to specify where to create the snapshots. For
        more information, see Create an Amazon EBS-backed AMI in the Amazon Elastic Compute Cloud User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateImageRequest | ActionCreateImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def deregister_image2(
        self,
        body: ActionDeregisterImageRequest | ActionDeregisterImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deregisters the specified AMI. A deregistered AMI can't be used to launch new instances. If a deregistered
        EBS-backed AMI matches a Recycle Bin retention rule, it moves to the Recycle Bin for the specified retention
        period. It can be restored before its retention period expires, after which it is permanently deleted. If the
        deregistered AMI doesn't match a retention rule, it is permanently deleted immediately. For more information,
        see Recover deleted Amazon EBS snapshots and EBS-backed AMIs with Recycle Bin in the Amazon EBS User Guide. When
        deregistering an EBS-backed AMI, you can optionally delete its associated snapshots at the same time. However,
        if a snapshot is associated with multiple AMIs, it won't be deleted even if specified for deletion, although the
        AMI will still be deregistered. Deregistering an AMI does not delete the following: Instances already launched
        from the AMI. You'll continue to incur usage costs for the instances until you terminate them. For EBS-backed
        AMIs: Snapshots that are associated with multiple AMIs. You'll continue to incur snapshot storage costs. For
        instance store-backed AMIs: The files uploaded to Amazon S3 during AMI creation. You'll continue

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeregisterImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeregisterImageRequest | ActionDeregisterImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_images2(
        self,
        body: ActionDescribeImagesRequest | ActionDescribeImagesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified images (AMIs, AKIs, and ARIs) available to you or all of the images available to you.
        The images available to you include public images, private images that you own, and private images owned by
        other Amazon Web Services accounts for which you have explicit launch permissions. Recently deregistered images
        appear in the returned results for a short interval and then return empty results. After all instances that
        reference a deregistered AMI are terminated, specifying the ID of the image will eventually return an error
        indicating that the AMI ID cannot be found. When Allowed AMIs is set to enabled, only allowed images are
        returned in the results, with the imageAllowed field set to true for each image. In audit-mode, the imageAllowed
        field is set to true for images that meet the account's Allowed AMIs criteria, and false for images that don't
        meet the criteria. For more information, see Allowed AMIs. The Amazon EC2 API follows an eventual consistency
        model. This means that the result of an API command you run that creates or modifies resources might not be
        immediately available to all subsequent commands you run. For guidance on how to manage eventual consistenc

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeImages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeImagesRequest | ActionDescribeImagesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disable_image(
        self,
        body: ActionDisableImageRequest | ActionDisableImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Sets the AMI state to disabled and removes all launch permissions from the AMI. A disabled AMI can't be used
        for instance launches. A disabled AMI can't be shared. If an AMI was public or previously shared, it is made
        private. If an AMI was shared with an Amazon Web Services account, organization, or Organizational Unit, they
        lose access to the disabled AMI. A disabled AMI does not appear in DescribeImages API calls by default. Only the
        AMI owner can disable an AMI. You can re-enable a disabled AMI using EnableImage. For more information, see
        Disable an AMI in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDisableImageRequest | ActionDisableImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def enable_image(
        self,
        body: ActionEnableImageRequest | ActionEnableImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Re-enables a disabled AMI. The re-enabled AMI is marked as available and can be used for instance launches,
        appears in describe operations, and can be shared. Amazon Web Services accounts, organizations, and
        Organizational Units that lost access to the AMI when it was disabled do not regain access automatically. Once
        the AMI is available, it can be shared with them again. Only the AMI owner can re-enable a disabled AMI. For
        more information, see Disable an Amazon EC2 AMI in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionEnableImageRequest | ActionEnableImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def export_image(
        self,
        body: ActionExportImageRequest | ActionExportImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Exports an Amazon Machine Image (AMI) to a VM file. For more information, see Exporting a VM directly from an
        Amazon Machine Image (AMI) in the VM Import/Export User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ExportImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionExportImageRequest | ActionExportImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def import_image(
        self,
        body: ActionImportImageRequest | ActionImportImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """To import your virtual machines (VMs) with a console-based experience, you can use the Import virtual machine
        images to Amazon Web Services template in the Migration Hub Orchestrator console. For more information, see the
        Migration Hub Orchestrator User Guide . Import single or multi-volume disk images or EBS snapshots into an
        Amazon Machine Image (AMI). Amazon Web Services VM Import/Export strongly recommends specifying a value for
        either the --license-type or --usage-operation parameter when you create a new VM Import task. This ensures your
        operating system is licensed appropriately and your billing is optimized. For more information, see Importing a
        VM as an image using VM Import/Export in the VM Import/Export User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ImportImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionImportImageRequest | ActionImportImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_images_in_recycle_bin(
        self,
        body: ActionListImagesInRecycleBinRequest | ActionListImagesInRecycleBinRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists one or more AMIs that are currently in the Recycle Bin. For more information, see Recycle Bin in the
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListImagesInRecycleBin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListImagesInRecycleBinRequest | ActionListImagesInRecycleBinRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def register_image(
        self,
        body: ActionRegisterImageRequest | ActionRegisterImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Registers an AMI. When you're creating an instance-store backed AMI, registering the AMI is the final step in
        the creation process. For more information about creating AMIs, see Create an AMI from a snapshot and Create an
        instance-store backed AMI in the Amazon EC2 User Guide. If needed, you can deregister an AMI at any time. Any
        modifications you make to an AMI backed by an instance store volume invalidates its registration. If you make
        changes to an image, deregister the previous image and register the new image. Register a snapshot of a root
        device volume You can use RegisterImage to create an Amazon EBS-backed Linux AMI from a snapshot of a root
        device volume. You specify the snapshot using a block device mapping. You can't set the encryption state of the
        volume using the block device mapping. If the snapshot is encrypted, or encryption by default is enabled, the
        root volume of an instance launched from the AMI is encrypted. For more information, see Create an AMI from a
        snapshot and Use encryption with EBS-backed AMIs in the Amazon EC2 User Guide. Amazon Web Services Marketplace
        product codes If any snapshots have Amazon Web Services Marketplace product codes, they are copied

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RegisterImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRegisterImageRequest | ActionRegisterImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def restore_image_from_recycle_bin(
        self,
        body: ActionRestoreImageFromRecycleBinRequest | ActionRestoreImageFromRecycleBinRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Restores an AMI from the Recycle Bin. For more information, see Recover deleted Amazon EBS snapshots and
        EBS-back AMIs with Recycle Bin in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RestoreImageFromRecycleBin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRestoreImageFromRecycleBinRequest | ActionRestoreImageFromRecycleBinRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
