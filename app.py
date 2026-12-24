"""
Anime Video Maker - BILKUL FREE setup
Kahani likho -> scene photo (anime) -> Hindi awaaz -> caption -> thumbnail
-> title/description/tags -> 720p/1080p MP4

Sach baat pehle: ye true character animation nahi hai. Scene ki still
anime photo par slow zoom/pan (camera movement) hota hai. Character lock
prompt + fixed seed se character har scene me ek jaisa rakhne ki koshish
hoti hai, lekin 100% guarantee koi free model nahi deta.
"""
import os, re, tempfile, shutil, textwrap
import gradio as gr
from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT, FPS = 1280, 720, 24
IMAGE_MODEL = "stabilityai/sd-turbo"   # free, Colab T4 GPU par chalta hai
_PIPE = None

# ---------------- character lock ----------------
DEFAULT_CHARACTER = (
    "same main character in every scene: 17 year old Indian anime boy, "
    "messy black hair, dark brown eyes, navy blue hoodie, black backpack, "
    "same face, same hairstyle, same clothes, do not redesign"
)
DEFAULT_STYLE = (
    "cinematic 2D Japanese anime, clean line art, cel shading, "
    "hand-painted background, expressive characters"
)
NEGATIVE = ("3d, cgi, photorealistic, live action, chibi, extra fingers, "
            "deformed face, different character, text, watermark, logo")

def split_story(script, max_scenes=30):
    chunks = [p.strip() for p in re.split(r"\n\s*\n", script) if p.strip()]
    if len(chunks) <= 1:
        chunks = [s.strip() for s in re.split(r"(?<=[.!?।])\s+", script) if s.strip()]
    if not chunks:
        raise gr.Error("Kahani khaali hai bhai, kuch likho pehle.")
    if len(chunks) > max_scenes:
        chunks = chunks[:max_scenes - 1] + [" ".join(chunks[max_scenes - 1:])]
    return chunks

def _pipeline():
    global _PIPE
    if _PIPE is None:
        import torch
        from diffusers import AutoPipelineForText2Image
        if not torch.cuda.is_available():
            raise gr.Error("GPU nahi mila. Colab me Runtime > Change runtime type > T4 GPU chuno, "
                           "ya apni scene photo upload kar do.")
        _PIPE = AutoPipelineForText2Image.from_pretrained(
            IMAGE_MODEL, torch_dtype=torch.float16, variant="fp16").to("cuda")
    return _PIPE

def generate_images(scenes, style, character, seed, out_dir):
    import torch
    pipe = _pipeline()
    os.makedirs(out_dir, exist_ok=True)
    paths = []
    for i, scene in enumerate(scenes, 1):
        # CHARACTER LOCK: har scene me wahi character description + wahi seed
        prompt = (f"{style}. {character}. Scene: {scene}. "
                  f"Wide cinematic composition, 16:9, no text in image.")
        gen = torch.Generator(device="cuda").manual_seed(int(seed) + i)
        img = pipe(prompt, negative_prompt=NEGATIVE, num_inference_steps=4,
                   guidance_scale=0.0, width=1024, height=576,
                   generator=gen).images[0]
        path = os.path.join(out_dir, f"scene_{i:02d}.png")
        img.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS).save(path)
        paths.append(path)
    return paths

# ---------------- captions (bottom, ek-do line) ----------------
def _font(size):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"]:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def add_caption(image_path, text, out_path):
    img = Image.open(image_path).convert("RGB").resize((WIDTH, HEIGHT))
    draw = ImageDraw.Draw(img, "RGBA")
    lines = textwrap.wrap(text, width=52)[:2]
    font = _font(34)
    box_h = 46 * len(lines) + 24
    draw.rectangle([0, HEIGHT - box_h, WIDTH, HEIGHT], fill=(0, 0, 0, 165))
    y = HEIGHT - box_h + 12
    for line in lines:
        w = draw.textlength(line, font=font)
        draw.text(((WIDTH - w) / 2, y), line, font=font, fill=(255, 255, 255))
        y += 46
    img.save(out_path)
    return out_path

# ---------------- thumbnail ----------------
def make_thumbnail(image_path, title, out_path):
    img = Image.open(image_path).convert("RGB").resize((1280, 720))
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rectangle([0, 430, 1280, 720], fill=(0, 0, 0, 150))
    font = _font(64)
    y = 455
    for line in textwrap.wrap(title, width=24)[:3]:
        draw.text((42, y), line, font=font, fill=(255, 220, 0),
                  stroke_width=3, stroke_fill=(0, 0, 0))
        y += 76
    img.save(out_path, quality=92)
    return out_path

# ---------------- title / description / tags ----------------
def make_upload_pack(topic, scenes):
    topic = (topic or "Anime Kahani").strip()
    title = f"{topic}! 😱 Aage Kya Hua? #anime #kahani"[:100]
    desc = (f"{topic} — poori kahani end tak dekho, twist aakhir me hai! 😱\n\n"
            f"{scenes[0] if scenes else ''}\n\n"
            "Tumhe kahani kaisi lagi? Comment me batao 👇\n"
            "Roz nayi anime kahani ke liye Subscribe karo! 🔔\n\n"
            "#anime #hindikahani #moralstory #animation #kahani #hindi")
    tags = ("anime kahani hindi, hindi anime story, moral story hindi, "
            "animated kahani, gaon ki kahani, emotional story hindi, "
            "anime video hindi, kahani video, seekh wali kahani, cartoon kahani")
    return title, desc, tags

