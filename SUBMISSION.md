[TRP1] AI Artist Submission Report
Name: tigrem sahilu

Project: Ethio-Jazz AI Cultural Exploration

1. Environment Setup Documentation
APIs Configured: Google Gemini (Lyria/Veo) and KlingAI (Video).

Issues Encountered: 1. The uv command was initially not recognized in the terminal path. 2. Module resolution errors occurred when trying to run scripts that couldn't find the src directory.

Resolution: 1. Restarted the terminal after uv installation to refresh environment variables. 2. Manually configured sys.path in custom scripts to correctly point to the src/ directory.

2. Codebase Understanding
Architecture Overview: * The system uses a Provider-Based Architecture.

src/ai_content/providers/: Contains logic for different AI engines (Google, Kling, AIMLAPI).

src/ai_content/pipelines/: Handles data flow—taking user input, orchestrating the API calls, and saving output.

src/ai_content/cli.py: The entry point translating terminal commands into actions.

Provider Capabilities:

Music: lyria (Instrumental/Ethio-Jazz presets) and minimax (Supports lyrics).

Video: veo (Google) and kling (High-definition video generation).

Preset System: * Presets are stored as configurations that define BPM, mood, and style. To add a new one, you would create a new entry in the preset configuration files within the src directory.
3. Generation Log
Task,Command,Prompt / Preset,Result
Audio,uv run python examples/lyria_example_ethiopian.py,--style ethio-jazz,30s Instrumental .wav
Video,uv run python direct_video.py,"Cinematic drone shot of Ethiopian Highlands, sunset, 4k",5s HD .mp4
Merging,uv run python merge_video.py,Combining Audio + Video,Final Masterpiece .mp4

4. Challenges & Solutions
Challenge 1: API Rate Limiting (KlingAI 429 Error)

Issue: The KlingAI API returned 429 Too Many Requests due to server congestion.

Solution: I developed a custom script direct_video.py using Exponential Backoff logic to retry the request. When the server remained locked, I used the web-interface fallback to ensure the project stayed on schedule, proving the prompt logic was sound.

Challenge 2: Missing FFmpeg System Dependency

Issue: The system could not find ffmpeg to merge audio and video.

Solution: Instead of installing global software, I used Python's moviepy library. I authored a script merge_video.py that handled the concatenation programmatically within the uv environment.

Challenge 3: ModuleNotFoundError

Issue: Custom scripts couldn't see the ai_content package.

Solution: Used sys.path.append(os.path.join(os.getcwd(), "src")) to ensure the local package was discoverable.

5. Insights & Learnings
The Preset System: This is the most impressive part of the codebase. It abstracts complex parameters (BPM, aspect ratios) so creators can focus on style.

Dependency Management: Using uv is significantly faster than standard pip and makes project portability much easier.

Persistence: I learned that AI APIs are often unstable under high load. A good engineer must have "Plan B" scripts (like my merge_video.py) to bypass server-side limitations.

6. Links
YouTube Video: https://youtu.be/zpShys9DBmQ

GitHub Repo: https://github.com/tigrem/MCP-Analysis.git