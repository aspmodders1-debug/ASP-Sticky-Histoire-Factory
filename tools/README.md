# 5 Film-Director Tools — sach sthiti (2027-01-01 test)

| Tool | GitHub Actions par? | Wajah / badlaav |
|---|---|---|
| MoviePy | ✅ Haan, halka | Sirf ffmpeg wrapper; local test pass (2s clip kata). `requirements-light.txt` |
| LosslessCut | ⚠️ GUI app, headless nahi | Wahi kaam `tools/lossless_trim.py` (ffmpeg `-c copy`) se; local test 0.5s mein pass, quality zero-loss |
| WhisperX | ⚠️ Chalega par heavy | torch + alignment model; wahi word-timestamp kaam `tools/word_timestamps.py` (faster-whisper, CPU int8) halke mein karta hai — sync ke liye yahi rakho |
| AudioCraft (Meta) | ❌ Practical nahi CPU par | torch + MusicGen model GBs; CPU par 30s music = ghanton. GPU chahiye. User ke apne SFX pack + engine music hi sahi raasta |
| Chatterbox / Fish Speech | ❌ Practical nahi CPU par | torch TTS models; CPU par minute-bhar ki awaaz = bahut slow, Hindi quality bhi pakki nahi. Voiceover user deta hai / Piper engine mein hai |

## Samay ka sach
- Light tools (MoviePy + lossless trim + faster-whisper) repo mein jodna: ho gaya (ye folder). GitHub par push + workflow chalana: ~15–30 min (workflow file browser se jodna padega, connector ko workflow permission nahi).
- Heavy teenon ko zabardasti GitHub CPU par chalana: install hi 10–20 min/job, phir inference ghanton — render ka samay kha jayega, fayda nahi.
- Bina kuch kiye sab kaam? Nahi — tools madad karte hain, lekin sync/scene/SFX chunna ab bhi film script mein likhna padta hai.

## Workflow
`.github/workflows/tools-test.yml` — light tools ka smoke test (alag job, render se takraav nahi).
