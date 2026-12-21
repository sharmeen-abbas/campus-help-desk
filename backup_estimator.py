"""Backup estimator for the lab (CS-117).
1 GB = 1024 MB.  Time in seconds = (total MB x 8) / speed in Mbps.
"""


def ask_number(prompt, whole=False):
    """Keep asking until the user types a number greater than zero."""
    while True:
        text = input(prompt)
        try:
            value = int(text) if whole else float(text)
        except ValueError:
            print("  Please type a number.")
            continue
        if value <= 0:
            print("  Value must be greater than zero. Try again.")
            continue
        return value


def main():
    print("=== Lab Backup Estimator ===")
    count = ask_number("How many files? ", whole=True)

    total_mb = 0.0
    for i in range(1, count + 1):
        total_mb += ask_number(f"Size of file {i} (MB): ")

    copies = ask_number("How many backup copies do you want? ", whole=True)
    storage_gb = ask_number("Available storage (GB): ")
    speed_mbps = ask_number("Upload speed (Mbps): ")

    storage_mb = storage_gb * 1024
    needed_mb = total_mb * copies          # own feature: multiple copies
    seconds = (needed_mb * 8) / speed_mbps

    print(f"\nTotal size : {total_mb:.2f} MB x {copies} copy/copies = {needed_mb:.2f} MB")
    print(f"Est. time  : {seconds:.1f} seconds ({seconds / 60:.2f} minutes)")
    print(f"Total GB   : {needed_mb / 1024:.2f} GB")
    print(f"Est. hours : {seconds / 3600:.2f} hours")
    if needed_mb > storage_mb:
        print(f"Result     : NOT ENOUGH SPACE. Short by {needed_mb - storage_mb:.2f} MB.")
    else:
        print("Result     : The backup FITS in the available storage.")
        used = needed_mb / storage_mb * 100
        if used >= 80:                     # own feature: low-space warning
            print(f"WARNING    : Low space! Backup will use {used:.0f}% of storage.")


if __name__ == "__main__":
    main()
