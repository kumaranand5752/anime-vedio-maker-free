# 🎬 Anime Video Maker — Bilkul Free Setup

Kahani likho, aur free me anime-style narrated video banao: scene photo,
Hindi awaaz, neeche caption, thumbnail, aur YouTube title/description/tags —
sab ek click me. Ek bhi rupya nahi lagega.

## Sach baat pehle (important)
- Ye **true character animation nahi** hai. Anime scene photo par slow
  zoom/pan hota hai, isliye video movie jaisi lagti hai lekin character
  khud nahi hilta.
- **Character Lock** (hero ki pehchan har scene me wahi) + fixed seed se
  hero ek jaisa rakhne ki poori koshish hoti hai, lekin free model me
  100% guarantee nahi hoti. Jo scene bigde, seed badal kar dobara banao.
- Google Colab ka free GPU roz kuch ghante milta hai, hamesha nahi.
  GPU na mile to apni photo upload karke bhi video ban sakti hai.
- Bada channel paise se nahi, **roz ek hi series + hook wala title +
  pehle 2 second me suspense** se banta hai. Monetization ke liye
  1,000 subscriber + 4,000 watch hours chahiye. Apni original kahani
  hi dalo, dusre ki video copy karne se channel band ho sakta hai.

---

## Step 1: GitHub par apna repo banao (khud karna hoga)
> Note: automatic repo banana try kiya gaya tha, lekin GitHub ne
> permission nahi di (403 error). Isliye repo tumhe khud banana hoga —
> 2 minute lagega, bilkul free hai.

1. Phone/computer par https://github.com kholo aur login karo
   (tumhara account: **kumaranand5752**).
2. Upar **+** dabao → **New repository**.
3. Naam likho: `anime-video-maker-free`
4. **Public** rakho → **Create repository**.
5. **Add file → Upload files** dabao.
6. Is folder ki saari files upload karo: `app.py`, `requirements.txt`,
   `colab_setup.ipynb`, `README.md`, `LICENSE`
   (zip file mat dalna, andar ki files dalni hain).
7. **Commit changes** dabao. Ho gaya, tumhara code GitHub par hai. ✅

## Step 2: Google Colab me free GPU chalao
1. https://colab.research.google.com kholo (wahi Gmail se login jo
   YouTube channel par hai).
2. **File → Open notebook → GitHub** tab me apna repo
   `kumaranand5752/anime-video-maker-free` chuno, `colab_setup.ipynb` kholo.
   (Ya notebook file seedha upload bhi kar sakte ho.)
3. Upar menu: **Runtime → Change runtime type → T4 GPU → Save**.
   Ye free GPU hai, paise nahi lagenge.
4. Notebook ke cell ek-ek karke chalao (play button ▶).
   Pehli baar model download hoga, 3-5 minute lagega.
5. Aakhir me ek **public link** aayega — use kholo, wahi tumhara
   Anime Video Maker hai.

## Step 3: Video banao
1. **Kahani** likho — har paragraph ek scene banega.
   15 minute ki video ke liye lagbhag 25-30 paragraph likho.
2. **Topic** likho (thumbnail aur title isi se banega),
   jaise: `Band Kamre Se Awaaz Aayi`
3. **Character Lock** me hero ki pehchan likho — baal, kapde, umar.
   Ye har scene me waisa hi rahega. Ek series me ye mat badlo.
4. **Video Banao** dabao. Kuch minute me milega:
   - Taiyaar MP4 video (caption + Hindi awaaz ke saath)
   - Thumbnail photo
   - Title, Description, Tags (copy karke YouTube par chipka do)

## Step 4: YouTube par dalo
1. Video upload karo, title/description/tags copy-paste karo.
2. Thumbnail wali photo lagao (phone verification ke baad lagti hai).
3. AI content wala sawal aaye to **Yes** chuno.
4. Roz ek hi time par dalo, ek hi series chalao — yahi bada channel
   banane ka asli formula hai.

## Agar dikkat aaye
- **"GPU nahi mila"**: Runtime me T4 GPU chuna hai ya nahi, check karo.
  Free GPU khatm ho gaya ho to kuch ghante baad try karo, ya apni
  scene photo upload karke video banao (GPU nahi lagega).
- **Character badal gaya**: Character Lock aur detail me likho,
  seed wahi rakho, scene dobara banao.
- **Awaaz nahi aayi**: Colab me internet chahiye hota hai awaaz ke liye,
  cell dobara chalao.
- **Password/API key kabhi GitHub par mat dalna.**

## Files kya hain
- `app.py` — poora video maker (caption, thumbnail, title/tags,
  character lock sab isme hai)
- `colab_setup.ipynb` — Colab me chalane wali notebook
- `requirements.txt` — free libraries ki list
- `README.md` — ye wala guide
