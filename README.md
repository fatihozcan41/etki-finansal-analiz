# etki-finansal-analiz
# Etki Finansal Analiz Platformu

Bu proje, Excel dosyalarından gelir-gider verilerini okuyup analiz eden ve görselleştiren bir web uygulamasıdır.

## Nasıl Çalıştırılır?

Bu projeyi çalıştırmanın iki yolu vardır:

### 1. Yöntem: Python ile Yerel Sunucu Başlatma (Tavsiye Edilen)

Bu yöntem, tarayıcı güvenlik kısıtlamaları olmadan en stabil çalışma yoludur.

1.  Bilgisayarınızda Python'un yüklü olduğundan emin olun.
2.  Tüm proje dosyalarını (`index.html`, `server.py`, `README.md`) aynı klasörün içine koyun.
3.  Komut istemini (Terminal veya CMD) açın ve `cd` komutu ile bu klasörün içine gidin.
4.  Aşağıdaki komutu çalıştırın:
    ```bash
    python server.py
    ```
    (Eğer bu komut çalışmazsa `python3 server.py` deneyin)

5.  Tarayıcınızı açın ve `http://localhost:8000` adresine gidin. Uygulama açılacaktır.

### 2. Yöntem: Doğrudan HTML Dosyasını Açmak

1.  `index.html` dosyasına çift tıklayarak doğrudan tarayıcınızda açabilirsiniz.
2.  **Not:** Bazı tarayıcılar güvenlik nedeniyle yerel dosya yüklemelerinde kısıtlamalar uygulayabilir. Eğer dosya yüklemede sorun yaşarsanız, 1. Yöntem'i kullanmanız tavsiye edilir.

### GitHub Pages ile Yayınlama

Bu projeyi internet üzerinden erişilebilir hale getirmek için GitHub Pages kullanabilirsiniz.

1.  Bu klasörün içeriğini bir GitHub repositorisine yükleyin.
2.  Repositorinizin "Settings" -> "Pages" bölümüne gidin.
3.  "Source" olarak "Deploy from a branch" seçeneğini ve branch olarak `main` (veya kodunuzun olduğu branch) seçin.
4.  Kaydettikten bir süre sonra, GitHub size projenizin yayınlandığı bir URL verecektir. Bu URL üzerinden uygulamaya erişebilirsiniz. (Bu yöntem için `server.py` dosyasına ihtiyaç yoktur).
