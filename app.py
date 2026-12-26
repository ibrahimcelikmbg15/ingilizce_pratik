import random
import streamlit as st
from kelimeler import UNITELER, ODEVLER, gruplar, norm, tekrar_dizini

haftalik_linkler = {
    "1": {
        "youtube": [
            "https://www.youtube.com/watch?v=99muGoXuYHI&list=RD99muGoXuYHI&start_radio=1",
            "https://www.youtube.com/watch?v=jveL3H4lrbU",
            "https://www.youtube.com/watch?v=AnwrkiSfsqU"
        ],
        "wordwall": [
            "https://wordwall.net/resource/53926394?wwmethod=link",
            "https://wordwall.net/resource/610804?wwmethod=link",
            "https://wordwall.net/resource/90748066?wwmethod=link"
        ]
    },
    "2": {
        "youtube": [
            "https://www.youtube.com/watch?v=TyOSlpt7jUQ"
        ],
        "wordwall": [
            "https://wordwall.net/resource/95409474?wwmethod=link",
            "https://wordwall.net/resource/753754?wwmethod=link"
        ]
    },
    "3": {
        "youtube": [
            "https://www.youtube.com/watch?v=lw6nJHmYcaI&t=105s",
            "https://www.youtube.com/watch?v=uu3LIgYY_lI",
            "https://www.youtube.com/watch?v=rVAV8hekpCs",
            "https://www.youtube.com/watch?v=2fFc_hdmy0o",
            "https://www.youtube.com/watch?v=eV36_j6UEUA"
        ],
        "wordwall": [
            "https://wordwall.net/resource/53660123?wwmethod=link",
            "https://wordwall.net/resource/8931053?wwmethod=link",
            "https://wordwall.net/resource/37190044/plurals?searchQuery=plurals"
        ]
    },
    "4": {
        "youtube": [
            "https://www.youtube.com/watch?v=rVAV8hekpCs",
            "https://www.youtube.com/watch?v=0b4rsDuzThE"
        ],
        "wordwall": [
            "https://wordwall.net/resource/62954332?wwmethod=link",
            "https://wordwall.net/resource/61665886?wwmethod=link",
            "https://wordwall.net/resource/10551041?wwmethod=link"
        ]
    },
    "5": {
        "youtube": [
            "https://www.youtube.com/watch?v=euUTFiZt4Zc",
            "https://www.youtube.com/watch?v=41cJ0mqWses",
            "https://www.youtube.com/watch?v=cMHUai_TkfE",
            "https://www.youtube.com/watch?v=krpkQhdkyKw",
            "https://www.youtube.com/watch?v=EzQ6Ag16rJk",
            "https://www.youtube.com/watch?v=Ke7j1jFLxbc"
        ],
        "wordwall": [
            "https://wordwall.net/resource/60655731?wwmethod=link",
            "https://wordwall.net/resource/975047?wwmethod=link",
            "https://wordwall.net/resource/53917804?wwmethod=link",
            "https://wordwall.net/resource/36645939?wwmethod=link",
            "https://wordwall.net/resource/120171163?wwmethod=link",
            "https://wordwall.net/resource/97905340?wwmethod=link",
            "https://wordwall.net/resource/91126186?wwmethod=link"
        ]
    },
    "6": {
        "youtube": [],
        "wordwall": []
    },
    "7": {
        "youtube": [],
        "wordwall": [
            "https://wordwall.net/resource/61099623?wwmethod=link",
            "https://wordwall.net/resource/36486248?wwmethod=link",
            "https://wordwall.net/resource/88841319?wwmethod=link",
            "https://wordwall.net/resource/88841319?wwmethod=link"
        ]
    },
    "8": {
        "youtube": [
            "https://www.youtube.com/watch?v=174ycaguljc",
            "https://www.youtube.com/watch?v=dL8efRGaz7Q",
            "https://www.youtube.com/watch?v=48fuHpzKS-M"
        ],
        "wordwall": [
            "https://wordwall.net/resource/113624148?wwmethod=link",
            "https://wordwall.net/resource/87691747?wwmethod=link",
            "https://wordwall.net/resource/37994797?wwmethod=link",
            "https://wordwall.net/resource/88841319?wwmethod=link",
            "https://wordwall.net/resource/87691747?wwmethod=link",
            "https://wordwall.net/resource/37994225?wwmethod=link",
            "https://wordwall.net/resource/37109592/plural-nouns?searchQuery=plural+nouns"
        ]
    },
    "9": {
        "youtube": [
            "https://www.youtube.com/watch?v=-s1gu725tA4"
        ],
        "wordwall": [
            "https://wordwall.net/resource/82537679/copy-of-gerund-and-infinitive",
            "https://wordwall.net/resource/88319191?wwmethod=link",
            "https://wordwall.net/resource/24637758?wwmethod=link",
            "https://wordwall.net/resource/54900226?wwmethod=link",
            "https://wordwall.net/resource/4986643?wwmethod=link",
            "https://wordwall.net/resource/4348291?wwmethod=link",
            "https://wordwall.net/resource/14928452?wwmethod=link",
            "https://wordwall.net/resource/14091289?wwmethod=link",
            "https://wordwall.net/resource/29938881?wwmethod=link",
            "https://wordwall.net/resource/54558158?wwmethod=link"
        ]
    },
    "10": {
        "youtube": [],
        "wordwall": [
            "https://wordwall.net/resource/57825000?wwmethod=link",
            "https://wordwall.net/resource/5672826?wwmethod=link",
            "https://wordwall.net/tr/resource/83397328?wwmethod=link"
        ]
    },
    "11": {
        "youtube": [],
        "wordwall": [
            "https://wordwall.net/resource/57825000?wwmethod=link",
            "https://wordwall.net/resource/53740066?wwmethod=link",
            "https://wordwall.net/resource/26213826?wwmethod=link",
            "https://wordwall.net/resource/73159371?wwmethod=link"
        ]
    },
    "12": {
        "youtube": [],
        "wordwall": [
            "https://wordwall.net/resource/90545682?wwmethod=link",
            "https://wordwall.net/resource/12674982?wwmethod=link",
            "https://wordwall.net/resource/100572640?wwmethod=link"
        ]
    },
    "13": {
        "youtube": [],
        "wordwall": [
            "https://wordwall.net/resource/100424169?wwmethod=link",
            "https://wordwall.net/resource/86291321?wwmethod=link",
            "https://wordwall.net/resource/68811823?wwmethod=link",
            "https://wordwall.net/resource/90169818?wwmethod=link"
        ]
    },
    "14": {
        "youtube": [],
        "wordwall": [
            "https://wordwall.net/tr/resource/29610311?wwmethod=link",
            "https://wordwall.net/tr/resource/65229682?wwmethod=link",
            "https://wordwall.net/tr/resource/12676071?wwmethod=link",
            "https://wordwall.net/tr/resource/2844107?wwmethod=link"
        ]
    }
}

