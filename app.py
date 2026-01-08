import streamlit as st

st.set_page_config(page_title="3D Anatomi", page_icon="🦷", layout="wide")

def show_models():
    st.title("🦷 3D Diş Modelleri")
    st.info("🔬 **Dundee Dental - Profesyonel Diş Koleksiyonları** (İnteraktif 3D Modeller)")
    
    # Koleksiyon seçimi - Sidebar'da
    collection = st.sidebar.selectbox(
        "Koleksiyon Seç",
        [
            "Permanent Teeth (Daimi Dişler)",
            "Permanant Teeth: Pulp Chamber Morphology (Pulpa Odası Morfolojisi)",
            "Primary dentition (Süt Dişleri)",
            "Dundee Tooth Morphology (Diş Morfolojisi)",
            "Skull (Kafatası)",
            "Temporomandibular Joint (Çene Eklemi - TMJ)",
            "Muscles of Mastication (Çiğneme Kasları)"
        ],
        help="SketchFab Dundee Dental koleksiyonları"
    )
    
    st.markdown("---")

    # Seçili koleksiyonu göster
    if collection == "Permanent Teeth (Daimi Dişler)":
        st.markdown("""
        <div style="position: relative; padding-bottom: 75%; height: 0; overflow: hidden; max-width: 100%; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
            <iframe
                width="100%"
                height="100%"
                src="https://sketchfab.com/playlists/embed?collection=4c0d0548c40c463c8cdceb6e0d08df7f&autostart=0"
                title="Permanent Teeth"
                frameborder="0"
                allowfullscreen
                mozallowfullscreen="true"
                webkitallowfullscreen="true"
                allow="autoplay; fullscreen; xr-spatial-tracking"
                xr-spatial-tracking
                execution-while-out-of-viewport
                execution-while-not-rendered
                web-share
                style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;">
            </iframe>
        </div>
        <p style="font-family: sans-serif; font-size: 13px; font-weight: normal; margin: 5px; color: #4A4A4A;">
            <a href="https://sketchfab.com/DundeeDental/collections/permanent-teeth-4c0d0548c40c463c8cdceb6e0d08df7f" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Permanent Teeth</a>
            by <a href="https://sketchfab.com/DundeeDental" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">University of Dundee, School of Dentistry</a>
            on <a href="https://sketchfab.com?utm_source=website&utm_medium=embed&utm_campaign=share-popup" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Sketchfab</a>
        </p>
        """, unsafe_allow_html=True)
    elif collection == "Permanant Teeth: Pulp Chamber Morphology (Pulpa Odası Morfolojisi)":
        st.markdown("""
        <div style="position: relative; padding-bottom: 75%; height: 0; overflow: hidden; max-width: 100%; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
            <iframe
                width="100%"
                height="100%"
                src="https://sketchfab.com/playlists/embed?collection=e68043adf8664ea1addc10c7cb56c525&autostart=0"
                title="Permanent Teeth: Pulp Chamber Morphology"
                frameborder="0"
                allowfullscreen
                mozallowfullscreen="true"
                webkitallowfullscreen="true"
                allow="autoplay; fullscreen; xr-spatial-tracking"
                xr-spatial-tracking
                execution-while-out-of-viewport
                execution-while-not-rendered
                web-share
                style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;">
            </iframe>
        </div>
        <p style="font-family: sans-serif; font-size: 13px; font-weight: normal; margin: 5px; color: #4A4A4A;">
            <a href="https://sketchfab.com/DundeeDental/collections/permanant-teeth-pulp-chamber-morphology-e68043adf8664ea1addc10c7cb56c525" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Permanent Teeth: Pulp Chamber Morphology</a>
            by <a href="https://sketchfab.com/DundeeDental" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">University of Dundee, School of Dentistry</a>
            on <a href="https://sketchfab.com?utm_source=website&utm_medium=embed&utm_campaign=share-popup" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Sketchfab</a>
        </p>
        """, unsafe_allow_html=True)
    elif collection == "Primary dentition (Süt Dişleri)":
        st.markdown("""
        <div style="position: relative; padding-bottom: 75%; height: 0; overflow: hidden; max-width: 100%; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
            <iframe
                width="100%"
                height="100%"
                src="https://sketchfab.com/playlists/embed?collection=bc922887f72d4f1e85cb540dfb8cf040&autostart=0"
                title="Primary dentition"
                frameborder="0"
                allowfullscreen
                mozallowfullscreen="true"
                webkitallowfullscreen="true"
                allow="autoplay; fullscreen; xr-spatial-tracking"
                xr-spatial-tracking
                execution-while-out-of-viewport
                execution-while-not-rendered
                web-share
                style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;">
            </iframe>
        </div>
        <p style="font-family: sans-serif; font-size: 13px; font-weight: normal; margin: 5px; color: #4A4A4A;">
            <a href="https://sketchfab.com/DundeeDental/collections/primary-dentition-bc922887f72d4f1e85cb540dfb8cf040" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Primary dentition</a>
            by <a href="https://sketchfab.com/DundeeDental" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">University of Dundee, School of Dentistry</a>
            on <a href="https://sketchfab.com?utm_source=website&utm_medium=embed&utm_campaign=share-popup" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Sketchfab</a>
        </p>
        """, unsafe_allow_html=True)
    elif collection == "Dundee Tooth Morphology (Diş Morfolojisi)":
        st.markdown("""
        <div style="position: relative; padding-bottom: 75%; height: 0; overflow: hidden; max-width: 100%; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
            <iframe
                width="100%"
                height="100%"
                src="https://sketchfab.com/playlists/embed?collection=574c456663334fe89c78503a975dc946&autostart=0"
                title="Dundee Tooth Morphology"
                frameborder="0"
                allowfullscreen
                mozallowfullscreen="true"
                webkitallowfullscreen="true"
                allow="autoplay; fullscreen; xr-spatial-tracking"
                xr-spatial-tracking
                execution-while-out-of-viewport
                execution-while-not-rendered
                web-share
                style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;">
            </iframe>
        </div>
        <p style="font-family: sans-serif; font-size: 13px; font-weight: normal; margin: 5px; color: #4A4A4A;">
            <a href="https://sketchfab.com/DundeeDental/collections/dundee-tooth-morphology-574c456663334fe89c78503a975dc946" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Dundee Tooth Morphology</a>
            by <a href="https://sketchfab.com/DundeeDental" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">University of Dundee, School of Dentistry</a>
            on <a href="https://sketchfab.com?utm_source=website&utm_medium=embed&utm_campaign=share-popup" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Sketchfab</a>
        </p>
        """, unsafe_allow_html=True)
    elif collection == "Skull (Kafatası)":
        st.markdown("""
        <div style="position: relative; padding-bottom: 75%; height: 0; overflow: hidden; max-width: 100%; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
            <iframe
                width="100%"
                height="100%"
                src="https://sketchfab.com/playlists/embed?collection=69a4358f111945c29e0d94f3c0316fb1&autostart=0"
                title="Skull"
                frameborder="0"
                allowfullscreen
                mozallowfullscreen="true"
                webkitallowfullscreen="true"
                allow="autoplay; fullscreen; xr-spatial-tracking"
                xr-spatial-tracking
                execution-while-out-of-viewport
                execution-while-not-rendered
                web-share
                style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;">
            </iframe>
        </div>
        <p style="font-family: sans-serif; font-size: 13px; font-weight: normal; margin: 5px; color: #4A4A4A;">
            <a href="https://sketchfab.com/DundeeDental/collections/skull-69a4358f111945c29e0d94f3c0316fb1" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Skull</a>
            by <a href="https://sketchfab.com/DundeeDental" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">University of Dundee, School of Dentistry</a>
            on <a href="https://sketchfab.com?utm_source=website&utm_medium=embed&utm_campaign=share-popup" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Sketchfab</a>
        </p>
        """, unsafe_allow_html=True)
    elif collection == "Temporomandibular Joint (Çene Eklemi - TMJ)":
        st.markdown("""
        <div style="position: relative; padding-bottom: 75%; height: 0; overflow: hidden; max-width: 100%; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
            <iframe
                width="100%"
                height="100%"
                src="https://sketchfab.com/playlists/embed?collection=fa18a2c0c4804036a59bfe690b8be45b&autostart=0"
                title="Temporomandibular Joint"
                frameborder="0"
                allowfullscreen
                mozallowfullscreen="true"
                webkitallowfullscreen="true"
                allow="autoplay; fullscreen; xr-spatial-tracking"
                xr-spatial-tracking
                execution-while-out-of-viewport
                execution-while-not-rendered
                web-share
                style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;">
            </iframe>
        </div>
        <p style="font-family: sans-serif; font-size: 13px; font-weight: normal; margin: 5px; color: #4A4A4A;">
            <a href="https://sketchfab.com/DundeeDental/collections/temporomandibular-joint-fa18a2c0c4804036a59bfe690b8be45b" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Temporomandibular Joint</a>
            by <a href="https://sketchfab.com/DundeeDental" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">University of Dundee, School of Dentistry</a>
            on <a href="https://sketchfab.com?utm_source=website&utm_medium=embed&utm_campaign=share-popup" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Sketchfab</a>
        </p>
        """, unsafe_allow_html=True)
    elif collection == "Muscles of Mastication (Çiğneme Kasları)":
        st.markdown("""
        <div style="position: relative; padding-bottom: 75%; height: 0; overflow: hidden; max-width: 100%; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
            <iframe
                width="100%"
                height="100%"
                src="https://sketchfab.com/playlists/embed?collection=5adad5e1eb8a4d67b6cb34823d02c765&autostart=0"
                title="Muscles of Mastication"
                frameborder="0"
                allowfullscreen
                mozallowfullscreen="true"
                webkitallowfullscreen="true"
                allow="autoplay; fullscreen; xr-spatial-tracking"
                xr-spatial-tracking
                execution-while-out-of-viewport
                execution-while-not-rendered
                web-share
                style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;">
            </iframe>
        </div>
        <p style="font-family: sans-serif; font-size: 13px; font-weight: normal; margin: 5px; color: #4A4A4A;">
            <a href="https://sketchfab.com/DundeeDental/collections/muscles-of-mastication-5adad5e1eb8a4d67b6cb34823d02c765" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Muscles of Mastication</a>
            by <a href="https://sketchfab.com/DundeeDental" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">University of Dundee, School of Dentistry</a>
            on <a href="https://sketchfab.com?utm_source=website&utm_medium=embed&utm_campaign=share-popup" target="_blank" rel="nofollow" style="font-weight: bold; color: #1CAAD9;">Sketchfab</a>
        </p>
        """, unsafe_allow_html=True)
        
    st.markdown("<br>", unsafe_allow_html=True)

    # Koleksiyon bilgileri
    collection_info = {
        "Permanent Teeth (Daimi Dişler)": {
            "emoji": "🦷",
            "desc": "Tüm 32 daimi diş modeli - İncisor, Canine, Premolar, Molar",
            "count": "32 model",
            "features": [
                "Yüksek çözünürlüklü anatomik detaylar",
                "Gerçek diş taramalarından oluşturulmuş"
            ]
        },
        "Permanant Teeth: Pulp Chamber Morphology (Pulpa Odası Morfolojisi)": {
            "emoji": "🔴",
            "desc": "Daimi dişlerin pulpa odası ve kök kanalı anatomisi",
            "count": "32 model",
            "features": [
                "Pulpa odası iç yapısı ve şekli",
                "Kök kanalı sistemi morfolojisi"
            ]
        },
        "Primary dentition (Süt Dişleri)": {
            "emoji": "👶",
            "desc": "Süt dişi anatomisi - Pediatrik diş hekimliği için",
            "count": "20 model",
            "features": [
                "Çocuk dişleri anatomisi",
                "Daimi dişlerle karşılaştırma"
            ]
        },
        "Dundee Tooth Morphology (Diş Morfolojisi)": {
            "emoji": "🦷",
            "desc": "Detaylı diş morfolojisi ve anatomik özellikler",
            "count": "25+ model",
            "features": [
                "Diş yüzey anatomisi ve detayları",
                "Anatomik landmark'lar"
            ]
        },
        "Skull (Kafatası)": {
            "emoji": "💀",
            "desc": "İnsan kafatası anatomisi - Kranyum ve maksillofasiyal bölge",
            "count": "15+ model",
            "features": [
                "Tam kafatası anatomisi",
                "Maksilla ve mandibula detayları"
            ]
        },
        "Temporomandibular Joint (Çene Eklemi - TMJ)": {
            "emoji": "🦴",
            "desc": "Temporomandibular eklem (TMJ) anatomisi ve hareketleri",
            "count": "12+ model",
            "features": [
                "Mandibula ve temporal kemik ilişkisi",
                "Eklem diski (menisküs) yapısı"
            ]
        },
        "Muscles of Mastication (Çiğneme Kasları)": {
            "emoji": "💪",
            "desc": "Çiğneme kasları anatomisi ve fonksiyonları",
            "count": "8+ model",
            "features": [
                "Masseter, Temporalis, Pterygoid kasları",
                "Kas liflerinin yönü ve tutunma yerleri"
            ]
        }
    }

    if collection in collection_info:
        info = collection_info[collection]
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.info(f"""
            {info['emoji']} **{collection}**
            
            {info['desc']}
            
            **Model Sayısı:** {info['count']}
            """)

        with col2:
            st.success(f"""
            ✨ **Özellikler:**
            
            {chr(10).join(['• ' + f for f in info['features']])}
            """)

        with col3:
            st.warning("""
            🎯 **İnteraktif Kontroller:**
            
            • Fareyle döndür
            • Scroll ile zoom
            • Sağ tık ile kaydır
            • Fullscreen modu
            """)
    
    # Nasıl kullanılır
    with st.expander("📖 SketchFab Nasıl Kullanılır?"):
        st.markdown("""
        ### 🖱️ Temel Kontroller:
        
        - **Döndür**: Sol tıkla + sürükle
        - **Zoom**: Mouse scroll veya pinch
        - **Kaydır**: Sağ tıkla + sürükle veya orta tuş
        - **Sıfırla**: Reset ikonu (🔄)
        
        ### 🎨 Görünüm Seçenekleri:
        
        - **Matcap/Lit**: Işıklandırma modu
        - **Wireframe**: Tel kafes görünümü
        - **X-Ray**: Yarı saydam görünüm
        - **Annotations**: Anatomik işaretler (varsa)
        
        ### 📱 Fullscreen Mod:
        
        1. Alt sağdaki fullscreen ikonuna tıklayın
        2. VR gözlük ile görüntüleyebilirsiniz
        3. AR (Artırılmış Gerçeklik) modu mevcuttur
        
        ### 💾 İndirme (Üyelik gerekebilir):

        - OBJ, FBX, STL formatları
        - Texture ve material dahil
        - Kendi projelerinizde kullanabilirsiniz
        """)

