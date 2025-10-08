# 🦷 3D Diş ve Ağız Anatomisi

## 🎓 Üsküdar Üniversitesi Diş Hekimliği Öğrencileri İçin

İnteraktif 3D dental anatomi modelleri ile öğrenme platformu. Streamlit ile geliştirilmiş, Dundee Üniversitesi'nin profesyonel 3D dental modellerini içeren eğitim amaçlı web uygulaması.

## 📋 Özellikler

### 🦷 3D Diş Modelleri
- **7 Profesyonel Koleksiyon**
  - Permanent Teeth (Daimi Dişler) - 32 model
  - Pulp Chamber Morphology (Pulpa Odası) - 32 model
  - Primary Dentition (Süt Dişleri) - 20 model
  - Dundee Tooth Morphology - 25+ model
  - Skull (Kafatası) - 15+ model
  - Temporomandibular Joint (TMJ) - 12+ model
  - Muscles of Mastication - 8+ model

### 🎯 İnteraktif 3D Görüntüleme
  - 360° döndürme
  - Yakınlaştırma/uzaklaştırma
  - Fullscreen modu
  - VR/AR desteği

### � Dental Terminoloji Sözlüğü
  - 250+ dental terim ve tanım
  - Türkçe açıklamalar
  - Alfabetik kategoriler (A-Z)
  - Gelişmiş arama özelliği
  - Hem terim hem de tanım içinde arama

### 📚 Anatomi Kütüphanesi
  - Eğitim materyalleri (yakında)
  - İnteraktif quizler (yakında)
  - Karşılaştırmalı modeller (yakında)

## 🚀 Kurulum

### 1. Gereksinimler

- Python 3.8+
- pip (Python paket yöneticisi)

### 2. Kurulum Adımları

```bash
# Depoyu klonlayın veya indirin
cd 3dprojesi

# Gerekli paketleri yükleyin
pip install -r requirements.txt

# Uygulamayı başlatın
streamlit run app.py
```

### 3. macOS/Linux için Script

```bash
chmod +x run.sh
./run.sh
```

### 4. Windows için Script

```cmd
run.bat
```

## 📖 Kullanım

1. Uygulama otomatik olarak tarayıcınızda açılacaktır (varsayılan: http://localhost:8501)
2. **3D Modeller** sekmesinden koleksiyon seçin
3. 3D modeli fareyle döndürün, yakınlaştırın
4. **Terminoloji Sözlüğü** sekmesinden dental terimleri arayın
5. Fullscreen modu için alt sağdaki ikona tıklayın

### 🖱️ Kontroller

- **Sol tık + sürükle**: Modeli döndür
- **Mouse scroll**: Yakınlaştır/uzaklaştır
- **Sağ tık + sürükle**: Modeli kaydır
- **Reset ikonu (🔄)**: Görünümü sıfırla

## 🎯 Ekran Görüntüleri

### Ana Sayfa
- 3D Diş Modelleri koleksiyonu
- İnteraktif 3D görüntüleyici
- 7 farklı profesyonel koleksiyon

### Terminoloji Sözlüğü
- 250+ dental terim
- Arama özelliği
- Alfabetik kategoriler

## 🎓 Model Kaynağı

Tüm 3D modeller [University of Dundee, School of Dentistry](https://sketchfab.com/DundeeDental) tarafından Sketchfab'da paylaşılmıştır.

### Lisans

Modeller eğitim amaçlı kullanım için CC BY lisansı altındadır. Detaylı bilgi için Sketchfab model sayfalarını ziyaret edin.

## 🛠️ Teknik Detaylar

- **Framework**: Streamlit 1.28+
- **3D Viewer**: Sketchfab Embed API
- **Python Version**: 3.8+
- **Deployment**: Streamlit Cloud ready

## 🚀 Deployment

### Streamlit Cloud'a Deploy
1. GitHub'a yükleyin
2. [Streamlit Cloud](https://streamlit.io/cloud) hesabı oluşturun
3. Repository'yi bağlayın
4. Deploy edin

## �‍💻 Geliştirici

💻 **Mahir Yusuf Açan** tarafından geliştirildi
- 🎓 Üsküdar Üniversitesi Diş Hekimliği öğrencileri için hazırlanmıştır

## 🤝 Katkıda Bulunma

Katkılarınızı bekliyoruz! Pull request göndermekten çekinmeyin.

1. Fork edin
2. Feature branch oluşturun (`git checkout -b feature/AmazingFeature`)
3. Commit edin (`git commit -m 'Add some AmazingFeature'`)
4. Push edin (`git push origin feature/AmazingFeature`)
5. Pull Request açın

## 📧 İletişim

Sorularınız için GitHub issues kullanabilirsiniz.

## 🐛 Sorun Bildirimi

Herhangi bir sorunla karşılaşırsanız:

1. Tarayıcı konsolunu kontrol edin
2. İnternet bağlantınızı kontrol edin
3. Streamlit versiyonunu kontrol edin: `streamlit --version`
4. Uygulamayı yeniden başlatın: `Ctrl+C` sonra `streamlit run app.py`

---

⭐ Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!

## 📚 Kaynaklar

- [Streamlit Dokümantasyonu](https://docs.streamlit.io)
- [Sketchfab API](https://sketchfab.com/developers)
- [Dundee Dental Models](https://sketchfab.com/DundeeDental)

---

⭐ Bu projeyi beğendiyseniz, yıldız vermeyi unutmayın!
