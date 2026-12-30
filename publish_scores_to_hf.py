# SPDX-License-Identifier: MIT
"""Atomically update EryriLabs/EryriLabs-Dewis-0.6B on Hugging Face with BarnBench-CY & JevBench scores."""

from __future__ import annotations

from pathlib import Path
from huggingface_hub import CommitOperationAdd, HfApi

BARNBENCH = Path(__file__).resolve().parent
DEWIS_EVAL = BARNBENCH.parent / "eryrilabs-dewis-eval"
REPO_ID = "EryriLabs/EryriLabs-Dewis-0.6B"


def main() -> None:
    api = HfApi()
    pre_info = api.repo_info(repo_id=REPO_ID, repo_type="model")
    was_private = bool(getattr(pre_info, "private", False))
    print(f"[hf-update] Target: {REPO_ID} (private={was_private})", flush=True)

    ops = [
        CommitOperationAdd(
            path_in_repo="README.md",
            path_or_fileobj=str(DEWIS_EVAL / "HF_MODEL_CARD_README.md"),
        ),
        CommitOperationAdd(
            path_in_repo="eval_reports/barnbench_cy_jevbench_scorecard.json",
            path_or_fileobj=str(BARNBENCH / "results" / "v1.0" / "dewis_0.6b_scorecard.json"),
        ),
        CommitOperationAdd(
            path_in_repo="benchmarks/barnbench_cy/original_cy.jsonl",
            path_or_fileobj=str(BARNBENCH / "datasets" / "public" / "original_cy.jsonl"),
        ),
        CommitOperationAdd(
            path_in_repo="benchmarks/barnbench_cy/easy_cy.jsonl",
            path_or_fileobj=str(BARNBENCH / "datasets" / "public" / "easy_cy.jsonl"),
        ),
        CommitOperationAdd(
            path_in_repo="benchmarks/barnbench_cy/manifest_barnbench_cy.json",
            path_or_fileobj=str(BARNBENCH / "datasets" / "manifest_barnbench_cy.json"),
        ),
        CommitOperationAdd(
            path_in_repo="benchmarks/barnbench_cy/serve_dewis_systemone.py",
            path_or_fileobj=str(BARNBENCH / "serve_dewis_systemone.py"),
        ),
    ]

    commit = api.create_commit(
        repo_id=REPO_ID,
        repo_type="model",
        operations=ops,
        commit_message=(
            "Add BarnBench-CY & JevBench scores to Model Card "
            "(Easy CY 97.92%, Pooled CY 72.50%/ECE 0.0919, Pooled EN 83.33%/ECE 0.0538) "
            "and /v1/systemone server"
        ),
    )
    print(f"[hf-update] SUCCESS -> {commit.commit_url}", flush=True)

    post_info = api.repo_info(repo_id=REPO_ID, repo_type="model")
    assert bool(getattr(post_info, "private", False)) == was_private, "Repo visibility changed unexpectedly!"
    files = set(api.list_repo_files(repo_id=REPO_ID, repo_type="model"))
    for op in ops:
        assert op.path_in_repo in files, f"Missing expected uploaded file: {op.path_in_repo}"
    print(f"[hf-update] Verified private={post_info.private} and all {len(ops)} files present.", flush=True)


if __name__ == "__main__":
    main()
