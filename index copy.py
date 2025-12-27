import os
from moviepy.editor import VideoFileClip

def cut_video(input_video_path, segment_duration=90):
    # Get the file extension
    file_extension = os.path.splitext(input_video_path)[1].lower()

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
        output_filename = f"output_segment_{i+1}{output_extension}"
        
        # Write the segment to file, maintaining clarity
        # If you want to avoid re-encoding the video and maintain quality, use 'audio=False' for audio-only files
        segment.write_videofile(output_filename, codec=output_codec, audio_codec='aac', threads=4, preset='ultrafast')

    # Close the video clip to release resources
    video.close()

# Call the function with the path to your video file
input_video = "your_video.mkv"  # Replace with the actual file path
cut_video(input_video)
