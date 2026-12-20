# Publishing / Phát hành

## English

The skill is distributed from `thongdn-it/taskrudder` under the name `taskrudder`.
For future per-skill versions and tag planning, see [skill versioning](skill-versioning.md).

1. Review naming, rights, P0 evidence and sandbox limitations. Record owner approval and any exceptions.
2. Merge the feature into `develop` after CI passes. Create `release/X.Y.Z` from develop and open a PR into `master`.
3. Merge after CI passes, tag the approved master commit as `vX.Y.Z`, and synchronize master back to develop.
4. Build the archive with `python tools/package_skill.py --output dist/taskrudder.zip`, run the package smoke test and record its SHA-256.
5. Publish a GitHub Release with the notes, archive and checksum. Verify installation from the published tag.

```sh
npx skills add thongdn-it/taskrudder@v0.1.0 --skill taskrudder -a codex
```

Skills directory listings and ranking depend on the service and actual installs. See the [skills.sh FAQ](https://www.skills.sh/docs/faq).

## Tiếng Việt

Skill được phân phối từ `thongdn-it/taskrudder` với tên `taskrudder`.
Xem [phiên bản theo skill](skill-versioning.md) cho phiên bản và tag tương lai.

1. Rà soát tên, quyền, bằng chứng P0 và giới hạn sandbox. Ghi phê duyệt cùng ngoại lệ.
2. Merge feature vào `develop` sau khi CI đạt. Tạo `release/X.Y.Z` từ develop và mở PR vào `master`.
3. Merge khi CI đạt, gắn tag `vX.Y.Z` cho commit master đã duyệt và đồng bộ master về develop.
4. Tạo archive bằng `python tools/package_skill.py --output dist/taskrudder.zip`, chạy smoke test và ghi SHA-256.
5. Tạo GitHub Release cùng ghi chú, archive và checksum. Kiểm tra cài từ tag đã phát hành.

```sh
npx skills add thongdn-it/taskrudder@v0.1.0 --skill taskrudder -a codex
```

Việc liệt kê và xếp hạng phụ thuộc dịch vụ và lượt cài thực tế. Xem [FAQ skills.sh](https://www.skills.sh/docs/faq).
