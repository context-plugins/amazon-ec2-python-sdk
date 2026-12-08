<!-- Generated file — do not edit; regenerated with the SDK. -->

# FlowLogApi — operations

Accessor: `client.flow_log_api` · Source: `amazon_ec2/apis/flow_log_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.flow_log_api.create_flow_logs

- **Route**: `POST /?Action=CreateFlowLogs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_flow_logs(body: ActionCreateFlowLogsRequest | ActionCreateFlowLogsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateFlowLogsRequest` | `amazon_ec2/models/action_create_flow_logs_request.py` |
| `ActionCreateFlowLogsRequestDict` | `amazon_ec2/models/action_create_flow_logs_request.py` |

### client.flow_log_api.delete_flow_logs

- **Route**: `POST /?Action=DeleteFlowLogs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_flow_logs(body: ActionDeleteFlowLogsRequest | ActionDeleteFlowLogsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteFlowLogsRequest` | `amazon_ec2/models/action_delete_flow_logs_request.py` |
| `ActionDeleteFlowLogsRequestDict` | `amazon_ec2/models/action_delete_flow_logs_request.py` |

### client.flow_log_api.describe_flow_logs

- **Route**: `POST /?Action=DescribeFlowLogs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_flow_logs(body: ActionDescribeFlowLogsRequest | ActionDescribeFlowLogsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeFlowLogsRequest` | `amazon_ec2/models/action_describe_flow_logs_request.py` |
| `ActionDescribeFlowLogsRequestDict` | `amazon_ec2/models/action_describe_flow_logs_request.py` |

