import edge_tts
import asyncio
import os

# Narrations in Tamil
narrations_tamil = [
    "நம்ம வாழ்க்கையில எல்லாருக்கும் ஒருகட்டத்தில் சந்தேகம் வரும்…",
    "அந்த சந்தேகம் நம்மை அடி உதை போட்டு நிறுத்திடும் மாதிரி இருக்கும்.",
    "மனசு கேக்கும் – நானால முடியும் தானா? நான் போதுமா?",
    "ஆனா நம்ம கையில் தான் சக்தி இருக்கு என்பதை நாம மறந்து போறோம்.",
    "ஒரு நாள் நம்மை நம்புறதான் பெரிய மாற்றத்துக்கு முதல் அடிச்சுவடி.",
    "சின்ன சின்ன முயற்சிகள் தான் பெரிய வெற்றியை கட்டும்.",
    "தோல்வி வந்தாலும் அதுல தான் வெற்றி கத்துக்குற சிக்ரெட் இருக்கும்.",
    "ஒவ்வொரு பயமும் நம்மை வலிமையாக்குற சவால் மாதிரி தான்.",
    "நீ நின்ன உன்னை நம்புற நாளிலிருந்து உலகமே உன்னை நம்பும்.",
    "இப்போதே அந்த பயத்தை உடைச்சு உன் பயணத்தை ஆரம்பிச்சிடு!"
]



VOICE = "ta-IN-ValluvarNeural"  # Tamil male voice
OUTPUT_DIR = "voiceovers_tamil"
os.makedirs(OUTPUT_DIR, exist_ok=True)

async def generate_voice():
    for i, text in enumerate(narrations_tamil, start=1):
        output_file = os.path.join(OUTPUT_DIR, f"{i}.mp3")
        communicate = edge_tts.Communicate(text, VOICE)
        await communicate.save(output_file)
        print(f"✅ Saved {output_file}")

asyncio.run(generate_voice())
