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
from ..server.server import Server


class Amis:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AmisWithRawResponse(client, server, auth)

    def create_image(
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
        return unwrap(self._with_raw_response.create_image(body, request_options=request_options))

    def deregister_image(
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
        return unwrap(self._with_raw_response.deregister_image(body, request_options=request_options))

    def describe_images(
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
        return unwrap(self._with_raw_response.describe_images(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AmisWithRawResponse:
        return self._with_raw_response


class AsyncAmis:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAmisWithRawResponse(client, server, auth)

    async def create_image(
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
        return unwrap(await self._with_raw_response.create_image(body, request_options=request_options))

    async def deregister_image(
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
        return unwrap(await self._with_raw_response.deregister_image(body, request_options=request_options))

    async def describe_images(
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
        return unwrap(await self._with_raw_response.describe_images(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAmisWithRawResponse:
        return self._with_raw_response


class AmisWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_image(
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

    def deregister_image(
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

    def describe_images(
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


class AsyncAmisWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_image(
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

    async def deregister_image(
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

    async def describe_images(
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
