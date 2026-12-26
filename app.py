import random
import streamlit as st
from kelimeler import UNITELER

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

sekme_odev, sekme_defter, sekme_test = st.tabs(["📚 Haftalık Ödevler", "📒 Kelime Defterim", "📝 Kelime Testi"])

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
# KELİME DEFTERİ ve KELİME TESTİ (Amaze 4 Book A ünite kelimeleri)
# ---------------------------------------------------------------
with sekme_defter:
    st.subheader("📒 Kelime Defterim – Amaze 4 ve Haftalık Ödevler")
    st.write("Amaze 4 kitabındaki (ünite kelimeleri ve okuma metinleri) ve haftalık ödevlerdeki kelimeler, Türkçe anlamları ve örnek cümleleri. "
             "Defterine her kelimeyi yaz, sonra **kendi cümleni** kur!")
    unite_d = st.selectbox("Ünite seç:", list(UNITELER.keys()),
                           format_func=lambda u: UNITELER[u]["baslik"], key="defter_unite")
    kaynaklar = sorted({k[3] for k in UNITELER[unite_d]["kelimeler"]}, key=lambda x: (not x.startswith("Kitap"), x))
    kaynak_sec = st.multiselect("Kaynak:", kaynaklar, default=kaynaklar, key=f"kaynak_{unite_d}")
    secili = [k for k in UNITELER[unite_d]["kelimeler"] if k[3] in kaynak_sec]
    st.caption(f"{len(secili)} kelime")
    for en, tr, ornek, kaynak in secili:
        with st.expander(f"**{en}** – {tr}"):
            st.markdown(f"🗣️ *{ornek}*  \n📍 _{kaynak}_")
            st.text_input("✏️ Benim cümlem:", key=f"cumle_{unite_d}_{en}",
                          placeholder="Bu kelimeyle kendi cümleni yaz...")

with sekme_test:
    st.subheader("📝 Kelime Testi – Kelimeleri ne kadar biliyorum?")
    st.write("Ünite seç, testi başlat. Her soruda doğru cevabı işaretle, sonunda puanını ve "
             "tekrar etmen gereken kelimeleri gör.")
    secenekler = ["Tüm kelimeler"] + [UNITELER[u]["baslik"] for u in UNITELER]
    test_secim = st.selectbox("Hangi üniteden?", secenekler, key="test_unite")
    soru_sayisi = st.slider("Kaç soru?", 5, 20, 10, key="soru_sayisi")

    def havuz_olustur(secim):
        if secim == "Tüm kelimeler":
            return [(u, k) for u in UNITELER for k in UNITELER[u]["kelimeler"]]
        u = next(u for u in UNITELER if UNITELER[u]["baslik"] == secim)
        return [(u, k) for k in UNITELER[u]["kelimeler"]]

    def soru_uret(havuz, adet):
        tum_kelimeler = [k for u in UNITELER for k in UNITELER[u]["kelimeler"]]
        secilen = random.sample(havuz, min(adet, len(havuz)))
        sorular = []
        for i, (u, (en, tr, ornek, kaynak)) in enumerate(secilen):
            ayni_unite = [k for k in UNITELER[u]["kelimeler"] if k[0] != en]
            yanlislar = random.sample(ayni_unite, 3) if len(ayni_unite) >= 3 else \
                random.sample([k for k in tum_kelimeler if k[0] != en], 3)
            tip = i % 3
            if tip == 0:   # İngilizce -> Türkçe
                metin = f"**{en}** ne demek?"
                dogru = tr
                siklar = [tr] + [y[1] for y in yanlislar]
            elif tip == 1:  # Türkçe -> İngilizce
                metin = f"**{tr}** İngilizcede nasıl söylenir?"
                dogru = en
                siklar = [en] + [y[0] for y in yanlislar]
            else:          # Cümlede boşluk doldurma
                bas = ornek.lower().find(en.lower())
                bosluklu = ornek[:bas] + "______" + ornek[bas + len(en):]
                metin = f"Boşluğa hangi kelime gelir?  \n*{bosluklu}*"
                dogru = en
                siklar = [en] + [y[0] for y in yanlislar]
            random.shuffle(siklar)
            sorular.append({"metin": metin, "dogru": dogru, "siklar": siklar,
                            "en": en, "tr": tr, "unite": u, "kaynak": kaynak})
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
                st.radio("Cevabın:", s["siklar"], index=None, key=f"cevap_{i}",
                         label_visibility="collapsed")
            bitir = st.form_submit_button("✅ Testi Bitir")
        if bitir:
            st.session_state["test_bitti"] = True
        if st.session_state.get("test_bitti"):
            dogru_sayisi = 0
            yanlislar = []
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
                    st.markdown(f"- **{s['en']}** = {s['tr']}  _({UNITELER[s['unite']]['baslik'].split(' –')[0]} · {s['kaynak']})_")


# Büyük ve Gösterişli Sistem Mimarı İmzası
st.markdown("""
<div style='text-align: center; margin-top: 50px; padding: 20px; border-top: 2px dashed #bbb;'>
    <h3 style='color: #7f8c8d; font-family: "Arial", sans-serif; letter-spacing: 2px; text-transform: uppercase; margin-bottom: 5px;'>Sistem Mimarı</h3>
    <h1 style='color: #2c3e50; font-size: 40px; text-shadow: 2px 2px 4px rgba(0,0,0,0.2); margin: 0; font-weight: 900;'>Doç. Dr. İbrahim ÇELİK</h1>
</div>
""", unsafe_allow_html=True)
