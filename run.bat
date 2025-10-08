@echo off
REM 3D Diş Anatomisi Uygulaması Başlatıcı

echo 🦷 3D Diş Anatomisi Uygulaması Başlatılıyor...
echo.

REM Gerekli paketleri kontrol et
pip show streamlit >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Streamlit bulunamadı. Yükleniyor...
    pip install -r requirements.txt
)

echo ✅ Gereksinimler kontrol edildi
echo.
echo 🚀 Uygulama başlatılıyor...
echo 📱 Tarayıcınızda otomatik olarak açılacak: http://localhost:8501
echo.
echo ⚠️  Uygulamayı durdurmak için: Ctrl+C
echo.

REM Streamlit uygulamasını başlat
streamlit run app.py
