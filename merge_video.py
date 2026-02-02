import os
try:
    # Try the new v2.0+ import style first
    from moviepy import VideoFileClip, AudioFileClip
except ImportError:
    # Fallback to the old v1.0 import style
    from moviepy.editor import VideoFileClip, AudioFileClip

def merge():
    video_path = "exports/kling_video.mp4"
    audio_path = "exports/ethio_jazz_instrumental.wav"
    output_path = "exports/final_submission.mp4"

    if not os.path.exists(video_path) or not os.path.exists(audio_path):
        print(f"❌ Error: Ensure both {video_path} and {audio_path} exist in the exports folder.")
        return

    print("🎬 Loading files...")
    video = VideoFileClip(video_path)
    audio = AudioFileClip(audio_path)

    print("🎵 Merging audio and video...")
    final_video = video.with_audio(audio) if hasattr(video, 'with_audio') else video.set_audio(audio)

    print("💾 Exporting final masterpiece...")
    final_video.write_videofile(output_path, codec="libx264", audio_codec="aac")
    print(f"✅ SUCCESS! File saved at: {output_path}")

if __name__ == "__main__":
    merge()