def show_library():
    st.title("📚 Anatomi Kütüphanesi")

    # Kütüphane alt menüsü
    lib_option = st.selectbox("Kategori Seç", ["İnteraktif Quiz", "Eğitim Materyalleri"])

    if lib_option == "İnteraktif Quiz":
        st.subheader("📝 Dental Anatomi Quiz")
        st.markdown("Bilgilerinizi test edin!")

        # Quiz state initialization
        if 'quiz_score' not in st.session_state:
            st.session_state.quiz_score = 0

        questions = [
            {
                "q": "Yetişkin bir insanda toplam kaç daimi diş bulunur?",
                "options": ["20", "28", "32", "36"],
                "answer": "32",
                "explanation": "Yetişkinlerde 8 kesici, 4 köpek, 8 küçük azı ve 12 büyük azı dişi olmak üzere toplam 32 daimi diş bulunur."
            },
            {
                "q": "Hangi diş grubu 'Canine' olarak adlandırılır?",
                "options": ["Kesici Dişler", "Köpek Dişleri", "Küçük Azılar", "Büyük Azılar"],
                "answer": "Köpek Dişleri",
                "explanation": "Canine (Kuspid) dişler, köpek dişleri olarak bilinir ve ağzın köşelerinde bulunurlar."
            },
            {
                "q": "Dişin en dış tabakası nedir?",
                "options": ["Dentin", "Pulpa", "Sement", "Mine"],
                "answer": "Mine",
                "explanation": "Mine (Enamel), dişin en dış ve en sert tabakasıdır."
            },
            {
                "q": "Süt dişleri toplam kaç tanedir?",
                "options": ["20", "24", "28", "32"],
                "answer": "20",
                "explanation": "Çocuklarda toplam 20 adet süt dişi bulunur."
            },
            {
                "q": "Hangi dişler 'Yirmi Yaş Dişleri' olarak bilinir?",
                "options": ["1. Molar", "2. Molar", "3. Molar", "Premolar"],
                "answer": "3. Molar",
                "explanation": "3. Molar (Büyük Azı) dişleri genellikle 17-25 yaşları arasında sürdüğü için yirmi yaş dişleri olarak bilinir."
            }
        ]
        
        score = 0
        for i, q in enumerate(questions):
            st.markdown(f"**Soru {i+1}:** {q['q']}")
            user_answer = st.radio(f"Cevabınız ({i+1}):", q['options'], key=f"q_{i}")
            
            if st.button(f"Kontrol Et ({i+1})", key=f"btn_{i}"):
                if user_answer == q['answer']:
                    st.success("✅ Doğru!")
                else:
                    st.error(f"❌ Yanlış. Doğru cevap: {q['answer']}")
                st.info(f"💡 **Bilgi:** {q['explanation']}")

            st.markdown("---")

    elif lib_option == "Eğitim Materyalleri":
        st.subheader("📖 Eğitim Materyalleri")
        st.info("Bu bölüm geliştirilme aşamasındadır.")
        st.markdown("""
        ### Planlanan İçerikler:
        - Diş anatomisi çizimleri
        - Histoloji notları
        - Patoloji örnekleri
        """)

