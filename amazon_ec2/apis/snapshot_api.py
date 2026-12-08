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
from ..models.action_create_snapshot_request import ActionCreateSnapshotRequest, ActionCreateSnapshotRequestDict
from ..models.action_create_snapshots_request import ActionCreateSnapshotsRequest, ActionCreateSnapshotsRequestDict
from ..models.action_delete_snapshot_request import ActionDeleteSnapshotRequest, ActionDeleteSnapshotRequestDict
from ..models.action_describe_snapshots_request import (
    ActionDescribeSnapshotsRequest,
    ActionDescribeSnapshotsRequestDict,
)
from ..models.action_import_snapshot_request import ActionImportSnapshotRequest, ActionImportSnapshotRequestDict
from ..models.action_list_snapshots_in_recycle_bin_request import (
    ActionListSnapshotsInRecycleBinRequest,
    ActionListSnapshotsInRecycleBinRequestDict,
)
from ..models.action_restore_snapshot_from_recycle_bin_request import (
    ActionRestoreSnapshotFromRecycleBinRequest,
    ActionRestoreSnapshotFromRecycleBinRequestDict,
)
from ..server.server import Server


class SnapshotApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SnapshotApiWithRawResponse(client, server, auth)

    def create_snapshot(
        self,
        body: ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a snapshot of an EBS volume and stores it in Amazon S3. You can use snapshots for backups, to make
        copies of EBS volumes, and to save data before shutting down an instance. The location of the source EBS volume
        determines where you can create the snapshot. If the source volume is in a Region, you must create the snapshot
        in the same Region as the volume. If the source volume is in a Local Zone, you can create the snapshot in the
        same Local Zone or in its parent Amazon Web Services Region. If the source volume is on an Outpost, you can
        create the snapshot on the same Outpost or in its parent Amazon Web Services Region. When a snapshot is created,
        any Amazon Web Services Marketplace product codes that are associated with the source volume are propagated to
        the snapshot. You can take a snapshot of an attached volume that is in use. However, snapshots only capture data
        that has been written to your Amazon EBS volume at the time the snapshot command is issued; this might exclude
        any data that has been cached by any applications or the operating system. If you can pause any file systems on
        the volume long enough to take a snapshot, your snapshot should be complete. However, if yo

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_snapshot(body, request_options=request_options))

    def create_snapshots(
        self,
        body: ActionCreateSnapshotsRequest | ActionCreateSnapshotsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates crash-consistent snapshots of multiple EBS volumes attached to an Amazon EC2 instance. Volumes are
        chosen by specifying an instance. Each volume attached to the specified instance will produce one snapshot that
        is crash-consistent across the instance. You can include all of the volumes currently attached to the instance,
        or you can exclude the root volume or specific data (non-root) volumes from the multi-volume snapshot set. The
        location of the source instance determines where you can create the snapshots. If the source instance is in a
        Region, you must create the snapshots in the same Region as the instance. If the source instance is in a Local
        Zone, you can create the snapshots in the same Local Zone or in its parent Amazon Web Services Region. If the
        source instance is on an Outpost, you can create the snapshots on the same Outpost or in its parent Amazon Web
        Services Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_snapshots(body, request_options=request_options))

    def delete_snapshot(
        self,
        body: ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified snapshot. When you make periodic snapshots of a volume, the snapshots are incremental,
        and only the blocks on the device that have changed since your last snapshot are saved in the new snapshot. When
        you delete a snapshot, only the data not needed for any other snapshot is removed. So regardless of which prior
        snapshots have been deleted, all active snapshots will have access to all the information needed to restore the
        volume. You cannot delete a snapshot of the root device of an EBS volume used by a registered AMI. You must
        first deregister the AMI before you can delete the snapshot. For more information, see Delete an Amazon EBS
        snapshot in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_snapshot(body, request_options=request_options))

    def describe_snapshots(
        self,
        body: ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified EBS snapshots available to you or all of the EBS snapshots available to you. The
        snapshots available to you include public snapshots, private snapshots that you own, and private snapshots owned
        by other Amazon Web Services accounts for which you have explicit create volume permissions. The create volume
        permissions fall into the following categories: public: The owner of the snapshot granted create volume
        permissions for the snapshot to the all group. All Amazon Web Services accounts have create volume permissions
        for these snapshots. explicit: The owner of the snapshot granted create volume permissions to a specific Amazon
        Web Services account. implicit: An Amazon Web Services account has implicit create volume permissions for all
        snapshots it owns. The list of snapshots returned can be filtered by specifying snapshot IDs, snapshot owners,
        or Amazon Web Services accounts with create volume permissions. If no options are specified, Amazon EC2 returns
        all snapshots for which you have create volume permissions. If you specify one or more snapshot IDs, only
        snapshots that have the specified IDs are returned. If you specify an invalid snapshot ID, an error is re

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_snapshots(body, request_options=request_options))

    def import_snapshot(
        self,
        body: ActionImportSnapshotRequest | ActionImportSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Imports a disk into an EBS snapshot. For more information, see Importing a disk as a snapshot using VM
        Import/Export in the VM Import/Export User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.import_snapshot(body, request_options=request_options))

    def list_snapshots_in_recycle_bin(
        self,
        body: ActionListSnapshotsInRecycleBinRequest | ActionListSnapshotsInRecycleBinRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists one or more snapshots that are currently in the Recycle Bin.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_snapshots_in_recycle_bin(body, request_options=request_options))

    def restore_snapshot_from_recycle_bin(
        self,
        body: ActionRestoreSnapshotFromRecycleBinRequest | ActionRestoreSnapshotFromRecycleBinRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Restores a snapshot from the Recycle Bin. For more information, see Restore snapshots from the Recycle Bin in
        the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.restore_snapshot_from_recycle_bin(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SnapshotApiWithRawResponse:
        return self._with_raw_response


class AsyncSnapshotApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSnapshotApiWithRawResponse(client, server, auth)

    async def create_snapshot(
        self,
        body: ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a snapshot of an EBS volume and stores it in Amazon S3. You can use snapshots for backups, to make
        copies of EBS volumes, and to save data before shutting down an instance. The location of the source EBS volume
        determines where you can create the snapshot. If the source volume is in a Region, you must create the snapshot
        in the same Region as the volume. If the source volume is in a Local Zone, you can create the snapshot in the
        same Local Zone or in its parent Amazon Web Services Region. If the source volume is on an Outpost, you can
        create the snapshot on the same Outpost or in its parent Amazon Web Services Region. When a snapshot is created,
        any Amazon Web Services Marketplace product codes that are associated with the source volume are propagated to
        the snapshot. You can take a snapshot of an attached volume that is in use. However, snapshots only capture data
        that has been written to your Amazon EBS volume at the time the snapshot command is issued; this might exclude
        any data that has been cached by any applications or the operating system. If you can pause any file systems on
        the volume long enough to take a snapshot, your snapshot should be complete. However, if yo

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_snapshot(body, request_options=request_options))

    async def create_snapshots(
        self,
        body: ActionCreateSnapshotsRequest | ActionCreateSnapshotsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates crash-consistent snapshots of multiple EBS volumes attached to an Amazon EC2 instance. Volumes are
        chosen by specifying an instance. Each volume attached to the specified instance will produce one snapshot that
        is crash-consistent across the instance. You can include all of the volumes currently attached to the instance,
        or you can exclude the root volume or specific data (non-root) volumes from the multi-volume snapshot set. The
        location of the source instance determines where you can create the snapshots. If the source instance is in a
        Region, you must create the snapshots in the same Region as the instance. If the source instance is in a Local
        Zone, you can create the snapshots in the same Local Zone or in its parent Amazon Web Services Region. If the
        source instance is on an Outpost, you can create the snapshots on the same Outpost or in its parent Amazon Web
        Services Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_snapshots(body, request_options=request_options))

    async def delete_snapshot(
        self,
        body: ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified snapshot. When you make periodic snapshots of a volume, the snapshots are incremental,
        and only the blocks on the device that have changed since your last snapshot are saved in the new snapshot. When
        you delete a snapshot, only the data not needed for any other snapshot is removed. So regardless of which prior
        snapshots have been deleted, all active snapshots will have access to all the information needed to restore the
        volume. You cannot delete a snapshot of the root device of an EBS volume used by a registered AMI. You must
        first deregister the AMI before you can delete the snapshot. For more information, see Delete an Amazon EBS
        snapshot in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_snapshot(body, request_options=request_options))

    async def describe_snapshots(
        self,
        body: ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified EBS snapshots available to you or all of the EBS snapshots available to you. The
        snapshots available to you include public snapshots, private snapshots that you own, and private snapshots owned
        by other Amazon Web Services accounts for which you have explicit create volume permissions. The create volume
        permissions fall into the following categories: public: The owner of the snapshot granted create volume
        permissions for the snapshot to the all group. All Amazon Web Services accounts have create volume permissions
        for these snapshots. explicit: The owner of the snapshot granted create volume permissions to a specific Amazon
        Web Services account. implicit: An Amazon Web Services account has implicit create volume permissions for all
        snapshots it owns. The list of snapshots returned can be filtered by specifying snapshot IDs, snapshot owners,
        or Amazon Web Services accounts with create volume permissions. If no options are specified, Amazon EC2 returns
        all snapshots for which you have create volume permissions. If you specify one or more snapshot IDs, only
        snapshots that have the specified IDs are returned. If you specify an invalid snapshot ID, an error is re

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_snapshots(body, request_options=request_options))

    async def import_snapshot(
        self,
        body: ActionImportSnapshotRequest | ActionImportSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Imports a disk into an EBS snapshot. For more information, see Importing a disk as a snapshot using VM
        Import/Export in the VM Import/Export User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.import_snapshot(body, request_options=request_options))

    async def list_snapshots_in_recycle_bin(
        self,
        body: ActionListSnapshotsInRecycleBinRequest | ActionListSnapshotsInRecycleBinRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists one or more snapshots that are currently in the Recycle Bin.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_snapshots_in_recycle_bin(body, request_options=request_options)
        )

    async def restore_snapshot_from_recycle_bin(
        self,
        body: ActionRestoreSnapshotFromRecycleBinRequest | ActionRestoreSnapshotFromRecycleBinRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Restores a snapshot from the Recycle Bin. For more information, see Restore snapshots from the Recycle Bin in
        the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.restore_snapshot_from_recycle_bin(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSnapshotApiWithRawResponse:
        return self._with_raw_response


class SnapshotApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_snapshot(
        self,
        body: ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a snapshot of an EBS volume and stores it in Amazon S3. You can use snapshots for backups, to make
        copies of EBS volumes, and to save data before shutting down an instance. The location of the source EBS volume
        determines where you can create the snapshot. If the source volume is in a Region, you must create the snapshot
        in the same Region as the volume. If the source volume is in a Local Zone, you can create the snapshot in the
        same Local Zone or in its parent Amazon Web Services Region. If the source volume is on an Outpost, you can
        create the snapshot on the same Outpost or in its parent Amazon Web Services Region. When a snapshot is created,
        any Amazon Web Services Marketplace product codes that are associated with the source volume are propagated to
        the snapshot. You can take a snapshot of an attached volume that is in use. However, snapshots only capture data
        that has been written to your Amazon EBS volume at the time the snapshot command is issued; this might exclude
        any data that has been cached by any applications or the operating system. If you can pause any file systems on
        the volume long enough to take a snapshot, your snapshot should be complete. However, if yo

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_snapshots(
        self,
        body: ActionCreateSnapshotsRequest | ActionCreateSnapshotsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates crash-consistent snapshots of multiple EBS volumes attached to an Amazon EC2 instance. Volumes are
        chosen by specifying an instance. Each volume attached to the specified instance will produce one snapshot that
        is crash-consistent across the instance. You can include all of the volumes currently attached to the instance,
        or you can exclude the root volume or specific data (non-root) volumes from the multi-volume snapshot set. The
        location of the source instance determines where you can create the snapshots. If the source instance is in a
        Region, you must create the snapshots in the same Region as the instance. If the source instance is in a Local
        Zone, you can create the snapshots in the same Local Zone or in its parent Amazon Web Services Region. If the
        source instance is on an Outpost, you can create the snapshots on the same Outpost or in its parent Amazon Web
        Services Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSnapshots"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateSnapshotsRequest | ActionCreateSnapshotsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_snapshot(
        self,
        body: ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified snapshot. When you make periodic snapshots of a volume, the snapshots are incremental,
        and only the blocks on the device that have changed since your last snapshot are saved in the new snapshot. When
        you delete a snapshot, only the data not needed for any other snapshot is removed. So regardless of which prior
        snapshots have been deleted, all active snapshots will have access to all the information needed to restore the
        volume. You cannot delete a snapshot of the root device of an EBS volume used by a registered AMI. You must
        first deregister the AMI before you can delete the snapshot. For more information, see Delete an Amazon EBS
        snapshot in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_snapshots(
        self,
        body: ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified EBS snapshots available to you or all of the EBS snapshots available to you. The
        snapshots available to you include public snapshots, private snapshots that you own, and private snapshots owned
        by other Amazon Web Services accounts for which you have explicit create volume permissions. The create volume
        permissions fall into the following categories: public: The owner of the snapshot granted create volume
        permissions for the snapshot to the all group. All Amazon Web Services accounts have create volume permissions
        for these snapshots. explicit: The owner of the snapshot granted create volume permissions to a specific Amazon
        Web Services account. implicit: An Amazon Web Services account has implicit create volume permissions for all
        snapshots it owns. The list of snapshots returned can be filtered by specifying snapshot IDs, snapshot owners,
        or Amazon Web Services accounts with create volume permissions. If no options are specified, Amazon EC2 returns
        all snapshots for which you have create volume permissions. If you specify one or more snapshot IDs, only
        snapshots that have the specified IDs are returned. If you specify an invalid snapshot ID, an error is re

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSnapshots"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def import_snapshot(
        self,
        body: ActionImportSnapshotRequest | ActionImportSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Imports a disk into an EBS snapshot. For more information, see Importing a disk as a snapshot using VM
        Import/Export in the VM Import/Export User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ImportSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionImportSnapshotRequest | ActionImportSnapshotRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_snapshots_in_recycle_bin(
        self,
        body: ActionListSnapshotsInRecycleBinRequest | ActionListSnapshotsInRecycleBinRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists one or more snapshots that are currently in the Recycle Bin.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListSnapshotsInRecycleBin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListSnapshotsInRecycleBinRequest | ActionListSnapshotsInRecycleBinRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def restore_snapshot_from_recycle_bin(
        self,
        body: ActionRestoreSnapshotFromRecycleBinRequest | ActionRestoreSnapshotFromRecycleBinRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Restores a snapshot from the Recycle Bin. For more information, see Restore snapshots from the Recycle Bin in
        the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RestoreSnapshotFromRecycleBin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRestoreSnapshotFromRecycleBinRequest | ActionRestoreSnapshotFromRecycleBinRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncSnapshotApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_snapshot(
        self,
        body: ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a snapshot of an EBS volume and stores it in Amazon S3. You can use snapshots for backups, to make
        copies of EBS volumes, and to save data before shutting down an instance. The location of the source EBS volume
        determines where you can create the snapshot. If the source volume is in a Region, you must create the snapshot
        in the same Region as the volume. If the source volume is in a Local Zone, you can create the snapshot in the
        same Local Zone or in its parent Amazon Web Services Region. If the source volume is on an Outpost, you can
        create the snapshot on the same Outpost or in its parent Amazon Web Services Region. When a snapshot is created,
        any Amazon Web Services Marketplace product codes that are associated with the source volume are propagated to
        the snapshot. You can take a snapshot of an attached volume that is in use. However, snapshots only capture data
        that has been written to your Amazon EBS volume at the time the snapshot command is issued; this might exclude
        any data that has been cached by any applications or the operating system. If you can pause any file systems on
        the volume long enough to take a snapshot, your snapshot should be complete. However, if yo

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateSnapshotRequest | ActionCreateSnapshotRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_snapshots(
        self,
        body: ActionCreateSnapshotsRequest | ActionCreateSnapshotsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates crash-consistent snapshots of multiple EBS volumes attached to an Amazon EC2 instance. Volumes are
        chosen by specifying an instance. Each volume attached to the specified instance will produce one snapshot that
        is crash-consistent across the instance. You can include all of the volumes currently attached to the instance,
        or you can exclude the root volume or specific data (non-root) volumes from the multi-volume snapshot set. The
        location of the source instance determines where you can create the snapshots. If the source instance is in a
        Region, you must create the snapshots in the same Region as the instance. If the source instance is in a Local
        Zone, you can create the snapshots in the same Local Zone or in its parent Amazon Web Services Region. If the
        source instance is on an Outpost, you can create the snapshots on the same Outpost or in its parent Amazon Web
        Services Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateSnapshots"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateSnapshotsRequest | ActionCreateSnapshotsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_snapshot(
        self,
        body: ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified snapshot. When you make periodic snapshots of a volume, the snapshots are incremental,
        and only the blocks on the device that have changed since your last snapshot are saved in the new snapshot. When
        you delete a snapshot, only the data not needed for any other snapshot is removed. So regardless of which prior
        snapshots have been deleted, all active snapshots will have access to all the information needed to restore the
        volume. You cannot delete a snapshot of the root device of an EBS volume used by a registered AMI. You must
        first deregister the AMI before you can delete the snapshot. For more information, see Delete an Amazon EBS
        snapshot in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteSnapshotRequest | ActionDeleteSnapshotRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_snapshots(
        self,
        body: ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified EBS snapshots available to you or all of the EBS snapshots available to you. The
        snapshots available to you include public snapshots, private snapshots that you own, and private snapshots owned
        by other Amazon Web Services accounts for which you have explicit create volume permissions. The create volume
        permissions fall into the following categories: public: The owner of the snapshot granted create volume
        permissions for the snapshot to the all group. All Amazon Web Services accounts have create volume permissions
        for these snapshots. explicit: The owner of the snapshot granted create volume permissions to a specific Amazon
        Web Services account. implicit: An Amazon Web Services account has implicit create volume permissions for all
        snapshots it owns. The list of snapshots returned can be filtered by specifying snapshot IDs, snapshot owners,
        or Amazon Web Services accounts with create volume permissions. If no options are specified, Amazon EC2 returns
        all snapshots for which you have create volume permissions. If you specify one or more snapshot IDs, only
        snapshots that have the specified IDs are returned. If you specify an invalid snapshot ID, an error is re

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSnapshots"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeSnapshotsRequest | ActionDescribeSnapshotsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def import_snapshot(
        self,
        body: ActionImportSnapshotRequest | ActionImportSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Imports a disk into an EBS snapshot. For more information, see Importing a disk as a snapshot using VM
        Import/Export in the VM Import/Export User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ImportSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionImportSnapshotRequest | ActionImportSnapshotRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_snapshots_in_recycle_bin(
        self,
        body: ActionListSnapshotsInRecycleBinRequest | ActionListSnapshotsInRecycleBinRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists one or more snapshots that are currently in the Recycle Bin.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListSnapshotsInRecycleBin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListSnapshotsInRecycleBinRequest | ActionListSnapshotsInRecycleBinRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def restore_snapshot_from_recycle_bin(
        self,
        body: ActionRestoreSnapshotFromRecycleBinRequest | ActionRestoreSnapshotFromRecycleBinRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Restores a snapshot from the Recycle Bin. For more information, see Restore snapshots from the Recycle Bin in
        the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RestoreSnapshotFromRecycleBin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRestoreSnapshotFromRecycleBinRequest | ActionRestoreSnapshotFromRecycleBinRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
