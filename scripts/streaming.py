import time
import requests
import os

# BBC Radio 3 segment metadata endpoint
URL = os.getenv("BBC_RADIO_3_METADATA_URL")

def fetch_now_playing():
    try:
        response = requests.get(URL, timeout=5)
        response.raise_for_status()
        data = response.json()

        # First item is usually "now playing" or very close to it
        segment = data["data"][0]

        titles = segment["titles"]
        composer = titles.get("primary")
        work = titles.get("secondary")
        movement = titles.get("tertiary")

        now_playing = segment["offset"].get("now_playing", False)
        segment_id = segment.get("id")

        return {
            "id": segment_id,
            "composer": composer,
            "work": work,
            "movement": movement,
            "now_playing": now_playing,
        }

    except Exception as e:
        print(f"Error fetching metadata: {e}")
        return None


def main():
    last_id = None

    while True:
        track = fetch_now_playing()
        if track and track["now_playing"]:
            if track["id"] != last_id:
                print("\n--- NOW PLAYING ---")
                print("Composer:", track["composer"])
                print("Work:    ", track["work"])
                if track["movement"]:
                    print("Movement:", track["movement"])
                print("--------------------")

                last_id = track["id"]

        time.sleep(20)  # poll every 20 seconds


if __name__ == "__main__":
    main()
