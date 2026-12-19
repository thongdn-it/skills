# Acceptance matrix / Bảng đối chiếu nghiệm thu

## English

Each row links a primary implementation and a representative local test or check.
All 48 child tickets await human acceptance. A passing test supports review and
does not close the ticket. The exceptions column identifies evidence still needed
or the scope of the evidence. The commit column identifies changes in the original development history, preserved in the owner’s local backup after repository reinitialization. See [verification](verification.md) for the full
run and [how to verify](how-to-verify.md) for commands.

## Tiếng Việt

Mỗi dòng liên kết mã triển khai chính và một test hoặc phép kiểm tra local tiêu
biểu. Cả 48 ticket con chờ con người nghiệm thu. Test đạt là bằng chứng hỗ trợ
review và không đóng ticket. Cột ghi chú nêu phạm vi hoặc bằng chứng còn thiếu.
Cột commit ghi thay đổi trong lịch sử phát triển gốc, được chủ dự án lưu trong bản sao lưu local sau khi khởi tạo lại repo. Xem [xác minh](verification.md) và [cách kiểm tra](how-to-verify.md).

| Ticket | Implementation / Triển khai | Evidence / Bằng chứng | Commit | Scope or pending / Phạm vi hoặc còn thiếu |
| --- | --- | --- | --- | --- |
| DEV-421 | [SKILL.md](../skills/taskrudder/SKILL.md) | [test_discovery.py](../tests/test_discovery.py) | `78b04c1` | Human review / Review của con người |
| DEV-422 | [domain.py](../skills/taskrudder/scripts/taskrudder_core/domain.py) | [test_domain.py](../tests/test_domain.py) | `557d4be` | Human review / Review của con người |
| DEV-423 | [config.py](../skills/taskrudder/scripts/taskrudder_core/config.py) | [test_config.py](../tests/test_config.py) | `78b04c1` | Human review / Review của con người |
| DEV-424 | [authorization.py](../skills/taskrudder/scripts/taskrudder_core/authorization.py) | [test_authorization.py](../tests/test_authorization.py) | `e02432f` | Human review / Review của con người |
| DEV-425 | [audit.py](../skills/taskrudder/scripts/taskrudder_core/audit.py) | [test_audit.py](../tests/test_audit.py) | `812af01` | Human review / Review của con người |
| DEV-426 | [recovery.py](../skills/taskrudder/scripts/taskrudder_core/recovery.py) | [test_recovery.py](../tests/test_recovery.py) | `e56829c` | Human review / Review của con người |
| DEV-427 | [validation.py](../skills/taskrudder/scripts/taskrudder_core/validation.py) | [test_validation.py](../tests/test_validation.py) | `b02429f` | Human review / Review của con người |
| DEV-428 | [policies.py](../skills/taskrudder/scripts/taskrudder_core/policies.py) | [test_policies.py](../tests/test_policies.py) | `d36a555` | Human review / Review của con người |
| DEV-429 | [portfolio.py](../skills/taskrudder/scripts/taskrudder_core/portfolio.py) | [test_portfolio.py](../tests/test_portfolio.py) | `32ed499` | Human review / Review của con người |
| DEV-430 | [specification.py](../skills/taskrudder/scripts/taskrudder_core/specification.py) | [test_specification.py](../tests/test_specification.py) | `2b74a3e` | Human review / Review của con người |
| DEV-431 | [lifecycle.py](../skills/taskrudder/scripts/taskrudder_core/lifecycle.py) | [test_lifecycle.py](../tests/test_lifecycle.py) | `d0fe4b0` | Human review / Review của con người |
| DEV-432 | [deadlines.py](../skills/taskrudder/scripts/taskrudder_core/deadlines.py) | [test_deadlines.py](../tests/test_deadlines.py) | `62a48fe` | Human review / Review của con người |
| DEV-433 | [scrum.py](../skills/taskrudder/scripts/taskrudder_core/scrum.py) | [test_scrum.py](../tests/test_scrum.py) | `102b139` | Human review / Review của con người |
| DEV-434 | [kanban.py](../skills/taskrudder/scripts/taskrudder_core/kanban.py) | [test_kanban.py](../tests/test_kanban.py) | `7a4c66b` | Human review / Review của con người |
| DEV-435 | [dependencies.py](../skills/taskrudder/scripts/taskrudder_core/dependencies.py) | [test_dependencies.py](../tests/test_dependencies.py) | `5c3432c` | Human review / Review của con người |
| DEV-436 | [delivery_profiles.py](../skills/taskrudder/scripts/taskrudder_core/delivery_profiles.py) | [test_delivery_profiles.py](../tests/test_delivery_profiles.py) | `e58e5ec` | Human review / Review của con người |
| DEV-437 | [registry.py](../skills/taskrudder/scripts/taskrudder_core/registry.py) | [test_registry.py](../tests/test_registry.py) | `290784b` | Human review / Review của con người |
| DEV-438 | [attribution.py](../skills/taskrudder/scripts/taskrudder_core/attribution.py) | [test_attribution.py](../tests/test_attribution.py) | `d81f9fd` | Human review / Review của con người |
| DEV-439 | [dispatch.py](../skills/taskrudder/scripts/taskrudder_core/dispatch.py) | [test_dispatch.py](../tests/test_dispatch.py) | `f3f3b4c` | Human review / Review của con người |
| DEV-440 | [runs.py](../skills/taskrudder/scripts/taskrudder_core/runs.py) | [test_runs.py](../tests/test_runs.py) | `00b3a88` | Human review / Review của con người |
| DEV-441 | [handoffs.py](../skills/taskrudder/scripts/taskrudder_core/handoffs.py) | [test_handoffs.py](../tests/test_handoffs.py) | `24b038a` | Human review / Review của con người |
| DEV-442 | [capacity.py](../skills/taskrudder/scripts/taskrudder_core/capacity.py) | [test_capacity.py](../tests/test_capacity.py) | `8b013a8` | Human review / Review của con người |
| DEV-443 | [safeguards.py](../skills/taskrudder/scripts/taskrudder_core/safeguards.py) | [test_safeguards.py](../tests/test_safeguards.py) | `a21a49a` | Human review / Review của con người |
| DEV-444 | [matching.py](../skills/taskrudder/scripts/taskrudder_core/matching.py) | [test_matching.py](../tests/test_matching.py) | `3656677` | Human review / Review của con người |
| DEV-445 | [quality.py](../skills/taskrudder/scripts/taskrudder_core/quality.py) | [test_quality.py](../tests/test_quality.py) | `9faa542` | Human review / Review của con người |
| DEV-446 | [bugs.py](../skills/taskrudder/scripts/taskrudder_core/bugs.py) | [test_bugs.py](../tests/test_bugs.py) | `6790eee` | Human review / Review của con người |
| DEV-447 | [cohorts.py](../skills/taskrudder/scripts/taskrudder_core/cohorts.py) | [test_cohorts.py](../tests/test_cohorts.py) | `e94f833` | Human review / Review của con người |
| DEV-448 | [quality_metrics.py](../skills/taskrudder/scripts/taskrudder_core/quality_metrics.py) | [test_quality_metrics.py](../tests/test_quality_metrics.py) | `20cb2cb` | Human review / Review của con người |
| DEV-449 | [efficiency.py](../skills/taskrudder/scripts/taskrudder_core/efficiency.py) | [test_efficiency.py](../tests/test_efficiency.py) | `4c3cb32` | Human review / Review của con người |
| DEV-450 | [dora.py](../skills/taskrudder/scripts/taskrudder_core/dora.py) | [test_dora.py](../tests/test_dora.py) | `e0f7222` | Human review / Review của con người |
| DEV-451 | [scorecards.py](../skills/taskrudder/scripts/taskrudder_core/scorecards.py) | [test_scorecards.py](../tests/test_scorecards.py) | `10cfaac` | Human review / Review của con người |
| DEV-452 | [evaluation.py](../skills/taskrudder/scripts/taskrudder_core/evaluation.py) | [test_evaluation.py](../tests/test_evaluation.py) | `21cc943` | Human review / Review của con người |
| DEV-453 | [tracker.py](../skills/taskrudder/scripts/taskrudder_core/tracker.py) | [test_tracker.py](../tests/test_tracker.py) | `2f6a748` | Human review / Review của con người |
| DEV-454 | [jira.py](../skills/taskrudder/scripts/taskrudder_core/jira.py) | [test_jira_read.py](../tests/test_jira_read.py) | `c467efc` | Read-only MCP / MCP chỉ đọc |
| DEV-455 | [jira_write.py](../skills/taskrudder/scripts/taskrudder_core/jira_write.py) | [test_integration_safety.py](../tests/test_integration_safety.py) | `88ffa85` | Live sandbox writes pending / Chờ ghi sandbox thật |
| DEV-456 | [confluence.py](../skills/taskrudder/scripts/taskrudder_core/confluence.py) | [test_confluence.py](../tests/test_confluence.py), [test_integration_safety.py](../tests/test_integration_safety.py) | `d2d5113` | Read-only MCP / MCP chỉ đọc |
| DEV-457 | [reports.py](../skills/taskrudder/scripts/taskrudder_core/reports.py) | [test_reports.py](../tests/test_reports.py) | `fb2db85` | Human review / Review của con người |
| DEV-458 | [calendar.py](../skills/taskrudder/scripts/taskrudder_core/calendar.py) | [test_calendar.py](../tests/test_calendar.py) | `69086aa` | Human review / Review của con người |
| DEV-459 | [exports.py](../skills/taskrudder/scripts/taskrudder_core/exports.py) | [test_exports.py](../tests/test_exports.py) | `c59d970` | Human review / Review của con người |
| DEV-460 | [github_projects.py](../skills/taskrudder/scripts/taskrudder_core/github_projects.py), [local_tracker.py](../skills/taskrudder/scripts/taskrudder_core/local_tracker.py) | [test_extended_trackers.py](../tests/test_extended_trackers.py) | `d2a7809` | Local adapter / Adapter local |
| DEV-461 | [quickstart.md](../skills/taskrudder/references/quickstart.md) | [test_quickstart.py](../tests/test_quickstart.py) | `2fda42c` | Human review / Review của con người |
| DEV-462 | [host-matrix.md](../docs/host-matrix.md) | [eval_codex_discovery.py](../tools/eval_codex_discovery.py) | `8bdfcb9` | Codex sampled / Đã thử mẫu Codex |
| DEV-463 | [security.py](../skills/taskrudder/scripts/taskrudder_core/security.py) | [test_adversarial.py](../tests/test_adversarial.py) | `297cd5a` | Local package scan passed / Quét gói local đạt |
| DEV-464 | [sandbox-pilot.md](../docs/sandbox-pilot.md) | [test_pilot.py](../tests/test_pilot.py) | `91ed967` | Live sandbox pending / Chờ sandbox thật |
| DEV-465 | [ci.yml](../.github/workflows/ci.yml) | [test_package.py](../tests/test_package.py), [test_smoke_package.py](../tests/test_smoke_package.py) | `158d8a7` | Remote CI and owner exceptions / CI từ xa và ngoại lệ của chủ dự án |
| DEV-466 | [naming-review.md](../docs/naming-review.md) | [LICENSE](../LICENSE) | `68d6059` | Owner selected name and MIT notice / Chủ dự án đã chọn tên và bản quyền MIT |
| DEV-467 | [check_release.py](../tools/check_release.py) | [test_release_gate.py](../tests/test_release_gate.py) | `87115d6` | Owner approved release with exceptions / Chủ dự án duyệt phát hành cùng ngoại lệ |
| DEV-468 | [scheduling.py](../skills/taskrudder/scripts/taskrudder_core/scheduling.py) | [test_scheduling.py](../tests/test_scheduling.py) | `59f9db7` | Opt-in proposal / Đề xuất opt-in |
