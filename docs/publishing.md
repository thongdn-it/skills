# Publishing / Phát hành

## English

The skill is distributed from `thongdn-it/taskrudder` under the name `taskrudder`.
For future per-skill versions and tag planning, see [skill versioning](skill-versioning.md).

1. Review naming, rights, P0 evidence and sandbox limitations. Record owner approval and any exceptions.
2. After review and CI, integrate the feature into `develop`. Create `release/<skill>-<version>` and open a PR into the actual release branch (`master` today).
3. Build the candidate archive with `python tools/package_skill.py --output dist/taskrudder.zip`, run the smoke test, and record its SHA-256 and candidate commit. Verify all release gates and owner approval for that candidate.
4. With the applicable approval, merge the release and synchronize release fixes back to `develop`. Verify checks and approval apply to the exact release commit; create the approved `<skill>-v<version>` tag. Never move historical `v0.1.0`.
5. Only after separate publication approval, publish the GitHub Release with notes, archive and checksum. Verify installation from the published tag.

```sh
npx skills add thongdn-it/taskrudder@v0.1.0 --skill taskrudder -a codex
```

Skills directory listings and ranking depend on the service and actual installs. See the [skills.sh FAQ](https://www.skills.sh/docs/faq).

## Tiếng Việt

Skill được phân phối từ `thongdn-it/taskrudder` với tên `taskrudder`.
Xem [phiên bản theo skill](skill-versioning.md) cho phiên bản và tag tương lai.

1. Rà soát tên, quyền, bằng chứng P0 và giới hạn sandbox. Ghi phê duyệt cùng ngoại lệ.
2. Sau review và CI, tích hợp feature vào `develop`. Tạo `release/<skill>-<version>` và mở PR vào nhánh phát hành thực tế (hiện là `master`).
3. Tạo archive ứng viên bằng `python tools/package_skill.py --output dist/taskrudder.zip`, chạy smoke test và ghi SHA-256 cùng commit. Xác minh mọi điều kiện phát hành và phê duyệt cho ứng viên đó.
4. Khi có quyền duyệt phù hợp, merge release và đưa sửa đổi release về `develop`. Xác minh test và phê duyệt áp dụng đúng commit phát hành; tạo tag `<skill>-v<version>` được duyệt. Không di chuyển tag lịch sử `v0.1.0`.
5. Chỉ sau phê duyệt công bố riêng, tạo GitHub Release cùng ghi chú, archive và checksum. Kiểm tra cài từ tag đã phát hành.

```sh
npx skills add thongdn-it/taskrudder@v0.1.0 --skill taskrudder -a codex
```

Việc liệt kê và xếp hạng phụ thuộc dịch vụ và lượt cài thực tế. Xem [FAQ skills.sh](https://www.skills.sh/docs/faq).