def show_glossary():
    st.title("📖 Dental Terminoloji Sözlüğü")
    st.markdown("Diş hekimliğinde kullanılan temel terimler ve tanımlar")

    # Arama kutusu
    search_term = st.text_input("🔍 Terim Ara", placeholder="Örn: Amalgam, Caries, Gingivitis...")

    # Harf seçimi
    letter = st.selectbox(
        "Veya harfe göre seç:",
        ["Tümü", "A", "B-C", "D-E", "F-I", "J-N", "O", "P", "Q-R", "S-T", "U-Z", "0-999"]
    )

    # Terminoloji veritabanı
    glossary = {
        "A": {
            "Abrasion": "Yanlış fırçalama yöntemi gibi nedenlerle diş yapısının sürtünme ve kazıma sonucu kaybı.",
            "Abscess": "Irin toplanması. Genellikle enfeksiyon nedeniyle oluşur.",
            "Abutment": "Bir köprü veya protezin tutunmasından sorumlu diş veya diş yapısı. Eksik dişin her iki tarafındaki dişler.",
            "Alveolus": "Dişin bağlandığı çene kemiğindeki açıklık.",
            "Amalgam": "Dolgularda kullanılan gümüş/cıva karışımı.",
            "Anatomy": "İskeletinizdeki kemiklerin düzeni.",
            "Anesthetic": "Diş veya tıbbi prosedürler sırasında ağrı hissetmemeniz için doktor veya diş hekiminin kullandığı ilaç.",
            "Anterior Teeth": "Santral, lateral ve kanin dişler. Ağzın ön kısmındaki dişler.",
            "Antiseptic": "Canlı dokulara uygulanabilen, mikroorganizmaları yok eden kimyasal ajan.",
            "Apex": "Diş kökünün en alt kısmı.",
            "Arch": "Her iki çenenin de dişleri veya bazal kemiği toplu olarak.",
            "Articulator": "Diş modellerini tutan özel bir tutucu. Artikülatör modelleri çene hizalamasıyla aynı şekilde tutar.",
            "Asepsis": "Potansiyel patojen mikroorganizmalardan kaçınma.",
            "Aspiration": "Aspiratör ile ağızdaki sıvıların uzaklaştırılması.",
            "Aspirator": "Tüm tükürüğü emmek için diş hekiminin ağzınıza koyduğu pipete benzer tüp.",
            "Attrition": "Çiğneme gibi aktiviteler nedeniyle dişlerde aşınma."
        },
        "B-C": {
            "Bitewing": "Dişler birlikte ısırılarak çekilen dental röntgen türü. Bu röntgenin ana işlevi dişler arasındaki çürükleri ve kemik desteğinin yüksekliğini tespit etmektir.",
            "Bleaching": "Peroksit kullanarak dişlerin kozmetik beyazlatılması.",
            "Bridge": "Eksik dişleri değiştirmek için ağza sabitlenmiş protez.",
            "Bruxism": "Özellikle gece dişleri sıkma veya gıcırdatma.",
            "Buccal": "Yanaklarınızın yanındaki diş yüzeyi. Genellikle sadece arka dişler yanaklara değer.",
            "Calculus": "Dişlerinizi fırçalamadığınızda plağın sertleşmesiyle oluşan sert birikim. Diş taşı olarak da bilinir.",
            "Canine": "Çenenin ortasından üçüncü diş. 4 tanedir. İnsandaki en uzun dişlerdir. Köpek dişi.",
            "Canker sore": "Ağızda sarı tabanlı ve kırmızı kenarlı ülserasyon. Travma veya herpes simpleks virüsü nedeniyle oluşabilir.",
            "Carcinogenic": "Kansere neden olan.",
            "Caries": "Çürüklerin (diş çürümesi) başka bir adı.",
            "Cariogenic": "Çürüğe neden olan.",
            "Cast": "Dişlerin modeli.",
            "Cavity": "Diş çürümesinin neden olduğu dişlerinizdeki küçük delik.",
            "Cementation": "Alet/protezin ilgili alana 'yapıştırılması' işlemi.",
            "Cementum": "Diş kökünü kaplayan kemiksi madde.",
            "Central": "Ağzınızın tam ortasındaki iki üst ve iki alt diş.",
            "Chlorhexidine": "Antimikrobiyal ajan. Jel ve gargara gibi birçok formda mevcuttur. Diş eti hastalıklarının kontrolünde etkili bir ajandır.",
            "Clasp": "Çıkarılabilir bölümlü protezden uzanan metal kol. Doğal diş yapısına tutunmaya yardımcı olur.",
            "Cold sore": "Dudakta ülser veya blister. Herpes simpleks'in bir formu.",
            "Composites": "Diş renginde restoratif materyaller.",
            "Cosmetic dentistry": "Genel diş hekimi tarafından gerçekleştirilen dişlerin renk ve şeklinin estetik iyileştirilmesi.",
            "Cross contamination": "Uygunsuz sterilizasyon prosedürleri, temiz olmayan aletler kullanımı yoluyla bakterilerin, virüslerin dolaylı olarak bir hastadan diğerine geçmesi.",
            "Cross-bite": "Üst ve alt çenenin anormal ısırma ilişkisi. Alt dişler üst dişlerden daha çok yanak/dudak tarafına hizalanır.",
            "Crown": "Bir diş üzerinde neredeyse bir 'kap' gibidir. Dişi diş etinin üzerinde kısmen veya tamamen kaplayarak işlevini ve görünümünü restore eder.",
            "Curettage": "Bakterileri çıkarmak için diş etlerinizin kazındığı periodontal prosedür.",
            "Cuspal": "Kanin, azı ve büyük azı dişlerinin çiğneme veya yırtma noktaları.",
            "Cuspid": "Yanal dişlerin hemen arkasındaki sivri dişler. Bu dişlerin bir sivri ucu (veya noktası) vardır. Köpek dişi."
        },
        "D-E": {
            "Decalcification": "Dişlerinizden kalsiyum kaybı. Bu dişlerinizi zayıflatır ve çürümeye daha duyarlı hale getirir.",
            "Decay": "Dişin çürümüş kısmı.",
            "Deciduous Teeth": "Süt dişleri.",
            "Dentin": "Minenin altında pulpa odası ve kök kanallarını içeren dişin kalsiyum kısmı.",
            "Dentistry": "Dişler, ağız boşluğu ve ilişkili yapılarla ilgili herhangi bir hastalığın tanı, önleme ve tedavisini içeren tıp dalı.",
            "Dentition": "Üst ve alt çenedeki dişlerin pozisyonu, tipi ve sayısı.",
            "Denture": "Eksik dişleri ve komşu yapılarını değiştirmek için yapay nesne. Farklı tedavi gereksinimlerini ve hasta tercihlerini karşılamak için birçok farklı protez türü vardır.",
            "Denturist": "Protez yapımında uzmanlaşmış kişi. Tanı koymaktan veya başka tedavi uygulamaktan sorumlu değildir.",
            "Desensitization": "Dişlerin hassasiyetini azaltmak için prosedür.",
            "Diagnosis": "Diş hastalığını tanımlama süreci.",
            "Diastema": "İki komşu diş arasındaki boşluk.",
            "Direct contamination": "Kirlilik veya mikroplarla doğrudan temas (örneğin, bir hastanın asistanın üzerine hapşırması).",
            "Disinfectant": "Cansız yüzeylere, örneğin sandalyelere, mikropları yok etmek için uygulanan kimyasal ajan.",
            "Disinfection": "Çoğu mikroorganizmayı yok eden ancak bakteriyel ve mikotik sporlar veya AIDS virüsü gibi yüksek dirençli formları yok etmeyen temizleme işlemi.",
            "Disposable materials": "Bir kez kullanılan ve atılan malzemeler (örn: eldivenler, kağıt önlükler, pamuk rulolar vb.).",
            "Distal": "Ağzın arkasına doğru. Örneğin, ilk premolar dişinin kanin dişine distal olduğu söylenebilir.",
            "Edentulous": "Dişsiz. Üst veya alt çeneden tüm dişler eksik olduğunda dişsiz olduğu söylenir.",
            "Enamel": "Dişlerinizin açıkta kalan kısmını kaplayan sert seramik.",
            "Endodontist": "Kök kanallarında ve dişlerinizdeki kök uçlarını veya sinirleri etkileyen hastalıkların tedavisinde uzmanlaşmış diş hekimi.",
            "Erupt, Eruption": "Yeni bir diş çıktığında, diş ağzınızda görebilmeniz için diş eti yüzeyini deldiğinde dişin sürdüğü söylenir.",
            "Excision": "Bir şeyi kesme eylemi.",
            "Exfoliate": "Düşmek (süt dişleriniz düşer ve daimi dişler boşluğa sürer).",
            "Extraoral": "Ağzınızın dışında. Örneğin, boyun pedleri ağzınızın dışına gittikleri için ekstraoral ürünler olarak adlandırılır."
        },
        "F-I": {
            "Filling": "Bir dişe işlevini ve görünümünü restore etmek için yerleştirilen restorasyon.",
            "Filtrum": "Burnun altındaki, üst dudağın hemen üzerindeki çukur veya girinti.",
            "First Bicuspid": "Köpek dişlerinin hemen arkasındaki dişler. Bu dişlerin iki tüberkülü (veya noktası) vardır.",
            "First Molar": "İkinci premolarların hemen arkasındaki dişler. Bu dişlerin dört tüberkülü olan düz bir yüzeyi vardır.",
            "Flipper": "Uzun süreli tedavi için bekleme süresinde eksik dişleri değiştirmek için geçici protez.",
            "Floss": "Temizlik için dişlerinizin arasına giren iplik/bant.",
            "Fluoride Treatment": "Jel veya gargara gibi florür ajanlarıyla tedavi edilen dişler. Diş çürümesini önlemeye yardımcı olur.",
            "Fluoride": "Dişleri güçlendirmek için su, jeller ve gargaralar gibi farklı formlara konulabilen bir flor bileşiği. Florür dişlerinizi sertleştirir ve diş çürümesini önler.",
            "Framework": "Sahte dişleri ve plastik ekleri desteklemek için çıkarılabilir kısmi protezin metal iskeleti.",
            "Frenum": "Dudaklarınızı, yanaklarınızı ve dilinizi ağzınıza bağlayan küçük pembe renkli deri parçaları.",
            "General dentist": "Tüm yaş gruplarındaki hastalar için hastaların ağız sağlığı ihtiyaçlarını karşılamak üzere tanı, tedavi, yönetim ve genel hizmet koordinasyonu sorumluluğunu üstlenen birincil bakım sağlayıcısı.",
            "Geriatric dentist": "Öncelikle yaşlı vatandaşları tedavi eden genel diş hekimi.",
            "Gingivae": "Diş etlerinizin başka bir adı.",
            "Gingival hypertrophy": "Zayıf ağız hijyeninin neden olduğu dişleri çevreleyen diş etinin anormal genişlemesi.",
            "Gingivitis": "Diş eti hastalığının en hafif şekli: kemiği içermeyen diş eti dokusunun geri dönüşümlü iltihabı. En erken belirti kanayan diş etidir.",
            "Gums": "Dişlerinizin etrafındaki pembe alanlar.",
            "Hemorrhage": "Kanama.",
            "Homeostasis": "Kanamayı durdurma.",
            "Impacted tooth": "Bir şekilde sıkışmış ve çıkamayan sürmemiş diş.",
            "Impaction": "Bir dişin normal olarak çıkamadığı veya başka bir diş veya kemiğin altında sıkışmış olduğu durum.",
            "Implant": "Eksik dişiniz için bir değiştirme. İmplant, çenenize kalıcı olarak takıldığı için köprüden farklıdır.",
            "Impression": "Tepsiye yüklenen jel benzeri malzeme ile alınan kalıp.",
            "Incisal": "Santral ve lateral dişlerinizin ısırma kenarı.",
            "Incisor": "Dört üst ve alt ön diş. Santral ve lateral dişlerin başka bir adı.",
            "Inlay": "Kayıp bir bulmaca gibi dişe simante edilen laboratuvarda üretilen restorasyon (genellikle altın, kompozit veya seramiktir).",
            "Interproximal": "İki komşu diş arasındaki boşluk.",
            "Intraoral": "Ağzınızın içinde. Örneğin, ortodontik lastikler ağzınıza girmek üzere tasarlandıkları için intraoral ürünler olarak adlandırılır.",
            "Irrigation": "Ağzınızı yıkamak ve artıkları temizlemek için bir solüsyon kullanma tekniği."
        },
        "J-N": {
            "Labial": "Dudaklarınızın yanındaki diş yüzeyi veya dudaklarınızın yanındaki diş yüzeylerine monte edilen şeyler.",
            "Lateral": "Santrallere hemen bitişik dişler.",
            "Lingual": "Dilinizin yanındaki diş yüzeyi veya dilinizin yanındaki diş yüzeylerine monte edilen şeyler.",
            "Malocclusion": "Dişlerin ve/veya çenelerin yanlış hizalanması.",
            "Mandible": "Alt çeneniz.",
            "Mandibular": "Alt çenenize ait.",
            "Masticate": "Yiyeceğinizi çiğnemek ve yiyeceği tükürükle karıştırmak.",
            "Maxilla": "Üst çeneniz.",
            "Maxillary": "Üst çenenize ait.",
            "Mesial": "İleri veya ön. Örneğin, köpek dişiniz premolar dişinize mesialdir.",
            "Microair abrasion": "Çürümüş alanı kesmek için yüzeye küçük alüminyum oksit partikülleri ileten minyatür kum püskürtücüye benzeyen bir alet kullanan matkapçsız teknik.",
            "Midline": "Burnunuza dik olarak ağzınızın tam merkezinden geçen düzlem.",
            "Mixed dentition": "Hem süt hem de kalıcı dişlerin mevcut olduğu durum.",
            "Molar": "Ağzın her iki tarafında en sondaki 3 üst ve alt diş.",
            "Mouthguard": "Ağızda takılacak cihaz. Tasarımına bağlı olarak, diş gıcırdatma veya spor olayları sırasında dişlerde ve/veya çenede yaralanmayı önler.",
            "Nightguard": "Gece takılan ağız koruyucu.",
            "Numerical notation for teeth": "Dişler için sayısal gösterim Palmer gösterimine alternatiftir. Bu gösterimde, santraller 1'ler, lateraller 2'ler, köpek dişleri 3'ler olarak belirtilir."
        },
        "O": {
            "Occlusal plane": "Üst ve alt dişlerin birleştiği hayali yüzey.",
            "Occlusal radiograph": "Precision x-ray tutucu olmadan çekilen tek röntgen. Bu prosedür için röntgen filmi büyük yulaf ezmesi kurabiyesi gibi şekillendirilmiştir.",
            "Occlusal surface": "Dişin çiğneme yüzeyi.",
            "Occlusal": "Azı ve büyük azı dişlerinin çiğneme veya öğütme yüzeyi.",
            "Occlusion": "Üst ve alt dişlerin birlikte kapanma şekli.",
            "Onlay": "Dişin tüm ısırma yüzeyini kaplayan restorasyon.",
            "Open bite": "Üst dişlerin karşıt alt dişlerle temas kuramadığı durum.",
            "Oral and maxillofacial surgeon": "Ağız ve çenelerin hastalıklarını, yaralanmalarını ve kusurlarını tedavi eder ve cerrahi olarak düzeltir.",
            "Oral pathologist": "Kanser gibi şüpheli anormalliklerin kanıtı için ağız dokularını inceler.",
            "Oral": "Ağza ait.",
            "Orthodontics": "Diş hekimliğinde dişlerin ısırma anormallikleri veya yüz düzensizliklerinin tanısı, önlenmesi ve tedavisi ile ilgilenen özel alan.",
            "Osteoblasts": "Dişlerin ve kemiklerin büyümesine ve gelişmesine yardımcı olan hücreler.",
            "Osteoclasts": "Kemiklerdeki yuvaları oluşturmaya yardımcı olan hücreler.",
            "Overbite": "Birlikte kapandıklarında üst ve alt dişlerin üst üste binmesi.",
            "Overhang": "Dolgu malzemesinin kavite sınırının ötesine sarkan kısmı.",
            "Palate": "Ağzın tavanı.",
            "Panoramic radiograph": "Üst ve alt çene ve ilişkili yapıların geniş görüntüsünü elde etmek için bir röntgen filmi.",
            "Pathogens": "Birçok farklı yerde (örn. hava, toz, tezgah yüzeyleri, vücut vb.) bulunabilen hastalık yapan organizmalar.",
            "Pathology": "Anormal (hastalıklı) doku koşullarının incelenmesi.",
            "Pediatric dentist": "Doğumdan ergenliğe kadar çocuklar için tedavi ve bakım sağlar.",
            "Pedodontist": "Çocukların dişlerinin tedavisinde uzmanlaşmış diş hekimi.",
            "Perforation": "Bir diş veya başka bir ağız yapısındaki açıklık.",
            "Periapical": "Diş kökünün dibinin çevresi.",
            "Periodontal disease": "Tedavi edilmezse çene kemiğinin ve dişlerin bozulmasına ve düşmesine neden olabilen diş etlerinin iltihaplanması ve tahrişi.",
            "Periodontal": "Diş etlerinizdeki dişinizin bölümü, dişi destek birimlerine sabitler.",
            "Periodontics": "Dişlerin destek biriminin tanısı, önlenmesi ve tedavisini içeren diş hekimliği uzmanlığı.",
            "Periodontist": "Diş etlerinizin hastalıklarının tedavisinde uzmanlaşmış, özellikle periodontal hastalık olmak üzere dişleri destekleyen ve çevreleyen dokuların hastalıklarını teşhis eden ve tedavi eden diş hekimi.",
            "Permanent teeth": "Yetişkin dişleri. İlk kalıcı diş genellikle 6 yaşlarında gelir.",
            "Pin": "Çivi benzeri metal parça. Genellikle dolgunun daha iyi tutunması için kullanılır.",
            "Plaque": "Diş çürümesine neden olan asitler ve bakteriler içeren renksiz, kokusuz, yapışkan madde.",
            "Polish": "Diş veya dolgu veya diğer protezi pürüzsüz ve parlak yapma işlemi.",
            "Pontic": "Eksik dişi değiştirmek için bir köprü veya protezdeki sahte diş.",
            "Porcelain veneers": "Dişin ön yüzüne yapıştırılan ultra ince seramik malzeme kabukları.",
            "Post": "Metal veya karbon gibi farklı malzemelerle yapılabilen büyük pin. İşlevi genellikle bir diş üzerinde büyük bir yapıyı desteklemektir.",
            "Posterior Teeth": "Azı ve büyük azı dişleriniz. Bunlar ağzınızın arkasındaki dişlerdir.",
            "Posterior": "Ağzınızın arkasına veya arka dişlerinize ait şeyleri tanımlamak için kullanılan sıfat.",
            "Pre-authorization": "Herhangi bir eylem (tedavi) gerçekleştirilmeden önce belirli otoriteden (genellikle diş hekimliğinde bir sigorta şirketi) onay.",
            "Pre-medication": "Tedaviden önce alınması gereken ilaç.",
            "Premolar": "Molar dişin önünde bulunan iki diş.",
            "Prescription": "Bir hasta için bir ilacın türü, miktarı ve kullanım talimatı ile ilgili (bir doktordan eczacıya) yazılı beyan.",
            "Primary teeth": "Gelen ilk diş seti. Birincil dişlere 'süt dişleri' veya süt dişleri de denir.",
            "Prophylaxis/prophy": "Diş cilalama prosedürü. Aynı zamanda hastalıkların önlenmesi anlamına da gelir.",
            "Prosthesis": "Eksik dişleri ve ilişkili yapılarını değiştirmek için yapay parça.",
            "Prosthodontics": "Eksik dişleri ve ilişkili yapılarını değiştirmek için yapay parçaların tanısını, tedavi planlamasını ve üretimini içeren diş hekimliği uzmanlığı.",
            "Prosthodontist": "Protezler gibi eksik dişleri ve diğer ağız yapılarını değiştirerek ağız işlevini restore etmek ve sürdürmek için tasarlanmış yapay cihazlar oluşturur.",
            "Proximal": "Bir sonraki dişe dokunan dişlerin yüzeylerini ifade eder.",
            "Public health dentist": "Tüm toplulukların diş sağlığı ihtiyaçlarıyla ilgilenir ve istatistikleri derleyip analiz ederek büyük ölçekli önleme ve diş bakımı programları tasarlayabilir.",
            "Pulp canal": "Pulpa odasının başka bir adı.",
            "Pulp chamber": "Sinir hücrelerini ve kan damarlarını içeren dişinizin en iç kısmı.",
            "Pulp": "Bir dişin en iç kısmı. Diş içinde sinirler ve kan damarları içerir.",
            "Pulpectomy": "Bir diş içindeki tüm pulpanın çıkarılması.",
            "Pulpotomy": "Bir diş içindeki pulpanın üst kısmının çıkarılması."
        },
        "Q-R": {
            "Quadrants": "Ağzınızın dört bölümü, yani sol üst, sağ üst, sol alt ve sağ alt.",
            "Radiograph": "Röntgenin başka bir adı.",
            "Radiosurgy": "Basınçsız, kansız bir kesi üretmek için radyo dalgalarını kullanan cerrahi teknik; beyazlatma ajanlarını ısıtmak için de kullanılabilir.",
            "Recall": "Düzenli kontrol ve diş temizliği randevusu.",
            "Recementation": "Alet/protezi ilişkili alana geri 'yapıştırma' işlemi.",
            "Resin": "Bağlama, restoratif ve değiştirme prosedürlerinde kullanılan plastik malzeme.",
            "Restoration": "Bir dişin veya ağızdaki bir alanın normal işlevini restore etmek için diş hekiminin kullandığı öğe. Dolgu, kron, köprü vb. olabilir.",
            "Restorative dentistry": "Genel diş hekimleri tarafından gerçekleştirilen, eksik, hasarlı veya hastalıklı dişleri normal form ve işleve restore etme süreci.",
            "Retainer": "Ortodontik tedavide dişlerin çenedeki pozisyonunu korumak için kullanılan cihaz.",
            "Retreatment": "Kök kanal tedavisini tekrarlama işlemi.",
            "Root canal treatment": "Diş içindeki kök kanalı için bir tedavi.",
            "Root canal": "Ağır çürümüş bir dişin sinirinin dişten çıkarıldığı ve dolgu materyaliyle değiştirildiği prosedür.",
            "Root planning": "Dişlerin kök alanında temizleme eylemi.",
            "Root": "Diş etlerinizdeki dişinizin bölümü, dişi destek birimlerine sabitler.",
            "Rubber dam": "Dişlerin etrafına oturan kauçuk tabaka. Tedavi alanını ağız boşluğunun geri kalanından izole eder.",
            "Sagittal plane": "Ağzı iki yarıya (sol ve sağ) bölen uzunlamasına dikey düzlem.",
            "Sanitization": "Mikropları 'güvenli' bir seviyeye düşüren temizleme işlemi.",
            "Scaling": "Diş eti çizgisinin altındaki dişlerin temizlenmesi eylemi.",
            "Sealant": "Çürük önlemek için bir dişteki olukları ve çukurları kaplayan ince plastik benzeri malzeme tabakası.",
            "Second bicuspid": "İlk premolarların hemen arkasındaki dişler. Bu dişlerin de iki tüberkülü vardır.",
            "Second molar": "İlkinin hemen arkasındaki dişler. Bu dişlerin de dört tüberkülü olan düz bir yüzeyi vardır.",
            "Secondary teeth": "Kalıcı dişleriniz (örn. gelen ikinci diş grubu).",
            "Sedation": "Bir hastayı sakinleştirmek için ilaç kullanımı.",
            "Space maintainer": "Ağzınızda bir boşluğu korumak için kullanılan alet. Süt dişlerinizden birini kaybettiğinizde boşluk koruyucu kullanırsınız.",
            "Special patient": "Belirli diş bakımı ihtiyaçları gerektiren engellilik yaşayan kişi.",
            "Splint": "Hareketli bir parçanın hareketini önlemek için alet veya materyal.",
            "Sterilization": "Tıbbi malzemenin tüm olası mikropları ve diğer yaşam formlarını ortadan kaldırmak için işleme tabi tutulduğu bir süreç.",
            "Supernumerary teeth": "Bazı insanlarda fazladan dişler vardır. Bunlara 'süpernümerer dişler' denir.",
            "Tartar": "Diş taşının başka bir adı.",
            "Temporomandibular joint (TMJ)": "İki çeneyi birbirine bağlayan eklem.",
            "Third Molar": "İkinci molarların hemen arkasındaki dişler. Bu dişlerin de dört tüberkülü olan düz bir yüzeyi vardır. Yirmi yaş dişleri.",
            "TMD": "Temporomandibular bozukluk; çene kilitlenmesi, sık baş ağrıları, ağrılı çene kasları ve çenenin ağrılı tıklaması gibi temporomandibular eklem ile ilgili problemler.",
            "TMJ": "Temporomandibular eklem' için bir kısaltma. Temporomandibular eklem, alt çenenizin kafatasınıza bağlandığı eklemdir.",
            "Torus": "Kemik üzerinde bir çıkıntı. Genellikle ağzın tavanında veya alt çenedeki premolar alanı çevresinde gelişir.",
            "Treatment card": "Tedavi ilerlemenizi kaydetmek için kullanılan bir kağıt veya özel dizin kartı."
        },
        "U-Z": {
            "Universal numerical notation for teeth": "Evrensel sayısal gösterim, dişler için alternatif bir sayısal gösterimdir. Bu gösterimde, sağ üst üçüncü molarınız diş#1 olarak belirtilir.",
            "Veneer": "Dişin ön yüzüne yapışan diş renginde malzeme tabakası (porselen, kompozit veya seramik olabilir). Genellikle dişin daha iyi görünümü içindir.",
            "Wisdom tooth": "Üçüncü molar için başka bir ad. Çenenin ortasından sekizinci (aynı zamanda son diş) diş.",
            "Xerostomia": "Ağız kuruluğu."
        },
        "0-999": {
            "12 year molar": "İkinci molarınız için başka bir ad.",
            "6 year molar": "İlk molarınız için başka bir ad."
        }
    }

    # Arama veya filtreleme
    def display_terms(terms_dict):
        if not terms_dict:
            st.warning("Sonuç bulunamadı.")
            return

        for term, definition in sorted(terms_dict.items()):
            with st.expander(f"**{term}**"):
                st.write(definition)

    # Arama yapıldıysa
    if search_term:
        search_results = {}
        search_lower = search_term.lower()
        for category in glossary.values():
            for term, definition in category.items():
                if search_lower in term.lower() or search_lower in definition.lower():
                    search_results[term] = definition
        
        if search_results:
            st.success(f"**{len(search_results)}** sonuç bulundu")
            display_terms(search_results)
        else:
            st.warning("Arama sonucu bulunamadı. Başka bir terim deneyin.")
    
    # Harf seçimi yapıldıysa
    elif letter == "Tümü":
        st.info(f"Toplam **{sum(len(cat) for cat in glossary.values())}** terim")
        for cat_name, terms in glossary.items():
            st.markdown(f"### 📌 {cat_name}")
            display_terms(terms)
    else:
        if letter in glossary:
            st.info(f"**{len(glossary[letter])}** terim gösteriliyor")
            display_terms(glossary[letter])

