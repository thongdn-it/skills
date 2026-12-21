# Social copy — drafts for review

Not published. The repository rename, Ads Audit public release and full host tests are
pending. The local candidate contains a new Ads Audit implementation whose
parity with the private original is unverified. URLs below point to the existing TaskRudder repository. Before posting,
verify the final install source, commands, images and claims; obtain separate
publication approval and follow each community's current rules.

## Facebook — tiếng Việt

Mình đang tổ chức các hướng dẫn làm việc với AI agent thành từng skill. TaskRudder
là skill hiện có, dành cho lập kế hoạch, bàn giao và báo cáo dựa trên bằng chứng.

Bạn có thể xem mã nguồn, chọn skill để cài và thử bằng dữ liệu mẫu. Việc cài skill
không tự cấp quyền Jira hay Confluence; kết quả vẫn cần người xem lại.

Mã nguồn và cách cài: https://github.com/thongdn-it/taskrudder

## LinkedIn — English

I'm organizing reusable agent guidance as individual skills. TaskRudder is the
current skill in the repository: it helps structure planning, handoffs and reporting
around evidence and scoped permissions.

The repository includes an offline synthetic example. Access to Jira or Confluence
still depends on the host's connector and your permissions. I would welcome
feedback on where the instructions or installation could be clearer.

Source and installation: https://github.com/thongdn-it/taskrudder

## X — English

TaskRudder is an agent skill for planning, handoffs and evidence-based reporting.
The repo includes a synthetic offline example; tracker access still needs a host
connector and permission. Source and install: https://github.com/thongdn-it/taskrudder

## Reddit — English

**Title:** Sharing TaskRudder: an agent skill for planning and handoffs

I have been working on a portable skill that gives an agent a workflow for planning,
reporting and handoffs. It separates a draft from an authorized tracker action and
includes a small offline example using synthetic records.

I'm interested in feedback on the instructions, particularly where the evidence or
permission boundaries are unclear. The repository and installation instructions
are at https://github.com/thongdn-it/taskrudder. I maintain the project; please
check the community's self-promotion rules before this draft is posted.

## Dev.to — English

**Title:** A small agent skill for evidence-aware project work

Project updates often combine facts from several sources. An agent can help draft
an update, but it should be clear which facts it has seen and whether it has
permission to change anything.

TaskRudder packages guidance for planning, handoffs and reporting as an agent skill.
The repository also contains an offline example with synthetic records. For real
Jira or Confluence work, the host must provide a connector and suitable access;
installing the skill alone does not create those permissions.

Read the source and install instructions: https://github.com/thongdn-it/taskrudder

**Optional author support line, subject to platform rules:** If the project is
useful to you, you can [buy me a coffee](https://buymeacoffee.com/thongdn.it).

## Candidate links for release review

The intended repository is https://github.com/thongdn-it/skills. It is not
available yet. After the rename and approved release, verify the following
command in a clean project before replacing the existing links in these drafts.

```sh
npx skills@1.11.0 add thongdn-it/skills --skill taskrudder -a codex -p --no-config --no-telemetry
```

The local Ads Audit candidate has not been compared with the private original.
Do not advertise it as an approved release until its scope and distribution
have been reviewed.
