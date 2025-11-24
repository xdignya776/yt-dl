import re
import os

# --- Configuration ---
DATA_FILE = "youtube_links.dat"
EXPORT_FILE = "youtube_links_for_mp3_conversion.txt"
DLP_COMMAND = f"yt-dlp -x --audio-format mp3 -a {EXPORT_FILE}"

def is_valid_youtube_url(url):
    """
    Validates if a string is a basic YouTube URL format.
    """
    youtube_regex = re.compile(
        r'^(https?:\/\/)?(www\.)?(youtube\.com|youtu\.be)\/.+$'
    )
    return re.match(youtube_regex, url)

def load_links():
    """
    Loads links from the local data file. If the file doesn't exist, returns an empty list.
    """
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r') as f:
            # Filter out any empty lines that might exist
            return [line.strip() for line in f if line.strip()]
    except IOError as e:
        print(f"\n[ERROR] Could not read data file {DATA_FILE}: {e}")
        return []

def save_links(links):
    """
    Saves the current list of links to the local data file.
    """
    try:
        with open(DATA_FILE, 'w') as f:
            for link in links:
                f.write(link + '\n')
    except IOError as e:
        print(f"\n[ERROR] Could not save data file {DATA_FILE}: {e}")

def list_links(links):
    """
    Prints the current list of links with indices.
    """
    if not links:
        print("\n--- Link List (0 Links) ---")
        print("No links collected yet.")
        print("---------------------------\n")
        return

    print(f"\n--- Link List ({len(links)} Links) ---")
    for i, link in enumerate(links):
        print(f"[{i + 1}] {link}")
    print("---------------------------\n")

def add_link(links):
    """
    Prompts the user for a new link and adds it to the list.
    """
    url = input("Enter YouTube Link: ").strip()
    if not url:
        print("[INFO] No link entered.")
        return

    if not is_valid_youtube_url(url):
        print("\n[ERROR] Invalid YouTube URL format. Please try again.")
        return

    if url in links:
        print("\n[INFO] This link is already in the list.")
        return

    links.append(url)
    save_links(links)
    print(f"\n[SUCCESS] Link added. Total links: {len(links)}")

def delete_link(links):
    """
    Prompts the user for an index and deletes the corresponding link.
    """
    if not links:
        print("[INFO] List is empty. Nothing to delete.")
        return

    list_links(links)
    try:
        index_input = input("Enter the number of the link to delete (or 0 to cancel): ").strip()
        index = int(index_input) - 1
    except ValueError:
        print("[ERROR] Invalid input. Please enter a number.")
        return

    if index_input == '0':
        print("[INFO] Deletion cancelled.")
        return

    if 0 <= index < len(links):
        deleted_link = links.pop(index)
        save_links(links)
        print(f"\n[SUCCESS] Deleted link [{index + 1}]: {deleted_link}")
    else:
        print("\n[ERROR] Invalid link number.")

def export_links(links):
    """
    Exports all collected links to the EXPORT_FILE and displays the yt-dlp command.
    """
    if not links:
        print("\n[INFO] Cannot export: The link list is currently empty.")
        return

    try:
        with open(EXPORT_FILE, 'w') as f:
            for link in links:
                f.write(link + '\n')

        print(f"\n\n--- EXPORT SUCCESSFUL ---")
        print(f"1. Successfully saved {len(links)} links to '{EXPORT_FILE}'.")
        print(f"\n2. Download Command:")
        print("   Place the file above in the same folder as yt-dlp, and run:")
        print(f"   \033[92m{DLP_COMMAND}\033[0m") # Green text for the command
        print("-------------------------\n")

    except IOError as e:
        print(f"\n[ERROR] Could not write export file {EXPORT_FILE}: {e}")

def main():
    """
    Main function to run the CLI application.
    """
    links = load_links()
    
    print("=" * 40)
    print("  YouTube Music Link Collector CLI")
    print("=" * 40)
    print(f"Loaded {len(links)} links from '{DATA_FILE}'.")

    while True:
        print("\n--- Menu ---")
        print("1: List all links")
        print("2: Add a new link")
        print("3: Delete a link by number")
        print("4: Export links and show download command")
        print("5: Exit")
        print("------------")

        choice = input("Select an option (1-5): ").strip()

        if choice == '1':
            list_links(links)
        elif choice == '2':
            add_link(links)
        elif choice == '3':
            delete_link(links)
        elif choice == '4':
            export_links(links)
        elif choice == '5':
            print("\nExiting. Happy travels and happy downloading!")
            break
        else:
            print("\n[ERROR] Invalid choice. Please select an option between 1 and 5.")

if __name__ == "__main__":
    main()