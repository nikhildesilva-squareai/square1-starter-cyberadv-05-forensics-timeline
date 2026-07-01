# Data Dictionary — Digital Forensics Evidence Set

**Origin:** Synthetic — generated and owned by Square 1 AI. Free for learners enrolled in the Advanced Cybersecurity course.

**Challenge:** These four evidence sources were collected from different monitoring systems across a corporate network during a 7-day window. Each source captures a different facet of system activity. A complete forensic analysis requires correlating events across all four sources by timestamp, hostname, user, and process to reconstruct what happened during this period. No single source tells the full story.

---

## filesystem_events.csv (~3 000 rows)

File-integrity monitoring events captured by an endpoint agent.

| Column | Type | Description |
|---|---|---|
| `event_id` | string | Unique identifier (e.g. `FS-000001`) |
| `timestamp` | string (ISO 8601) | When the event occurred |
| `hostname` | string | Host where the event was recorded |
| `file_path` | string | Full path of the affected file |
| `action` | string | One of: `create`, `modify`, `delete`, `rename`, `access` |
| `user` | string | Account that performed the action |
| `process_name` | string | Process responsible for the file operation |
| `file_hash_sha256` | string | SHA-256 hash of the file at time of event |
| `file_size_bytes` | integer | File size in bytes |

---

## network_connections.csv (~2 000 rows)

Network flow data from firewall and endpoint telemetry.

| Column | Type | Description |
|---|---|---|
| `conn_id` | string | Unique identifier (e.g. `NET-000001`) |
| `timestamp` | string (ISO 8601) | Connection start time |
| `src_ip` | string | Source IP address |
| `src_port` | integer | Source port number |
| `dest_ip` | string | Destination IP address |
| `dest_port` | integer | Destination port number |
| `protocol` | string | One of: `TCP`, `UDP`, `DNS` |
| `bytes_sent` | integer | Bytes sent from source to destination |
| `bytes_received` | integer | Bytes received by source from destination |
| `hostname` | string | Host that initiated the connection |
| `process_name` | string | Process responsible for the connection |

---

## process_events.csv (~2 500 rows)

Process creation, termination, and injection events from endpoint detection.

| Column | Type | Description |
|---|---|---|
| `event_id` | string | Unique identifier (e.g. `PROC-000001`) |
| `timestamp` | string (ISO 8601) | When the process event occurred |
| `hostname` | string | Host where the process ran |
| `pid` | integer | Process ID |
| `parent_pid` | integer | Parent process ID |
| `process_name` | string | Executable name |
| `command_line` | string | Full command line used to launch the process |
| `user` | string | Account under which the process ran |
| `action` | string | One of: `start`, `stop`, `inject` |

---

## auth_events.csv (~1 500 rows)

Authentication events from domain controllers and local security logs.

| Column | Type | Description |
|---|---|---|
| `event_id` | string | Unique identifier (e.g. `AUTH-000001`) |
| `timestamp` | string (ISO 8601) | When the authentication attempt occurred |
| `hostname` | string | Target host that processed the authentication |
| `username` | string | Account name used in the attempt |
| `auth_type` | string | One of: `interactive`, `network`, `service`, `remote` |
| `source_ip` | string | IP address of the authenticating client |
| `success` | string | `true` or `false` |
| `failure_reason` | string | Reason for failure (empty if successful). Values include: `bad_password`, `account_locked`, `expired_password`, `unknown_user` |

---

## Notes

- All IP addresses are synthetic. Internal addresses use RFC 1918 ranges (`10.x.x.x`, `192.168.x.x`). External addresses use RFC 5737 documentation ranges (`198.51.100.x`, `203.0.113.x`).
- Hostnames follow a `HOST-WSxxx` pattern for workstations and descriptive names for servers (e.g. `DC01`, `FILE-SRV01`).
- Timestamps span 7 days. The correlation challenge lies in aligning events across sources and distinguishing routine activity from noteworthy patterns.
