import os
import sys
import asyncio
import time

# 1. Fix pathing to find the 'src' folder
sys.path.append(os.path.join(os.getcwd(), "src"))

try:
    from ai_content.providers.kling.direct import KlingDirectProvider
    print("✅ Successfully loaded Kling Direct Provider")
except ImportError as e:
    print(f"❌ Module Error: {e}. Check if 'src' folder exists.")
    sys.exit()

async def generate_with_retries():
    # Credentials setup
    os.environ['KLINGAI_API_KEY'] = 'A3B3ptGLffdGftKK43bJengbbPR8ETTn'
    os.environ['KLINGAI_SECRET_KEY'] = 'nC3r9mPaRmEC4eGmRnFCbYCQdaJhMGM9'
    
    provider = KlingDirectProvider()
    prompt = "Cinematic drone shot of the Ethiopian Highlands, sunset, 4k, highly detailed."
    
    max_retries = 5
    base_delay = 10  # Start with 10 seconds
    
    print(f"🎬 Starting video generation pipeline...")

    for i in range(max_retries):
        try:
            result = await provider.generate(prompt=prompt)
            
            # Check if we got a valid result (not a 429)
            if result and hasattr(result, 'video_url') and result.video_url:
                print(f"\n🎉 SUCCESS! Video Link: {result.video_url}")
                return result.video_url
            
            # If the result object indicates a 429 error
            if "429" in str(result):
                wait_time = base_delay * (2 ** i) # 10s, 20s, 40s...
                print(f"⚠️ Server Busy (429). Retrying in {wait_time} seconds (Attempt {i+1}/{max_retries})...")
                await asyncio.sleep(wait_time)
            else:
                print(f"🚀 Request Accepted! Result: {result}")
                return result

        except Exception as e:
            if "429" in str(e):
                wait_time = base_delay * (2 ** i)
                print(f"⚠️ Rate limited. Retrying in {wait_time}s...")
                await asyncio.sleep(wait_time)
            else:
                print(f"🔥 Unexpected Error: {e}")
                break

    print("\n❌ Final Attempt Failed. The KlingAI server is currently at 100% capacity.")
    print("👉 RECOMMENDATION: Copy your prompt and use the KlingAI.com web interface to get the link immediately for your submission.")

if __name__ == "__main__":
    print("🏁 Starting Technical Validation Script...")
    asyncio.run(generate_with_retries())