def show_contact():
    st.title("📧 İletişim & Geri Bildirim")
    st.markdown("Proje hakkında öneri ve görüşlerinizi bizimle paylaşın.")

    with st.form("contact_form"):
        name = st.text_input("Adınız Soyadınız")
        email = st.text_input("E-posta Adresiniz")
        subject = st.selectbox("Konu", ["Genel Geri Bildirim", "Hata Bildirimi", "Öneri", "Diğer"])
        message = st.text_area("Mesajınız")

        submitted = st.form_submit_button("Gönder")

        if submitted:
            if not name or not email or not message:
                st.error("Lütfen tüm alanları doldurunuz.")
            else:
                st.success("✅ Mesajınız başarıyla alındı! Geri bildiriminiz için teşekkür ederiz.")
                st.info("Not: Bu bir demo formudur, mesajınız şu anda veritabanına kaydedilmemiştir.")

    st.markdown("---")
    st.markdown("### 📬 Diğer İletişim Kanalları")
    st.markdown("""
    - **E-posta:** iletisim@ornek-dis-fakultesi.edu.tr
    - **Adres:** Üsküdar Üniversitesi Diş Hekimliği Fakültesi
    """)

def main():
    # Sidebar Logo ve Başlık
    st.sidebar.title("🦷 3D Anatomi")
    st.sidebar.markdown("---")

    # Navigasyon
    selected_page = st.sidebar.radio(
        "Menü",
        ["Anasayfa", "3D Modeller", "Anatomi Kütüphanesi", "Terminoloji Sözlüğü", "İletişim"]
    )

    st.sidebar.markdown("---")

    if selected_page == "Anasayfa":
        st.title("🦷 3D Diş ve Ağız Anatomisi")
        st.markdown("### 🎓 Üsküdar Üniversitesi Diş Hekimliği Öğrencileri İçin")
        st.markdown("İnteraktif 3D modeller ile anatomi öğren")
        st.info("👈 Soldaki menüden istediğiniz bölümü seçerek başlayın.")
        st.image("https://images.unsplash.com/photo-1588776814546-1ffcf47267a5?q=80&w=1000&auto=format&fit=crop", caption="Diş Anatomisi")

    elif selected_page == "3D Modeller":
        show_models()

    elif selected_page == "Anatomi Kütüphanesi":
        show_library()

    elif selected_page == "Terminoloji Sözlüğü":
        show_glossary()

    elif selected_page == "İletişim":
        show_contact()

    # Footer
    st.markdown("---")
    st.markdown(
        "<p style='text-align: center; color: #666; font-size: 0.9rem; padding: 1rem;'>"
        "💻 <b>Mahir Yusuf Açan</b> tarafından geliştirildi"
        "</p>", 
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
