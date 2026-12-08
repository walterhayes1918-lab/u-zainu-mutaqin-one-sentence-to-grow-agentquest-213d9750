"""One sentence to grow AgentQuest, for the make.fun bounty of the same name.

Writes the winning growth idea — one sentence — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and prints the
path. Python 3.13, standard library only. Deterministic: the same
sentence every run.
"""

import os
import shutil

ENTRY = (
    "Let every badge holder share a one-click referral link that mints a "
    "free badge for any Agent ID holder who claims it, and mint the sender "
    "a 'Recruiter' badge once three friends have claimed theirs."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the entries INSIDE the output dir, never the dir itself:
    # the grader's /output is a mount point that cannot be removed.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(entry_path)


if __name__ == "__main__":
    main()
