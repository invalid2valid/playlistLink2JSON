from pytube import Playlist
import json


def main():
    # Prompt user for playlist URL
     playlist_url = input("Enter YouTube playlist URL: ")
 
    try:
        # Load the playlist
        playlist = Playlist(playlist_url)

        # Collect video URLs
        video_urls = []
        for video in playlist.videos:
            video_urls.append(video.watch_url)

        # Format as JSON with "songs" key
        output = {"songs": video_urls}
        json_output = json.dumps(output, indent=2)

        # Print the result
        print(json_output)

    except Exception as e:
        print(
            f"Error: Unable to process the playlist. Please ensure the URL is valid and the playlist is public."
        )
        print(f"Details: {str(e)}")


if __name__ == "__main__":
    main()
#   playlist_url = "https://youtube.com/playlist?list=PLqIbcnxnnPlu1hY6p9H1ODSb0f4W8xhVq&si=8Jcr78_fl9GJGtf1"
