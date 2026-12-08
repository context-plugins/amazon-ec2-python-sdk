<!-- Generated file — do not edit; regenerated with the SDK. -->

# Instances — operations

Accessor: `client.instances` · Source: `amazon_ec2/apis/instances.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.instances.describe_instance_status

- **Route**: `POST /?Action=DescribeInstanceStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_status(body: ActionDescribeInstanceStatusRequest | ActionDescribeInstanceStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceStatusRequest` | `amazon_ec2/models/action_describe_instance_status_request.py` |
| `ActionDescribeInstanceStatusRequestDict` | `amazon_ec2/models/action_describe_instance_status_request.py` |

### client.instances.describe_instances

- **Route**: `POST /?Action=DescribeInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instances(body: ActionDescribeInstancesRequest | ActionDescribeInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeInstancesRequest` | `amazon_ec2/models/action_describe_instances_request.py` |
| `ActionDescribeInstancesRequestDict` | `amazon_ec2/models/action_describe_instances_request.py` |

### client.instances.import_instance

- **Route**: `POST /?Action=ImportInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_instance(body: ActionImportInstanceRequest | ActionImportInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionImportInstanceRequest` | `amazon_ec2/models/action_import_instance_request.py` |
| `ActionImportInstanceRequestDict` | `amazon_ec2/models/action_import_instance_request.py` |

### client.instances.reboot_instances

- **Route**: `POST /?Action=RebootInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reboot_instances(body: ActionRebootInstancesRequest | ActionRebootInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRebootInstancesRequest` | `amazon_ec2/models/action_reboot_instances_request.py` |
| `ActionRebootInstancesRequestDict` | `amazon_ec2/models/action_reboot_instances_request.py` |

### client.instances.run_instances

- **Route**: `POST /?Action=RunInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def run_instances(body: ActionRunInstancesRequest | ActionRunInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRunInstancesRequest` | `amazon_ec2/models/action_run_instances_request.py` |
| `ActionRunInstancesRequestDict` | `amazon_ec2/models/action_run_instances_request.py` |

### client.instances.start_instances

- **Route**: `POST /?Action=StartInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_instances(body: ActionStartInstancesRequest | ActionStartInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionStartInstancesRequest` | `amazon_ec2/models/action_start_instances_request.py` |
| `ActionStartInstancesRequestDict` | `amazon_ec2/models/action_start_instances_request.py` |

### client.instances.stop_instances

- **Route**: `POST /?Action=StopInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_instances(body: ActionStopInstancesRequest | ActionStopInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionStopInstancesRequest` | `amazon_ec2/models/action_stop_instances_request.py` |
| `ActionStopInstancesRequestDict` | `amazon_ec2/models/action_stop_instances_request.py` |

### client.instances.terminate_instances

- **Route**: `POST /?Action=TerminateInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def terminate_instances(body: ActionTerminateInstancesRequest | ActionTerminateInstancesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionTerminateInstancesRequest` | `amazon_ec2/models/action_terminate_instances_request.py` |
| `ActionTerminateInstancesRequestDict` | `amazon_ec2/models/action_terminate_instances_request.py` |

