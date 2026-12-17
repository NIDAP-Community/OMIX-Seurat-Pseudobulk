#!/usr/bin/env python3

import hashlib
import re
from pathlib import Path


expected_commit = "8bce112a5fe988564d10de73b3b471b4b9523445"
expected_hash = "93b8568a812d29c7eab2828694601e5696b6f919a7172432ccbf6ed25e027eed"
expected_runtime_digest = (
    "sha256:db759bef24f361f9da8788293252ab57d904646b92981e325db5cbcc8b65a98a"
)
expected_lockfile_hash = (
    "a0af1162d74d10fcf8cda9313e67b9db575d72adc04ed9b9d56f4909d0b08b29"
)
source_record = Path("OMIX_MODULE_SOURCE.md").read_text()

commit_match = re.search(
    r"Canonical source reference:\*\*\s*\[`([0-9a-f]{40})`\]", source_record
)
assert commit_match, "Canonical source reference is missing"
assert commit_match.group(1) == expected_commit

managed_files = sorted(
    path.relative_to("code/functions").as_posix()
    for path in Path("code/functions").rglob("*")
    if path.is_file()
)
assert managed_files == ["Seurat_Pseudobulk.R"], managed_files

managed_path = Path("code/functions/Seurat_Pseudobulk.R")
observed_hash = hashlib.sha256(managed_path.read_bytes()).hexdigest()
assert observed_hash == expected_hash, observed_hash
assert source_record.count(f"`{expected_hash}`") >= 1
assert "`R/Seurat_Pseudobulk.R`" in source_record
assert "`code/functions/Seurat_Pseudobulk.R`" in source_record
assert ".syncweaver-lock.json` **Pending** generation by Syncweaver" in source_record
assert "ghcr.io/nidap-community/omix-r-seurat-conversion:r4.4.3-v4" in source_record
assert expected_runtime_digest in source_record
assert "codeocean/omix-r-seurat-conversion:r4.4.3-v4" in source_record
assert "OmixSeurat 0.5.0" in source_record
assert "4c9227596b577d7714c6f813cf81ce6b8e6a5504" in source_record
assert "https://github.com/NIDAP-Community/OMIX/actions/runs/50161965230" in source_record
assert expected_runtime_digest in Path("README.md").read_text()
workflow = Path(".github/workflows/adapter-checks.yml").read_text()
assert "ref: " + expected_commit in workflow
assert "ghcr.io/nidap-community/omix-r-seurat-conversion@" + expected_runtime_digest in workflow
assert f"`{expected_lockfile_hash}`" in source_record
assert "actions/runs/50156395360" in source_record
assert "actions/runs/50161959537" in source_record
assert "Code Ocean environment identity" in source_record
assert "capsule runs remain **Pending**" in source_record

print("OMIX Seurat Pseudobulk managed-source provenance passed")
