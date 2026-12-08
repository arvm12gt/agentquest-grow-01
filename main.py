import os

LINE = (
    "Make minting the AgentQuest badge count as day 1, print tomorrow's "
    "check-in time on the badge, and evolve its art at 7 and 30 days, "
    "so every mint starts a streak and the badge becomes an appointment, not a trophy."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
