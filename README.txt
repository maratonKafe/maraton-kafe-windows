MARATON KAFE - WINDOWS EXE PROJESI

PROJE DOSYALARI
- index.html: Mevcut MARATON KAFE arayuzu
- main.py: HTML arayuzunu kendi Windows penceresinde acan Python kabugu
- requirements.txt: Gerekli Python paketleri
- .github/workflows/build-windows.yml: GitHub Actions ile Windows EXE derleme gorevi

GITHUB'A YUKLEME
1. ZIP dosyasini telefonda cikart.
2. GitHub'da yeni bir repository (depo) olustur. Ornegin: maraton-kafe-windows
3. ZIP'ten cikan DOSYALARIN TAMAMINI depo ana dizinine yukle. .github klasorunu ve icindeki workflows klasorunu da koru.
4. Dosyalari main dalina kaydet.
5. Depoda Actions sekmesine gir. "Build MARATON KAFE for Windows" gorevini sec.
6. "Run workflow" ile derlemeyi baslat.
7. Islem yesil tikla tamamlaninca calismanin altindaki Artifacts bolumunden MARATON-KAFE-Windows-EXE dosyasini indir.
8. ZIP'i cikartip MARATON_KAFE.exe dosyasini Windows masaustune kopyala.

NOTLAR
- Bu proje Windows 10/11 x64 icin hazirlanmistir.
- EXE ilk acilista Windows SmartScreen uyarisiyla karsilasabilir; dosyayi yalnizca kendi GitHub deponuzdan indirdiginizden emin olun.
- Uygulama verileri Windows kullanici profilinde %LOCALAPPDATA%\\MARATON_KAFE altinda saklanir.
- Uygulamanin oda ekrani ozelligi yeni pencere acmaya calisir; WebEngine davranisi Windows'ta ayrica test edilmelidir.
- Bu ilk derleme paketi; gercek Windows bilgisayarda oda, odeme, ses, yedekleme ve ikinci ekran ozellikleri test edilmeden isletmede kullanilmamalidir.
