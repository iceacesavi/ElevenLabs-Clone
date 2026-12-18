# Swahili narration in your own voice

The rest of this repo (StyleTTS2, Seed-VC, Make-An-Audio) needs an NVIDIA GPU server, AWS S3 and EC2, and its text-to-speech model only speaks English. It can't read a Swahili script on its own. So narration uses ElevenLabs instead: its Eleven v4 model speaks Swahili (`sw`) and works with an Instant Voice Clone of your voice.

## One-time setup (about 20 minutes)

1. Make an account at elevenlabs.io and pick the **Starter** plan or higher. The free plan can't clone voices or be used commercially (YouTube).
2. Record your voice sample (see the guide below).
3. In ElevenLabs, go to **Voices → Add a new voice → Instant Voice Clone**, upload the sample, name it "Simulizi Naside", and confirm it's your voice.
4. Copy the voice's **Voice ID** and make an **API key** (Profile → API keys). Keep both private. Don't paste them into chat or commit them.

## Making an episode

```bash
export ELEVENLABS_API_KEY=...      # your key
export ELEVENLABS_VOICE_ID=...     # your clone's ID
python narrate.py sehemu-01-script.md out/ --dry-run   # check the text first, costs nothing
python narrate.py sehemu-01-script.md out/             # makes out/01.mp3, 02.mp3, ...
python narrate.py sehemu-01-script.md out/ --only 3    # redo one clip you don't like
```

Each `## N.` section of the script becomes one clip, in order, which is the same "one clip per scene" the video workflow already uses. Stage directions in `*( ... )*` are skipped.

### Adding emotion

Put audio tags in square brackets right in the script, before the words they should affect:

```
[excited] Karibu tena kwenye Simulizi Naside!
[whispers] Lakini hakuna hata mmoja darasani anayejua ukweli.
[sad] Wazazi wake wote wawili walifariki papo hapo.
[laughs] ...
```

Tags are English words even when the text is Swahili. Punctuation helps too: `...` for a pause, `!` for energy. The clone also copies the mood of your sample, so the way you record matters most.

## How to record the best voice sample

**Length:** 1 to 3 minutes of clean speech. More is not better for an instant clone; clean is better.

**Room:** a small room with soft things (bed, curtains, clothes). A wardrobe full of clothes is ideal. No fan, AC, TV, traffic or echo.

**Phone or mic:** a phone is fine. Hold it about a hand's width (15–20 cm) from your mouth, slightly to the side so your breath doesn't hit it. Use the voice memo app, not WhatsApp (WhatsApp squashes the audio). Same distance the whole time.

**Voice:** speak exactly the way you want the videos to sound: your storyteller voice, the same energy as Simulizi Naside. Don't whisper, don't shout, don't put on a fake accent. The clone copies whatever you give it, including tiredness.

**What to say:** Swahili, in your narrator style. Mix calm, excited and serious moments so the clone learns your range. You can read this:

> Karibu tena kwenye Simulizi Naside, mahali ambapo kila simulizi ina siri yake. Leo nina hadithi ambayo itakushangaza kweli!
>
> Fikiria kijana wa miaka kumi na nane anaingia darasani kwa mara ya kwanza. Anaonekana mpole, mkimya, kama mwanafunzi wa kawaida. Lakini hakuna hata mmoja anayejua ukweli. Kijana huyu ametumia miaka kumi ya maisha yake kwenye uwanja wa vita.
>
> Wazazi wake wote wawili walifariki. Alipoteza kumbukumbu zake zote. Hakujua yeye ni nani, wala alitoka wapi.
>
> Lakini sasa amerudi nyumbani! Na mtu yeyote atakayemgusa mdogo wake, atajuta maisha yake yote!
>
> Je, maisha yake ya zamani yatamwacha kweli? Hayo yote tutayaona katika sehemu inayofuata. Kama umefurahia simulizi hii, bonyeza like, subscribe, na uandike kwenye komenti. Tukutane sehemu ijayo!

Then add a minute of free storytelling about any manhwa you like, in your own words, with natural ups and downs.

**Before uploading:** listen back with earphones. Cut the silence at the start and end. If you hear any noise, echo, mouth clicks or a "pop" on P and B sounds, record again. Upload one file (MP3 or WAV).

**If the clone sounds off:** try a different sample before changing anything else. A cleaner 1-minute take usually beats a noisy 3-minute one.
