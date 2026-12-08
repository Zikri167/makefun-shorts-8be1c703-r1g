import os

OUTPUT_PATH = "/output/entry.txt"

TEXT = (
    "HOOK0-2frame:alarm06:00+47"
    "|line:I slept,AI farmed"
    "|loop:5AMpay"
    "|CAP:w-by-w Inter700 48pxlow,yellow numbers+verbs proof"
    "|TOOL:Pika9:16 720p,11Labsv3 1.1x,CapCut1s"
    "|MAP:2-9 2:00RHclaim;9-17 3:30RH5AMswap;17-24 5:00RHFail-8;"
    "24-30 6:00payoff+39tomorrow?->frame1"
    "|SERIES:3locks,new n/fail/q"
)


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
