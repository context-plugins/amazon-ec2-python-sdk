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
from ..models.action_attach_volume_request import ActionAttachVolumeRequest, ActionAttachVolumeRequestDict
from ..models.action_create_volume_request import ActionCreateVolumeRequest, ActionCreateVolumeRequestDict
from ..models.action_delete_volume_request import ActionDeleteVolumeRequest, ActionDeleteVolumeRequestDict
from ..models.action_describe_volumes_request import ActionDescribeVolumesRequest, ActionDescribeVolumesRequestDict
from ..models.action_detach_volume_request import ActionDetachVolumeRequest, ActionDetachVolumeRequestDict
from ..models.action_import_volume_request import ActionImportVolumeRequest, ActionImportVolumeRequestDict
from ..models.action_list_volumes_in_recycle_bin_request import (
    ActionListVolumesInRecycleBinRequest,
    ActionListVolumesInRecycleBinRequestDict,
)
from ..models.action_modify_volume_request import ActionModifyVolumeRequest, ActionModifyVolumeRequestDict
from ..models.action_restore_volume_from_recycle_bin_request import (
    ActionRestoreVolumeFromRecycleBinRequest,
    ActionRestoreVolumeFromRecycleBinRequestDict,
)
from ..server.server import Server


class VolumeApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VolumeApiWithRawResponse(client, server, auth)

    def attach_volume(
        self,
        body: ActionAttachVolumeRequest | ActionAttachVolumeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an Amazon EBS volume to a running or stopped instance, and exposes it to the instance with the
        specified device name. The maximum number of Amazon EBS volumes that you can attach to an instance depends on
        the instance type. If you exceed the volume attachment limit for an instance type, the attachment request fails
        with the AttachmentLimitExceeded error. For more information, see Instance volume limits. After you attach an
        EBS volume, you must make it available for use. For more information, see Make an EBS volume available for use.
        If a volume has an Amazon Web Services Marketplace product code: The volume can be attached only to a stopped
        instance. Amazon Web Services Marketplace product codes are copied from the volume to the instance. You must be
        subscribed to the product. The instance type and operating system of the instance must support the product. For
        example, you can't detach a volume from a Windows instance and attach it to a Linux instance. For more
        information, see Attach an Amazon EBS volume to an instance in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.attach_volume(body, request_options=request_options))

    def create_volume(
        self,
        body: ActionCreateVolumeRequest | ActionCreateVolumeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an EBS volume that can be attached to an instance in the same Availability Zone. You can create a new
        empty volume or restore a volume from an EBS snapshot. Any Amazon Web Services Marketplace product codes from
        the snapshot are propagated to the volume. You can create encrypted volumes. Encrypted volumes must be attached
        to instances that support Amazon EBS encryption. Volumes that are created from encrypted snapshots are also
        automatically encrypted. For more information, see Amazon EBS encryption in the Amazon EBS User Guide. You can
        tag your volumes during creation. For more information, see Tag your Amazon EC2 resources in the Amazon EC2 User
        Guide. For more information, see Create an Amazon EBS volume in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_volume(body, request_options=request_options))

    def delete_volume(
        self,
        body: ActionDeleteVolumeRequest | ActionDeleteVolumeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified EBS volume. The volume must be in the available state (not attached to an instance).
        The volume can remain in the deleting state for several minutes. For more information, see Delete an Amazon EBS
        volume in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_volume(body, request_options=request_options))

    def describe_volumes(
        self,
        body: ActionDescribeVolumesRequest | ActionDescribeVolumesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified EBS volumes or all of your EBS volumes. If you are describing a long list of volumes,
        we recommend that you paginate the output to make the list more manageable. For more information, see
        Pagination. For more information about EBS volumes, see Amazon EBS volumes in the Amazon EBS User Guide. We
        strongly recommend using only paginated requests. Unpaginated requests are susceptible to throttling and
        timeouts. The order of the elements in the response, including those within nested structures, might vary.
        Applications should not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_volumes(body, request_options=request_options))

    def detach_volume(
        self,
        body: ActionDetachVolumeRequest | ActionDetachVolumeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches an EBS volume from an instance. Make sure to unmount any file systems on the device within your
        operating system before detaching the volume. Failure to do so can result in the volume becoming stuck in the
        busy state while detaching. If this happens, detachment can be delayed indefinitely until you unmount the
        volume, force detachment, reboot the instance, or all three. If an EBS volume is the root device of an instance,
        it can't be detached while the instance is running. To detach the root volume, stop the instance first. When a
        volume with an Amazon Web Services Marketplace product code is detached from an instance, the product code is no
        longer associated with the instance. You can't detach or force detach volumes that are attached to Amazon Web
        Services-managed resources. Attempting to do this results in the UnsupportedOperationException exception. For
        more information, see Detach an Amazon EBS volume in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detach_volume(body, request_options=request_options))

    def import_volume(
        self,
        body: ActionImportVolumeRequest | ActionImportVolumeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API action supports only single-volume VMs. To import multi-volume VMs, use ImportImage instead. To
        import a disk to a snapshot, use ImportSnapshot instead. Creates an import volume task using metadata from the
        specified disk image. For information about the import manifest referenced by this API action, see VM Import
        Manifest. This API action is not supported by the Command Line Interface (CLI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.import_volume(body, request_options=request_options))

    def list_volumes_in_recycle_bin(
        self,
        body: ActionListVolumesInRecycleBinRequest | ActionListVolumesInRecycleBinRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists one or more volumes that are currently in the Recycle Bin.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_volumes_in_recycle_bin(body, request_options=request_options))

    def modify_volume(
        self,
        body: ActionModifyVolumeRequest | ActionModifyVolumeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """You can modify several parameters of an existing EBS volume, including volume size, volume type, and IOPS
        capacity. If your EBS volume is attached to a current-generation EC2 instance type, you might be able to apply
        these changes without stopping the instance or detaching the volume from it. For more information about
        modifying EBS volumes, see Amazon EBS Elastic Volumes in the Amazon EBS User Guide. When you complete a resize
        operation on your volume, you need to extend the volume's file-system size to take advantage of the new storage
        capacity. For more information, see Extend the file system. For more information, see Monitor the progress of
        volume modifications in the Amazon EBS User Guide. With previous-generation instance types, resizing an EBS
        volume might require detaching and reattaching the volume or stopping and restarting the instance. After you
        initiate a volume modification, you must wait for that modification to reach the completed state before you can
        initiate another modification for the same volume. You can modify a volume up to four times within a rolling
        24-hour period, as long as the volume is in the in-use or available state, and all previous modifications fo

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_volume(body, request_options=request_options))

    def restore_volume_from_recycle_bin(
        self,
        body: ActionRestoreVolumeFromRecycleBinRequest | ActionRestoreVolumeFromRecycleBinRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Restores a volume from the Recycle Bin. For more information, see Restore volumes from the Recycle Bin in the
        Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.restore_volume_from_recycle_bin(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VolumeApiWithRawResponse:
        return self._with_raw_response


class AsyncVolumeApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVolumeApiWithRawResponse(client, server, auth)

    async def attach_volume(
        self,
        body: ActionAttachVolumeRequest | ActionAttachVolumeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an Amazon EBS volume to a running or stopped instance, and exposes it to the instance with the
        specified device name. The maximum number of Amazon EBS volumes that you can attach to an instance depends on
        the instance type. If you exceed the volume attachment limit for an instance type, the attachment request fails
        with the AttachmentLimitExceeded error. For more information, see Instance volume limits. After you attach an
        EBS volume, you must make it available for use. For more information, see Make an EBS volume available for use.
        If a volume has an Amazon Web Services Marketplace product code: The volume can be attached only to a stopped
        instance. Amazon Web Services Marketplace product codes are copied from the volume to the instance. You must be
        subscribed to the product. The instance type and operating system of the instance must support the product. For
        example, you can't detach a volume from a Windows instance and attach it to a Linux instance. For more
        information, see Attach an Amazon EBS volume to an instance in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.attach_volume(body, request_options=request_options))

    async def create_volume(
        self,
        body: ActionCreateVolumeRequest | ActionCreateVolumeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an EBS volume that can be attached to an instance in the same Availability Zone. You can create a new
        empty volume or restore a volume from an EBS snapshot. Any Amazon Web Services Marketplace product codes from
        the snapshot are propagated to the volume. You can create encrypted volumes. Encrypted volumes must be attached
        to instances that support Amazon EBS encryption. Volumes that are created from encrypted snapshots are also
        automatically encrypted. For more information, see Amazon EBS encryption in the Amazon EBS User Guide. You can
        tag your volumes during creation. For more information, see Tag your Amazon EC2 resources in the Amazon EC2 User
        Guide. For more information, see Create an Amazon EBS volume in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_volume(body, request_options=request_options))

    async def delete_volume(
        self,
        body: ActionDeleteVolumeRequest | ActionDeleteVolumeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified EBS volume. The volume must be in the available state (not attached to an instance).
        The volume can remain in the deleting state for several minutes. For more information, see Delete an Amazon EBS
        volume in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_volume(body, request_options=request_options))

    async def describe_volumes(
        self,
        body: ActionDescribeVolumesRequest | ActionDescribeVolumesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified EBS volumes or all of your EBS volumes. If you are describing a long list of volumes,
        we recommend that you paginate the output to make the list more manageable. For more information, see
        Pagination. For more information about EBS volumes, see Amazon EBS volumes in the Amazon EBS User Guide. We
        strongly recommend using only paginated requests. Unpaginated requests are susceptible to throttling and
        timeouts. The order of the elements in the response, including those within nested structures, might vary.
        Applications should not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_volumes(body, request_options=request_options))

    async def detach_volume(
        self,
        body: ActionDetachVolumeRequest | ActionDetachVolumeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches an EBS volume from an instance. Make sure to unmount any file systems on the device within your
        operating system before detaching the volume. Failure to do so can result in the volume becoming stuck in the
        busy state while detaching. If this happens, detachment can be delayed indefinitely until you unmount the
        volume, force detachment, reboot the instance, or all three. If an EBS volume is the root device of an instance,
        it can't be detached while the instance is running. To detach the root volume, stop the instance first. When a
        volume with an Amazon Web Services Marketplace product code is detached from an instance, the product code is no
        longer associated with the instance. You can't detach or force detach volumes that are attached to Amazon Web
        Services-managed resources. Attempting to do this results in the UnsupportedOperationException exception. For
        more information, see Detach an Amazon EBS volume in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.detach_volume(body, request_options=request_options))

    async def import_volume(
        self,
        body: ActionImportVolumeRequest | ActionImportVolumeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API action supports only single-volume VMs. To import multi-volume VMs, use ImportImage instead. To
        import a disk to a snapshot, use ImportSnapshot instead. Creates an import volume task using metadata from the
        specified disk image. For information about the import manifest referenced by this API action, see VM Import
        Manifest. This API action is not supported by the Command Line Interface (CLI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.import_volume(body, request_options=request_options))

    async def list_volumes_in_recycle_bin(
        self,
        body: ActionListVolumesInRecycleBinRequest | ActionListVolumesInRecycleBinRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists one or more volumes that are currently in the Recycle Bin.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_volumes_in_recycle_bin(body, request_options=request_options))

    async def modify_volume(
        self,
        body: ActionModifyVolumeRequest | ActionModifyVolumeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """You can modify several parameters of an existing EBS volume, including volume size, volume type, and IOPS
        capacity. If your EBS volume is attached to a current-generation EC2 instance type, you might be able to apply
        these changes without stopping the instance or detaching the volume from it. For more information about
        modifying EBS volumes, see Amazon EBS Elastic Volumes in the Amazon EBS User Guide. When you complete a resize
        operation on your volume, you need to extend the volume's file-system size to take advantage of the new storage
        capacity. For more information, see Extend the file system. For more information, see Monitor the progress of
        volume modifications in the Amazon EBS User Guide. With previous-generation instance types, resizing an EBS
        volume might require detaching and reattaching the volume or stopping and restarting the instance. After you
        initiate a volume modification, you must wait for that modification to reach the completed state before you can
        initiate another modification for the same volume. You can modify a volume up to four times within a rolling
        24-hour period, as long as the volume is in the in-use or available state, and all previous modifications fo

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_volume(body, request_options=request_options))

    async def restore_volume_from_recycle_bin(
        self,
        body: ActionRestoreVolumeFromRecycleBinRequest | ActionRestoreVolumeFromRecycleBinRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Restores a volume from the Recycle Bin. For more information, see Restore volumes from the Recycle Bin in the
        Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.restore_volume_from_recycle_bin(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVolumeApiWithRawResponse:
        return self._with_raw_response


class VolumeApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_volume(
        self,
        body: ActionAttachVolumeRequest | ActionAttachVolumeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Attaches an Amazon EBS volume to a running or stopped instance, and exposes it to the instance with the
        specified device name. The maximum number of Amazon EBS volumes that you can attach to an instance depends on
        the instance type. If you exceed the volume attachment limit for an instance type, the attachment request fails
        with the AttachmentLimitExceeded error. For more information, see Instance volume limits. After you attach an
        EBS volume, you must make it available for use. For more information, see Make an EBS volume available for use.
        If a volume has an Amazon Web Services Marketplace product code: The volume can be attached only to a stopped
        instance. Amazon Web Services Marketplace product codes are copied from the volume to the instance. You must be
        subscribed to the product. The instance type and operating system of the instance must support the product. For
        example, you can't detach a volume from a Windows instance and attach it to a Linux instance. For more
        information, see Attach an Amazon EBS volume to an instance in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachVolume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachVolumeRequest | ActionAttachVolumeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_volume(
        self,
        body: ActionCreateVolumeRequest | ActionCreateVolumeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an EBS volume that can be attached to an instance in the same Availability Zone. You can create a new
        empty volume or restore a volume from an EBS snapshot. Any Amazon Web Services Marketplace product codes from
        the snapshot are propagated to the volume. You can create encrypted volumes. Encrypted volumes must be attached
        to instances that support Amazon EBS encryption. Volumes that are created from encrypted snapshots are also
        automatically encrypted. For more information, see Amazon EBS encryption in the Amazon EBS User Guide. You can
        tag your volumes during creation. For more information, see Tag your Amazon EC2 resources in the Amazon EC2 User
        Guide. For more information, see Create an Amazon EBS volume in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVolume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateVolumeRequest | ActionCreateVolumeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_volume(
        self,
        body: ActionDeleteVolumeRequest | ActionDeleteVolumeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified EBS volume. The volume must be in the available state (not attached to an instance).
        The volume can remain in the deleting state for several minutes. For more information, see Delete an Amazon EBS
        volume in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVolume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteVolumeRequest | ActionDeleteVolumeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_volumes(
        self,
        body: ActionDescribeVolumesRequest | ActionDescribeVolumesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified EBS volumes or all of your EBS volumes. If you are describing a long list of volumes,
        we recommend that you paginate the output to make the list more manageable. For more information, see
        Pagination. For more information about EBS volumes, see Amazon EBS volumes in the Amazon EBS User Guide. We
        strongly recommend using only paginated requests. Unpaginated requests are susceptible to throttling and
        timeouts. The order of the elements in the response, including those within nested structures, might vary.
        Applications should not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVolumes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeVolumesRequest | ActionDescribeVolumesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def detach_volume(
        self,
        body: ActionDetachVolumeRequest | ActionDetachVolumeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Detaches an EBS volume from an instance. Make sure to unmount any file systems on the device within your
        operating system before detaching the volume. Failure to do so can result in the volume becoming stuck in the
        busy state while detaching. If this happens, detachment can be delayed indefinitely until you unmount the
        volume, force detachment, reboot the instance, or all three. If an EBS volume is the root device of an instance,
        it can't be detached while the instance is running. To detach the root volume, stop the instance first. When a
        volume with an Amazon Web Services Marketplace product code is detached from an instance, the product code is no
        longer associated with the instance. You can't detach or force detach volumes that are attached to Amazon Web
        Services-managed resources. Attempting to do this results in the UnsupportedOperationException exception. For
        more information, see Detach an Amazon EBS volume in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachVolume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachVolumeRequest | ActionDetachVolumeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def import_volume(
        self,
        body: ActionImportVolumeRequest | ActionImportVolumeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This API action supports only single-volume VMs. To import multi-volume VMs, use ImportImage instead. To
        import a disk to a snapshot, use ImportSnapshot instead. Creates an import volume task using metadata from the
        specified disk image. For information about the import manifest referenced by this API action, see VM Import
        Manifest. This API action is not supported by the Command Line Interface (CLI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ImportVolume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionImportVolumeRequest | ActionImportVolumeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_volumes_in_recycle_bin(
        self,
        body: ActionListVolumesInRecycleBinRequest | ActionListVolumesInRecycleBinRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists one or more volumes that are currently in the Recycle Bin.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListVolumesInRecycleBin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListVolumesInRecycleBinRequest | ActionListVolumesInRecycleBinRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_volume(
        self,
        body: ActionModifyVolumeRequest | ActionModifyVolumeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """You can modify several parameters of an existing EBS volume, including volume size, volume type, and IOPS
        capacity. If your EBS volume is attached to a current-generation EC2 instance type, you might be able to apply
        these changes without stopping the instance or detaching the volume from it. For more information about
        modifying EBS volumes, see Amazon EBS Elastic Volumes in the Amazon EBS User Guide. When you complete a resize
        operation on your volume, you need to extend the volume's file-system size to take advantage of the new storage
        capacity. For more information, see Extend the file system. For more information, see Monitor the progress of
        volume modifications in the Amazon EBS User Guide. With previous-generation instance types, resizing an EBS
        volume might require detaching and reattaching the volume or stopping and restarting the instance. After you
        initiate a volume modification, you must wait for that modification to reach the completed state before you can
        initiate another modification for the same volume. You can modify a volume up to four times within a rolling
        24-hour period, as long as the volume is in the in-use or available state, and all previous modifications fo

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVolume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyVolumeRequest | ActionModifyVolumeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def restore_volume_from_recycle_bin(
        self,
        body: ActionRestoreVolumeFromRecycleBinRequest | ActionRestoreVolumeFromRecycleBinRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Restores a volume from the Recycle Bin. For more information, see Restore volumes from the Recycle Bin in the
        Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RestoreVolumeFromRecycleBin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRestoreVolumeFromRecycleBinRequest | ActionRestoreVolumeFromRecycleBinRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVolumeApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_volume(
        self,
        body: ActionAttachVolumeRequest | ActionAttachVolumeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Attaches an Amazon EBS volume to a running or stopped instance, and exposes it to the instance with the
        specified device name. The maximum number of Amazon EBS volumes that you can attach to an instance depends on
        the instance type. If you exceed the volume attachment limit for an instance type, the attachment request fails
        with the AttachmentLimitExceeded error. For more information, see Instance volume limits. After you attach an
        EBS volume, you must make it available for use. For more information, see Make an EBS volume available for use.
        If a volume has an Amazon Web Services Marketplace product code: The volume can be attached only to a stopped
        instance. Amazon Web Services Marketplace product codes are copied from the volume to the instance. You must be
        subscribed to the product. The instance type and operating system of the instance must support the product. For
        example, you can't detach a volume from a Windows instance and attach it to a Linux instance. For more
        information, see Attach an Amazon EBS volume to an instance in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachVolume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachVolumeRequest | ActionAttachVolumeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_volume(
        self,
        body: ActionCreateVolumeRequest | ActionCreateVolumeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an EBS volume that can be attached to an instance in the same Availability Zone. You can create a new
        empty volume or restore a volume from an EBS snapshot. Any Amazon Web Services Marketplace product codes from
        the snapshot are propagated to the volume. You can create encrypted volumes. Encrypted volumes must be attached
        to instances that support Amazon EBS encryption. Volumes that are created from encrypted snapshots are also
        automatically encrypted. For more information, see Amazon EBS encryption in the Amazon EBS User Guide. You can
        tag your volumes during creation. For more information, see Tag your Amazon EC2 resources in the Amazon EC2 User
        Guide. For more information, see Create an Amazon EBS volume in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVolume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateVolumeRequest | ActionCreateVolumeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_volume(
        self,
        body: ActionDeleteVolumeRequest | ActionDeleteVolumeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified EBS volume. The volume must be in the available state (not attached to an instance).
        The volume can remain in the deleting state for several minutes. For more information, see Delete an Amazon EBS
        volume in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVolume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteVolumeRequest | ActionDeleteVolumeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_volumes(
        self,
        body: ActionDescribeVolumesRequest | ActionDescribeVolumesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified EBS volumes or all of your EBS volumes. If you are describing a long list of volumes,
        we recommend that you paginate the output to make the list more manageable. For more information, see
        Pagination. For more information about EBS volumes, see Amazon EBS volumes in the Amazon EBS User Guide. We
        strongly recommend using only paginated requests. Unpaginated requests are susceptible to throttling and
        timeouts. The order of the elements in the response, including those within nested structures, might vary.
        Applications should not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVolumes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeVolumesRequest | ActionDescribeVolumesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def detach_volume(
        self,
        body: ActionDetachVolumeRequest | ActionDetachVolumeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Detaches an EBS volume from an instance. Make sure to unmount any file systems on the device within your
        operating system before detaching the volume. Failure to do so can result in the volume becoming stuck in the
        busy state while detaching. If this happens, detachment can be delayed indefinitely until you unmount the
        volume, force detachment, reboot the instance, or all three. If an EBS volume is the root device of an instance,
        it can't be detached while the instance is running. To detach the root volume, stop the instance first. When a
        volume with an Amazon Web Services Marketplace product code is detached from an instance, the product code is no
        longer associated with the instance. You can't detach or force detach volumes that are attached to Amazon Web
        Services-managed resources. Attempting to do this results in the UnsupportedOperationException exception. For
        more information, see Detach an Amazon EBS volume in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachVolume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachVolumeRequest | ActionDetachVolumeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def import_volume(
        self,
        body: ActionImportVolumeRequest | ActionImportVolumeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """This API action supports only single-volume VMs. To import multi-volume VMs, use ImportImage instead. To
        import a disk to a snapshot, use ImportSnapshot instead. Creates an import volume task using metadata from the
        specified disk image. For information about the import manifest referenced by this API action, see VM Import
        Manifest. This API action is not supported by the Command Line Interface (CLI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ImportVolume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionImportVolumeRequest | ActionImportVolumeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_volumes_in_recycle_bin(
        self,
        body: ActionListVolumesInRecycleBinRequest | ActionListVolumesInRecycleBinRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists one or more volumes that are currently in the Recycle Bin.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListVolumesInRecycleBin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListVolumesInRecycleBinRequest | ActionListVolumesInRecycleBinRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_volume(
        self,
        body: ActionModifyVolumeRequest | ActionModifyVolumeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """You can modify several parameters of an existing EBS volume, including volume size, volume type, and IOPS
        capacity. If your EBS volume is attached to a current-generation EC2 instance type, you might be able to apply
        these changes without stopping the instance or detaching the volume from it. For more information about
        modifying EBS volumes, see Amazon EBS Elastic Volumes in the Amazon EBS User Guide. When you complete a resize
        operation on your volume, you need to extend the volume's file-system size to take advantage of the new storage
        capacity. For more information, see Extend the file system. For more information, see Monitor the progress of
        volume modifications in the Amazon EBS User Guide. With previous-generation instance types, resizing an EBS
        volume might require detaching and reattaching the volume or stopping and restarting the instance. After you
        initiate a volume modification, you must wait for that modification to reach the completed state before you can
        initiate another modification for the same volume. You can modify a volume up to four times within a rolling
        24-hour period, as long as the volume is in the in-use or available state, and all previous modifications fo

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVolume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyVolumeRequest | ActionModifyVolumeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def restore_volume_from_recycle_bin(
        self,
        body: ActionRestoreVolumeFromRecycleBinRequest | ActionRestoreVolumeFromRecycleBinRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Restores a volume from the Recycle Bin. For more information, see Restore volumes from the Recycle Bin in the
        Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RestoreVolumeFromRecycleBin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRestoreVolumeFromRecycleBinRequest | ActionRestoreVolumeFromRecycleBinRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