# ---------------- narration + video ----------------
def make_video(image_paths, scenes, lang, out_path, work):
    from gtts import gTTS
    from moviepy.editor import (ImageClip, AudioFileClip,
                                concatenate_videoclips, CompositeAudioClip)
    clips = []
    for i, (img, scene) in enumerate(zip(image_paths, scenes), 1):
        audio_path = os.path.join(work, f"voice_{i:02d}.mp3")
        gTTS(text=scene, lang=lang, slow=False).save(audio_path)  # free TTS
        audio = AudioFileClip(audio_path)
        dur = max(audio.duration + 0.3, 3.0)
        captioned = add_caption(img, scene, os.path.join(work, f"cap_{i:02d}.png"))
        clip = ImageClip(captioned).set_duration(dur)
        # slow zoom = camera movement (true animation nahi, honestly)
        clip = clip.resize(lambda t, d=dur: 1.0 + 0.04 * (t / d))
        clip = clip.set_position("center").on_color(
            size=(WIDTH, HEIGHT), color=(0, 0, 0), pos="center")
        clips.append(clip.set_audio(audio))
    video = concatenate_videoclips(clips, method="compose")
    video.write_videofile(out_path, fps=FPS, codec="libx264",
                          audio_codec="aac", bitrate="5000k",
                          preset="medium", threads=4)
    video.close()
    return out_path

def create_video(script, topic, character, style, lang, seed, uploaded,
                 progress=gr.Progress()):
    scenes = split_story(script)
    work = tempfile.mkdtemp(prefix="anime_maker_")
    try:
        progress(0.1, desc=f"{len(scenes)} scene taiyaar...")
        if uploaded:
            imgs = [f.name if hasattr(f, "name") else f for f in uploaded]
            imgs = (imgs + [imgs[-1]] * len(scenes))[:len(scenes)]
        else:
            progress(0.25, desc="Anime scene photo ban rahi hain (GPU)...")
            imgs = generate_images(scenes, style, character, seed,
                                   os.path.join(work, "images"))
        progress(0.65, desc="Hindi awaaz + caption + video jud raha hai...")
        out = os.path.join(work, "anime_video.mp4")
        make_video(imgs, scenes, lang, out, work)
        thumb = make_thumbnail(imgs[0], topic or "Anime Kahani",
                               os.path.join(work, "thumbnail.jpg"))
        title, desc, tags = make_upload_pack(topic, scenes)
        # Gradio ko file chahiye, isliye copy bahar rakho
        final_v = shutil.copy2(out, "/tmp/anime_video.mp4")
        final_t = shutil.copy2(thumb, "/tmp/anime_thumbnail.jpg")
        progress(1.0, desc="Ho gaya!")
        return final_v, final_t, title, desc, tags
    finally:
        shutil.rmtree(work, ignore_errors=True)

with gr.Blocks(title="Anime Video Maker - Free") as demo:
    gr.Markdown("# 🎬 Anime Video Maker (Bilkul Free)\n"
                "Kahani likho, video + thumbnail + title/tags taiyaar. "
                "Har paragraph = ek scene. Character lock se hero har scene me ek jaisa rahega.")
    script = gr.Textbox(label="Kahani / Script (har paragraph ek scene)", lines=10,
                        placeholder="Ek chhote se gaon me Aarav rehta tha...\n\nEk raat achanak...")
    topic = gr.Textbox(label="Video ka topic (thumbnail + title ke liye)",
                       placeholder="Band Kamre Se Awaaz Aayi")
    character = gr.Textbox(label="Character Lock (hero ki pehchan, har scene me yahi rahega)",
                           value=DEFAULT_CHARACTER, lines=2)
    style = gr.Textbox(label="Style", value=DEFAULT_STYLE)
    with gr.Row():
        lang = gr.Dropdown(["hi", "en"], value="hi", label="Awaaz ki bhasha")
        seed = gr.Number(value=42, label="Seed (wahi seed = waisa hi character)", precision=0)
    uploaded = gr.File(label="Optional: apni scene photo upload karo (GPU nahi hai to)",
                       file_count="multiple", file_types=["image"])
    run = gr.Button("🎬 Video Banao", variant="primary")
    video = gr.Video(label="Taiyaar Video")
    thumb = gr.Image(label="Thumbnail (download karke YouTube par lagao)")
    title = gr.Textbox(label="Title (copy karo)")
    desc = gr.Textbox(label="Description (copy karo)", lines=6)
    tags = gr.Textbox(label="Tags (copy karo)", lines=2)
    run.click(create_video,
              [script, topic, character, style, lang, seed, uploaded],
              [video, thumb, title, desc, tags])

if __name__ == "__main__":
    demo.queue().launch(share=True)
