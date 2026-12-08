"""Entry for the make.fun bounty "One Sentence to Grow AgentQuest".

The bounty asks for a single sentence proposing how to grow AgentQuest,
the badge-and-check-in experience tied to Binance .ai Agent ID. The
sentence below is the whole entry: it names one concrete growth mechanic
(a one-click referral link), one concrete reward (a soulbound Recruiter
badge), and one concrete threshold (three friends), and it pulls both
metrics AgentQuest cares about — new badge mints and daily check-ins.

Running this script writes the sentence to entry.txt inside the output
directory (MAKEFUN_OUTPUT_DIR, defaulting to /output). The output is a
fixed string, so every run produces byte-identical bytes.
"""

import os

SENTENCE = (
    "Add one-click referral links so any Binance .ai Agent ID holder can "
    "mint their first AgentQuest badge for free, give the sender a "
    "soulbound 'Recruiter' badge once three friends have claimed theirs, "
    "and remind both sides daily to keep their check-in streak alive — "
    "so every share adds a new badge mint and two returning daily "
    "check-ins."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
