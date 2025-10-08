#!/bin/bash

# 3D Diş Anatomisi Uygulaması Başlatıcı

echo "🦷 3D Diş Anatomisi Uygulaması Başlatılıyor..."
echo ""

# Gerekli paketleri kontrol et
if ! command -v streamlit &> /dev/null
then
    echo "⚠️  Streamlit bulunamadı. Yükleniyor..."
    pip install -r requirements.txt
fi

echo "✅ Gereksinimler kontrol edildi"
echo ""
echo "🚀 Uygulama başlatılıyor..."
echo "📱 Tarayıcınızda otomatik olarak açılacak: http://localhost:8501"
echo ""
echo "⚠️  Uygulamayı durdurmak için: Ctrl+C"
echo ""

# Streamlit uygulamasını başlat
streamlit run app.py