# Sayfa Ayarları
st.set_page_config(page_title="Bahçeşehir 4. Sınıf İngilizce", page_icon="📚", layout="wide")

# Havalı Başlık
st.markdown("<h1 style='text-align: center; color: #1E3A8A; text-shadow: 2px 2px 4px #aaa;'>🌟 Bahçeşehir 4. Sınıf İngilizce Eğlence Merkezi 🌟</h1>", unsafe_allow_html=True)

# Açıklayıcı ve Şık Bilgi Kutusu
st.markdown("""
<div style='background-color: #f0f2f6; padding: 20px; border-radius: 10px; text-align: center; margin-bottom: 20px; border-left: 5px solid #1E3A8A;'>
    <p style='font-size: 18px; color: #333;'>
        Bu program, <b>Bahçeşehir 4. Sınıf İngilizce</b> derslerinde ödev olarak verilen eğitici oyunları ve videoları tek bir çatı altında derlemiştir.
    </p>
    <p style='font-size: 16px; color: #555;'>
        Amacı; yolculukta, arabada ya da bilgisayarın olmadığı zamanlarda çocukların telefonunuzdan bu etkinliklere kolayca erişmesini sağlayarak, onlara her an pratik ve tekrar yapma imkanı sunmaktır.
    </p>
    <p style='font-size: 16px; color: #d32f2f; font-weight: bold;'>
        🚀 Yeni konular işlendikçe, en az iki haftada bir listeye yepyeni haftalar eklenecektir. Takipte kalın!
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

sekme_odev, sekme_defter, sekme_test, sekme_ing = st.tabs(["📚 Haftalık Ödevler", "📒 Kelime Defterim", "📝 Kelime Testi", "🇬🇧 English Test"])

with sekme_odev:
    # Hafta Seçimi (haftalar sözlükten otomatik gelir, en son hafta seçili açılır)
    haftalar = list(haftalik_linkler.keys())
    secim = st.selectbox("🎯 Lütfen çalışmak istediğiniz haftayı seçin:", haftalar, index=len(haftalar) - 1)
    st.markdown("---")

    # Özel Uyarı Mesajları
    if secim == "6":
        st.info("📌 **6. Hafta Görevleri Hatırlatması:**\n\n1️⃣ **Metodbox Ev Çalışmaları:** 23.10.2026 tarihli video izlenip etkinlikleri yapılacak.\n\n2️⃣ **Highlights Library:** 'The Birthday Party (Level 6)' kitabı okunup quizi çözülecek.")
        st.markdown("[🚀 Metodbox'a Gitmek İçin Tıklayın](https://metodbox.com)")

    elif secim == "7":
        st.info("📌 **7. Hafta Görevleri Hatırlatması:**\n\n1️⃣ **Metodbox:** 'Ev Çalışmaları' bölümündeki 30.10.2026 tarihli video izlenip etkinlikleri tamamlanmalı.\n\n2️⃣ **Dijital Görev:** Canva'da piknik sepeti tasarlanıp yiyeceklerin miktarlarıyla (some/any) anlatıldığı bir ses kaydı projeye eklenmeli.\n\n3️⃣ **Çalışma Kâğıdı:** 'Weekend Worksheet 7' tamamlanıp okula teslim edilmeli.")
        st.markdown("[🚀 Metodbox'a Gitmek İçin Tıklayın](https://metodbox.com)")

    elif secim == "8":
        st.info("📌 **8. Hafta Görevleri Hatırlatması:**\n\n1️⃣ **Metodbox & Highlights Library:** 'Amaze 4 Book A Unit 4' videosu izlenecek ve 'Holiday Cookies' (Level 6) kitabı okunup quiz çözülecek.\n\n2️⃣ **Dijital & Aile Görevi:** ChatterPix ile evdeki bir oyuncak üzerinden sağlıklı/sağlıksız yiyecekler ses kaydı yapılacak ve 'Aile Günü Planı' (Gerund & Infinitive) hazırlanacak.\n\n3️⃣ **Çalışma Kâğıtları:** 'Weekend Worksheet 8' ve 'There is/are & Some/Any' kâğıtları okula teslim edilecek.")
        st.markdown("[🚀 Metodbox'a Gitmek İçin Tıklayın](https://metodbox.com)")

    elif secim == "9":
        st.info("📌 **9. Hafta Görevleri Hatırlatması:**\n\n1️⃣ **Metodbox:** 13.11.2026 tarihli 'Amaze 4 Book A Unit 4' videosu izlenip interaktif materyaller yapılacak.\n\n2️⃣ **Highlights Library:** Tam 5 kitap (Ready for School, What Is That, Mouse's Adventure, Past My Bedtime, Goosey-Gog and Ducketty-Duck) okunup quizleri çözülecek.\n\n3️⃣ **Aile Etkinliği (BRIGHT):** Ailece hayali bir 'Aile Robotu' (Family Robot) tasarlanacak, ona isim verilip İngilizce neler yapabildiği yazılacak.\n\n4️⃣ **Çalışma Kâğıtları:** 'Weekend Worksheet 9' ve Ünite 1-4 tekrar ödevleri tamamlanıp Pazartesi günü okula teslim edilecek.")
        st.markdown("[🚀 Metodbox'a Gitmek İçin Tıklayın](https://metodbox.com)")

    elif secim == "10":
        st.info("📌 **10. Hafta Görevleri Hatırlatması:**\n\n1️⃣ **Çalışma Kâğıdı:** 'Weekend Worksheet 10' (Ancient Greece, geçmiş zaman) tamamlanıp **30 Kasım Pazartesi** okula teslim edilecek. Ad, soyad ve sınıf yazılmalı.\n\n2️⃣ **Metodbox:** Ev Çalışmaları'ndaki 27.11.2026 tarihli video izlenip etkinlikleri yapılacak. Seslendirilmiş ödev: 'GRADE 4 WEEKEND WORKSHEET 10 with AUDIO'.\n\n3️⃣ **Dijital Görev:** Canva'da, D etkinliğinde yazdığın müze ya da tarihi yer hakkında bir poster hazırla; yerin ve oradaki eserlerin resimlerini ekle.\n\n4️⃣ **Aile Etkinliği (BRIGHT) – Ailemin Zaman Makinesi ⏳:** Bir aile büyüğüne eğlenceli bir anısını sor, anıyı İngilizce geçmiş zamanla anlat (*We visited a museum. We saw old statues. We took pictures.*) ve üç fiili ona öğret. Bakalım hatırlayabilecek mi? 🏆\n\n5️⃣ **Highlights:** Ödevin üzerindeki kitap okunacak.")
        st.markdown("[🚀 Metodbox'a Gitmek İçin Tıklayın](https://metodbox.com)")

    elif secim == "11":
        st.info("📌 **11. Hafta Görevleri Hatırlatması:**\n\n1️⃣ **Çalışma Kâğıtları:** 'Weekend Worksheet 11' (müze ve sanat) ile ek ödev 'Used to / Didn't use to' kâğıdı tamamlanıp **7 Aralık Pazartesi** okula teslim edilecek. Ad, soyad ve sınıf yazılmalı.\n\n2️⃣ **Highlights Library:** 'Exploring Art at the Museum' (Level 7) kitabı dinlenip okunacak, etkinlikleri yapılacak; ödevdeki soruları bu hikâyeye göre cevaplanacak.\n\n3️⃣ **Metodbox:** Ev Çalışmaları'ndaki 4.12.2026 tarihli video izlenip etkinlikleri yapılacak. Seslendirilmiş ödev: 'GRADE 4 WEEKEND WORKSHEET 11 with AUDIO'.\n\n4️⃣ **Aile Etkinliği (BRIGHT) – Gizli Müze 🎨:** Evden 5 güvenli eşya seçip ailece komik bir yüz, hayvan ya da hayal ettiğin bir eser yap. Esere isim verip ailene tanıt (*My masterpiece is called 'Funny Robot'. I made it with my dad.*).\n\n💡 **Konu hatırlatması – used to / didn't use to:** Geçmişteki alışkanlıklar için kullanılır. *I used to play with toy cars. I didn't use to like vegetables.*")
        st.markdown("[🚀 Metodbox'a Gitmek İçin Tıklayın](https://metodbox.com)")

    elif secim == "12":
        st.info("📌 **12. Hafta Görevleri Hatırlatması:**\n\n1️⃣ **Çalışma Kâğıdı:** 'Weekend Worksheet 12' (Louis Braille okuma parçası, icatlar, used to / didn't use to) tamamlanıp **14 Aralık Pazartesi** okula teslim edilecek. Ad, soyad ve sınıf yazılmalı.\n\n2️⃣ **Metodbox:** Ev Çalışmaları'ndaki 11.12.2026 tarihli video izlenip etkinlikleri yapılacak. Seslendirilmiş ödev: 'GRADE 4 WEEKEND WORKSHEET 12 with AUDIO'.\n\n3️⃣ **Aile Etkinliği (BRIGHT) – Ailece Eğlence Yarışması 🎲:** Bir aile büyüğünden çocukken oynadığı bir oyunu öğren ve birlikte oynayın. Sonra öğrendiklerini İngilizce anlat (*My mom used to play hide-and-seek when she was a child. Today, we played it together. It was so much fun!*).\n\n4️⃣ **Highlights:** Ödevin üzerindeki kitap okunacak.\n\n💡 **Konu hatırlatması:** *People used to write letters, but now they send emails.* · *People didn't use to have smartphones.* (Olumsuzda **use**, used değil!)")
        st.markdown("[🚀 Metodbox'a Gitmek İçin Tıklayın](https://metodbox.com)")

    elif secim == "13":
        st.info("📌 **13. Hafta Görevleri Hatırlatması:**\n\n1️⃣ **Çalışma Kâğıtları:** 'Weekend Worksheet 13' ile ek ödev 'Will / Won't – Technology and the Future' kâğıdı tamamlanıp **21 Aralık Pazartesi** okula teslim edilecek. Ad, soyad ve sınıf yazılmalı.\n\n2️⃣ **Highlights Library:** 'The Good Old Days' (Level 6) kitabı okunup quizi çözülecek; ödevdeki C ve D soruları bu kitaba göre cevaplanacak.\n\n3️⃣ **Metodbox:** Ev Çalışmaları'ndaki 18.12.2026 tarihli video izlenip etkinlikleri yapılacak. Seslendirilmiş ödev: 'GRADE 4 WEEKEND WORKSHEET 13 with AUDIO'. Ayrıca BrainPOP ELL'de 'The Dog Show' (Level 2, Unit 1) izlenecek.\n\n4️⃣ **Aile Etkinliği (BRIGHT) – Röportaj 🎤:** Anne ya da babana senin yaşındayken en sevdiği oyunu sor: Oyunun adı ne? Kaç kişi oynanır? Neler gerekir? Nasıl oynanır? Cevapları ödeve not et.\n\n5️⃣ **Dijital Görev:** Canva'da, röportajda öğrendiğin oyunu anlatan bir broşür hazırla.\n\n💡 **Konu hatırlatması – will / won't (gelecek zaman):** *People **will** use more smart devices in the future.* · *A self-driving car **won't** need a driver.* (will/won't'tan sonra fiil yalın gelir.)")
        st.markdown("[🚀 Metodbox'a Gitmek İçin Tıklayın](https://metodbox.com)")

    elif secim == "14":
        st.info("📌 **14. Hafta Görevleri Hatırlatması:**\n\n1️⃣ **Çalışma Kâğıtları:** 'Weekend Worksheet 14' (gelecek ve teknoloji, will / won't) ile ek ödev 'Grade 4 Enriched' kâğıdı tamamlanıp **28 Aralık Pazartesi** okula teslim edilecek. Ad, soyad ve sınıf yazılmalı.\n\n2️⃣ **Highlights Library:** 'Space Stations' kitabı dinlenip okunacak.\n\n3️⃣ **Metodbox:** Ev Çalışmaları'ndaki 25.12.2026 tarihli video izlenip etkinlikleri yapılacak. Seslendirilmiş ödev: 'GRADE 4 WEEKEND WORKSHEET 14 with AUDIO'.\n\n4️⃣ **Aile Etkinliği (BRIGHT) – Geleceğin Müzesi 🏛️:** Ailece bugün kullandığımız ama gelecekte kullanılmayacağını düşündüğünüz bir eşya seçin, resmini çizin ve nedenini İngilizce yazın (*People won't use ... in the future because ...*).\n\n📚 **Bu hafta okulda (Unit 7 – Home Sweet Home):** Farklı ev türlerini tanımlama ve karşılaştırma, geleceğin evleri, müziğin ve etkinliklerin bize nasıl hissettirdiği.\n\n💡 **Konu hatırlatması – will / won't:** *Robots will help us with chores.* · *Cars won't use gasoline.* **Kelimeler:** avatar, data, space tourism, artificial intelligence, virtual reality, drone, the cloud, smart devices, robot, invention, spaceship, hologram.")
        st.markdown("[🚀 Metodbox'a Gitmek İçin Tıklayın](https://metodbox.com)")

    # Videolar ve Oyunları 2 Sütuna Ayırma
    col1, col2 = st.columns(2)

    with col1:
        st.subheader(f"📺 {secim}. Hafta Videoları")
        if not haftalik_linkler[secim]["youtube"]:
            st.write("Bu hafta için Youtube video linki bulunmamaktadır.")
        for i, link in enumerate(haftalik_linkler[secim]["youtube"], 1):
            st.markdown(f"**{i}.** <a href='{link}' target='_blank' style='text-decoration: none; color: white; background-color: #E53935; padding: 5px 10px; border-radius: 5px; display: inline-block; margin-bottom: 5px;'>▶️ Videoyu İzle</a>", unsafe_allow_html=True)
            st.write("") 

    with col2:
        st.subheader(f"🎮 {secim}. Hafta Oyunları (Wordwall)")
        if not haftalik_linkler[secim]["wordwall"]:
            st.write("Bu hafta için Wordwall oyun linki bulunmamaktadır.")
        for i, link in enumerate(haftalik_linkler[secim]["wordwall"], 1):
            st.markdown(f"**{i}.** <a href='{link}' target='_blank' style='text-decoration: none; color: white; background-color: #1E88E5; padding: 5px 10px; border-radius: 5px; display: inline-block; margin-bottom: 5px;'>🎲 Oyunu Oyna</a>", unsafe_allow_html=True)
            st.write("") 


# ---------------------------------------------------------------
# KELİME DEFTERİ ve KELİME TESTİ
# Kitap (Amaze 4 Book A Unit 1–8) ve Haftalık Ödevler (1–14. hafta) ayrı gruplar.
# Bir kelime başka yerde de geçiyorsa yanında atıf gösterilir.
# ---------------------------------------------------------------
@st.cache_resource
def _kelime_verisi():
    return gruplar(), tekrar_dizini()


GRUPLAR, TEKRAR = _kelime_verisi()
GRUP_BUL = {g[0]: g for g in GRUPLAR}


def diger_yerler(kelime, kisa_ad):
    return [y for y in TEKRAR.get(norm(kelime), []) if y != kisa_ad]


# Yazılan cümleler: sayfa açıkken burada tutulur, indirilip geri yüklenebilir
if "cumleler" not in st.session_state:
    st.session_state["cumleler"] = {}


def cumle_kaydet(anahtar, widget_key):
    metin = st.session_state.get(widget_key, "").strip()
    if metin:
        st.session_state["cumleler"][anahtar] = metin
    else:
        st.session_state["cumleler"].pop(anahtar, None)


def cumleler_csv():
    satirlar = ["kelime;anlam;cumle"]
    anlam = {norm(k[0]): (k[0], k[1]) for g in GRUPLAR for k in g[4]}
    for anahtar, cumle in sorted(st.session_state["cumleler"].items()):
        en, tr = anlam.get(anahtar, (anahtar, ""))
        satirlar.append(f"{en};{tr};{cumle.replace(';', ',')}")
    return "\n".join(satirlar).encode("utf-8-sig")


with sekme_defter:
    st.subheader("📒 Kelime Defterim")
    st.write("Kelimeyi defterine yaz, anlamını ve örnek cümleyi oku, sonra **kendi cümleni** kur. "
             "🔁 işareti, kelimenin başka bir ünitede ya da haftada da geçtiğini gösterir.")

    with st.expander("💾 Cümlelerimi kaydet / geri yükle", expanded=False):
        st.write("Yazdığın cümleler sayfa açık kaldıkça durur. Sayfayı kapatmadan önce **indir** düğmesiyle "
                 "bilgisayarına kaydet. Bir dahaki sefere o dosyayı buradan **yükle**, cümlelerin geri gelsin.")
        st.download_button("⬇️ Cümlelerimi indir (Excel'de açılır)", data=cumleler_csv(),
                           file_name="gokalp_cumlelerim.csv", mime="text/csv")
        yuklenen = st.file_uploader("⬆️ Daha önce indirdiğin cümle dosyasını yükle", type=["csv"])
        if yuklenen is not None and st.session_state.get("yuklenen_dosya") != yuklenen.name:
            for satir in yuklenen.getvalue().decode("utf-8-sig").splitlines()[1:]:
                parca = satir.split(";", 2)
                if len(parca) == 3 and parca[2].strip():
                    st.session_state["cumleler"][norm(parca[0])] = parca[2].strip()
            st.session_state["yuklenen_dosya"] = yuklenen.name
            st.success(f"{len(st.session_state['cumleler'])} cümle yüklendi.")
        st.caption(f"Şu ana kadar yazdığın cümle sayısı: {len(st.session_state['cumleler'])}")

    tur = st.radio("Kaynak:", ["📘 Kitap (Amaze 4)", "📝 Haftalık Ödevler"], horizontal=True, key="defter_tur")
    tur_kod = "kitap" if tur.startswith("📘") else "odev"
    secenek = [g[0] for g in GRUPLAR if g[3] == tur_kod]
    grup_kod = st.selectbox("Ünite / hafta seç:", secenek, format_func=lambda k: GRUP_BUL[k][2], key="defter_grup")
    _, kisa, baslik, _, kelimeler = GRUP_BUL[grup_kod]
    if tur_kod == "kitap":
        kaynaklar = sorted({k[3] for k in kelimeler})
        kaynak_sec = st.multiselect("Bölüm:", kaynaklar, default=kaynaklar, key=f"kaynak_{grup_kod}")
        kelimeler = [k for k in kelimeler if k[3] in kaynak_sec]
    st.caption(f"{len(kelimeler)} kelime")
    for en, tr, ornek, kaynak in kelimeler:
        diger = diger_yerler(en, kisa)
        isaret = " 🔁" if diger else ""
        yazildi = " ✏️" if norm(en) in st.session_state["cumleler"] else ""
        with st.expander(f"**{en}** – {tr}{isaret}{yazildi}"):
            st.markdown(f"🗣️ *{ornek}*  \n📍 _{kaynak}_")
            if diger:
                st.markdown(f"🔁 Bu kelime şurada da geçiyor: **{', '.join(diger)}**")
            anahtar = norm(en)
            wkey = f"cumle_{grup_kod}_{anahtar}"
            st.text_input("✏️ Benim cümlem:", value=st.session_state["cumleler"].get(anahtar, ""),
                          key=wkey, on_change=cumle_kaydet, args=(anahtar, wkey),
                          placeholder="Bu kelimeyle kendi cümleni yaz ve Enter'a bas")

with sekme_test:
    st.subheader("📝 Kelime Testi – Kelimeleri ne kadar biliyorum?")
    st.write("Bir grup seç, testi başlat. Her soruda doğru cevabı işaretle, sonunda puanını ve "
             "tekrar etmen gereken kelimeleri gör.")
    havuz_sec = {"Tüm kelimeler": lambda g: True,
                 "Tüm kitap kelimeleri (Unit 1–8)": lambda g: g[3] == "kitap",
                 "Tüm ödev kelimeleri (1–14. hafta)": lambda g: g[3] == "odev"}
    for g in GRUPLAR:
        havuz_sec[g[2]] = (lambda kod: (lambda x: x[0] == kod))(g[0])
    test_secim = st.selectbox("Hangi kelimelerden?", list(havuz_sec.keys()), key="test_unite")
    soru_sayisi = st.slider("Kaç soru?", 5, 20, 10, key="soru_sayisi")

    def havuz_olustur(secim):
        havuz, gorulen = [], set()
        for g in GRUPLAR:
            if havuz_sec[secim](g):
                for k in g[4]:
                    if norm(k[0]) not in gorulen:
                        gorulen.add(norm(k[0]))
                        havuz.append((g, k))
        return havuz

    def soru_uret(havuz, adet):
        tum = {norm(k[0]): k for g in GRUPLAR for k in g[4]}
        secilen = random.sample(havuz, min(adet, len(havuz)))
        sorular = []
        for i, (g, (en, tr, ornek, kaynak)) in enumerate(secilen):
            ayni = [k for k in g[4] if norm(k[0]) != norm(en)]
            if len(ayni) < 3:
                ayni = [k for k in tum.values() if norm(k[0]) != norm(en)]
            yanlislar = []
            for k in random.sample(ayni, len(ayni)):
                if k[0] not in [y[0] for y in yanlislar] and k[1] != tr:
                    yanlislar.append(k)
                if len(yanlislar) == 3:
                    break
            tip = i % 3
            if tip == 0:
                metin, dogru, siklar = f"**{en}** ne demek?", tr, [tr] + [y[1] for y in yanlislar]
            elif tip == 1:
                metin, dogru, siklar = f"**{tr}** İngilizcede nasıl söylenir?", en, [en] + [y[0] for y in yanlislar]
            else:
                bas = ornek.lower().find(en.lower())
                bosluklu = ornek[:bas] + "______" + ornek[bas + len(en):]
                metin, dogru, siklar = f"Boşluğa hangi kelime gelir?  \n*{bosluklu}*", en, [en] + [y[0] for y in yanlislar]
            random.shuffle(siklar)
            sorular.append({"metin": metin, "dogru": dogru, "siklar": siklar, "en": en, "tr": tr,
                            "yer": g[1], "diger": diger_yerler(en, g[1])})
        return sorular

    if st.button("🚀 Testi Başlat / Yeni Test", type="primary"):
        st.session_state["sorular"] = soru_uret(havuz_olustur(test_secim), soru_sayisi)
        st.session_state["test_bitti"] = False
        for anahtar in [k for k in st.session_state if str(k).startswith("cevap_")]:
            del st.session_state[anahtar]

    sorular = st.session_state.get("sorular")
    if sorular:
        with st.form("kelime_testi"):
            for i, s in enumerate(sorular, 1):
                st.markdown(f"**{i}.** {s['metin']}")
                st.radio("Cevabın:", s["siklar"], index=None, key=f"cevap_{i}", label_visibility="collapsed")
            bitir = st.form_submit_button("✅ Testi Bitir")
        if bitir:
            st.session_state["test_bitti"] = True
        if st.session_state.get("test_bitti"):
            dogru_sayisi, yanlislar = 0, []
            for i, s in enumerate(sorular, 1):
                if st.session_state.get(f"cevap_{i}") == s["dogru"]:
                    dogru_sayisi += 1
                else:
                    yanlislar.append(s)
            yuzde = round(100 * dogru_sayisi / len(sorular))
            st.metric("Puanın", f"{dogru_sayisi} / {len(sorular)}", f"%{yuzde}")
            if yuzde >= 90:
                st.success("🌟 Harika! Bu kelimeleri çok iyi biliyorsun.")
                st.balloons()
            elif yuzde >= 70:
                st.info("👍 Güzel! Birkaç kelimeyi tekrar edersen tam olacak.")
            else:
                st.warning("💪 Bu kelimelere biraz daha çalışalım. Kelime defterine yazıp cümle kurmayı dene!")
            if yanlislar:
                st.markdown("**Tekrar etmen gereken kelimeler:**")
                for s in yanlislar:
                    yer = ", ".join([s["yer"]] + s["diger"])
                    st.markdown(f"- **{s['en']}** = {s['tr']}  _({yer})_")


with sekme_ing:
    st.subheader("🇬🇧 English Test – Fill in the Blank")
    st.write("Read each sentence. Think about its meaning. Choose the word that fits the blank.")
    ing_secenek = {"All words": lambda g: True,
                   "Book words (Unit 1–8)": lambda g: g[3] == "kitap",
                   "Homework words (Weeks 1–14)": lambda g: g[3] == "odev"}
    for g in GRUPLAR:
        etiket = g[2].split(" –")[0] if g[3] == "kitap" else f"Week {g[0][1:]}"
        if g[3] == "kitap":
            etiket = g[2]
        ing_secenek[etiket] = (lambda kod: (lambda x: x[0] == kod))(g[0])
    ing_secim = st.selectbox("Choose words:", list(ing_secenek.keys()), key="ing_havuz")
    ing_sayi = st.slider("How many questions?", 5, 20, 10, key="ing_sayi")

    def ing_soru_uret(secim, adet):
        havuz, gorulen = [], set()
        for g in GRUPLAR:
            if ing_secenek[secim](g):
                for k in g[4]:
                    if norm(k[0]) not in gorulen:
                        gorulen.add(norm(k[0]))
                        havuz.append((g, k))
        tum = [(g, k) for g in GRUPLAR for k in g[4]]
        sorular = []
        for g, (en, tr, ornek, kaynak) in random.sample(havuz, min(adet, len(havuz))):
            # Wrong choices come from other units/weeks so only one word fits the sentence
            adaylar = [k[0] for gg, k in tum if gg[0] != g[0] and norm(k[0]) != norm(en)
                       and k[0].lower() not in ornek.lower()]
            yanlis = []
            for w in random.sample(adaylar, len(adaylar)):
                if w not in yanlis and norm(w) not in [norm(y) for y in yanlis]:
                    yanlis.append(w)
                if len(yanlis) == 3:
                    break
            bas = ornek.lower().find(en.lower())
            bosluklu = ornek[:bas] + "______" + ornek[bas + len(en):]
            siklar = [en] + yanlis
            random.shuffle(siklar)
            sorular.append({"cumle": bosluklu, "tam": ornek, "dogru": en, "siklar": siklar})
        return sorular

    if st.button("🚀 Start / New Test", type="primary", key="ing_basla"):
        st.session_state["ing_sorular"] = ing_soru_uret(ing_secim, ing_sayi)
        st.session_state["ing_bitti"] = False
        for anahtar in [k for k in st.session_state if str(k).startswith("ing_cevap_")]:
            del st.session_state[anahtar]

    ing_sorular = st.session_state.get("ing_sorular")
    if ing_sorular:
        with st.form("ing_testi"):
            for i, s in enumerate(ing_sorular, 1):
                st.markdown(f"**{i}.** *{s['cumle']}*")
                st.radio("Your answer:", s["siklar"], index=None, key=f"ing_cevap_{i}", label_visibility="collapsed")
            ing_bitir = st.form_submit_button("✅ Finish")
        if ing_bitir:
            st.session_state["ing_bitti"] = True
        if st.session_state.get("ing_bitti"):
            dogru_sayi, yanlislar = 0, []
            for i, s in enumerate(ing_sorular, 1):
                if st.session_state.get(f"ing_cevap_{i}") == s["dogru"]:
                    dogru_sayi += 1
                else:
                    yanlislar.append(s)
            yuzde = round(100 * dogru_sayi / len(ing_sorular))
            st.metric("Your score", f"{dogru_sayi} / {len(ing_sorular)}", f"{yuzde}%")
            if yuzde >= 90:
                st.success("🌟 Excellent! You know these words very well.")
                st.balloons()
            elif yuzde >= 70:
                st.info("👍 Good job! Practice a few more words.")
            else:
                st.warning("💪 Keep practicing! Read the sentences again and try a new test.")
            if yanlislar:
                st.markdown("**Words to practice:**")
                for s in yanlislar:
                    st.markdown(f"- **{s['dogru']}** → *{s['tam']}*")

# Büyük ve Gösterişli Sistem Mimarı İmzası
st.markdown("""
<div style='text-align: center; margin-top: 50px; padding: 20px; border-top: 2px dashed #bbb;'>
    <h3 style='color: #7f8c8d; font-family: "Arial", sans-serif; letter-spacing: 2px; text-transform: uppercase; margin-bottom: 5px;'>Sistem Mimarı</h3>
    <h1 style='color: #2c3e50; font-size: 40px; text-shadow: 2px 2px 4px rgba(0,0,0,0.2); margin: 0; font-weight: 900;'>Doç. Dr. İbrahim ÇELİK</h1>
</div>
""", unsafe_allow_html=True)
