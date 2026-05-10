import os

from huggingface_hub import snapshot_download


REPO_ID = os.getenv("HF_CHECKPOINT_REPO", "KajuPeanuts/authentilens-checkpoints")
LOCAL_DIR = os.getenv("CHECKPOINT_ROOT", "Archive 2")


def main() -> None:
    print(f"Downloading checkpoints from {REPO_ID} to {LOCAL_DIR}...")
    snapshot_download(
        repo_id=REPO_ID,
        repo_type="model",
        local_dir=LOCAL_DIR,
        ignore_patterns=["__MACOSX/*", "*.DS_Store"],
    )
    print("Done.")


if __name__ == "__main__":
    main()
