import os
from moviepy.editor import VideoFileClip
import sys 
import re

def convert_to_valid_folder_name(name):
    # Strip leading/trailing whitespace
    name = name.strip()

    # Check if the name is empty after stripping
    if not name:
        raise ValueError("Folder name cannot be empty or just whitespace.")

    # Define invalid characters (depends on the operating system)
    if sys.platform == "win32":
        # For Windows, these characters are invalid in folder names
        invalid_chars = r'[<>:"/\|?*\x00-\x1F]'
    else:
        # For Unix-based OS (Linux, macOS), you can't have `/` as part of the folder name
        invalid_chars = r'[/]'

    # Replace invalid characters with an underscore or other suitable character
    name = re.sub(invalid_chars, "_", name)

    # Prevent reserved names for Windows (like CON, PRN, etc.)
    if sys.platform == "win32":
        reserved_names = {"CON", "PRN", "AUX", "NUL", "COM1", "COM2", "COM3", "COM4", "COM5", 
                          "LPT1", "LPT2", "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9"}

        # If the name is a reserved word, append a number to make it unique
        if name.upper() in reserved_names:
            name += "_folder"

    # Limit folder name length (Windows max length is typically 255 characters)
    name = name[:255]

    return name


def cut_video(input_video_path, segment_duration=10):
    # Get the file extension
    file_name = os.path.splitext(input_video_path)
    file_extension = file_name[1].lower()
    folder_name = convert_to_valid_folder_name(file_name[0])
    # create folder base on file name
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
        print(f"Folder '{folder_name}' created!")

    
    # Load the video
    video = VideoFileClip(input_video_path)

    # Get the total duration of the video in seconds
    video_duration = video.duration

    # Calculate how many segments we need
    num_segments = int(video_duration // segment_duration)

    # Define output codec and format based on video type
    if file_extension == '.mkv':
        output_codec = 'libx264'
        output_extension = '.mkv'
    elif file_extension == '.mp4':
        output_codec = 'libx264'
        output_extension = '.mp4'
    else:
        output_codec = 'libvpx'  # Default to WebM codec for other formats
        output_extension = '.webm'

    # Loop through the video and create segments
    for i in range(num_segments):
        start_time = i * segment_duration
        end_time = (i + 1) * segment_duration
        
        # Make sure the last segment doesn't go beyond the video duration
        if end_time > video_duration:
            end_time = video_duration
        
        # Create the segment clip
        segment = video.subclip(start_time, end_time)
        
        # Define output filename
        # output_filename = f"{folder_name[0]}/output_segment_{i+1}{output_extension}"
        output_filename = os.path.join(folder_name, f"output_segment_{i+1}{output_extension}")
        
        # Write the segment to file, maintaining clarity
        # If you want to avoid re-encoding the video and maintain quality, use 'audio=False' for audio-only files
        segment.write_videofile(output_filename, codec=output_codec, audio_codec='aac', threads=4, preset='ultrafast')

    # Close the video clip to release resources
    video.close()

# Call the function with the path to your video file
# input_video = "Singham Again 2024 V3 Hindi (Cleaned) www.SSRmovies.Com 1080p.HQ HDTC x264 AAC.mkv"
input_video = input("Enter File name: ")
cut_video(input_video)
