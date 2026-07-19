#!/usr/bin/env python3
"""Financial OS — project status report."""


def summarize_features(features):
    """Print feature status and return the number not ready."""
    not_ready = 0

    for feature in features:
        name = feature["name"]
        priority = feature["priority"]

        if feature["done"]:
            print(f"  [x] {name} — ready")
        elif priority == "high":
            print(f"  [!] {name} — high-priority TODO")
            not_ready += 1
        else:
            print(f"  [ ] {name} — TODO")
            not_ready += 1

    return not_ready


def main():
    project = "Financial OS"

    features = [
        {
            "name": "Income and expense tracking",
            "priority": "high",
            "done": True,
        },
        {
            "name": "Multiple currency support",
            "priority": "high",
            "done": False,
        },
        {
            "name": "Monthly budget planning",
            "priority": "high",
            "done": False,
        },
        {
            "name": "Subscription manager",
            "priority": "normal",
            "done": False,
        },
    ]

    print(f"=== {project} status ===")

    remaining = summarize_features(features)

    if remaining == 0:
        print("All planned features are ready!")
    elif remaining == 1:
        print("1 feature still needs to be built.")
    else:
        print(f"{remaining} features still need to be built. Onward!")

    exit(remaining)


if __name__ == "__main__":
    main()
