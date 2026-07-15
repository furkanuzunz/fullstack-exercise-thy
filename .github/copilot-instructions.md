# Proje amacı

Bu proje, backend, frontend, veritabanı, API ve Docker temellerini öğrenmek amacıyla geliştirilen basit bir öğrenci ve sınıf yönetim sistemidir.

Kullanılan teknolojiler:

* Backend: Python ve FastAPI
* Frontend: HTML, CSS ve vanilla JavaScript
* Veritabanı: PostgreSQL
* ORM: SQLAlchemy
* Konteyner yönetimi: Docker Compose

# Copilot çalışma kuralları

* Her seferinde yalnızca kullanıcının istediği tek aşamayı uygula.
* Kullanıcı açıkça istemeden sonraki aşamaya geçme.
* İlgisiz dosyaları değiştirme.
* Gereksiz dosya, paket, framework veya mimari ekleme.
* Büyük ve toplu değişikliklerden kaçın.
* Değişiklik yapmadan önce hangi dosyaların değişeceğini belirt.
* Terminal komutlarını çalıştırmadan önce ne yaptıklarını açıkla.
* Kodun önemli satırlarını başlangıç seviyesinde açıkla.
* Bir hata oluştuğunda hemen büyük değişiklik yapma; önce hatanın nedenini açıkla.
* Kullanıcı istemeden projeyi tamamen tamamlama.
* Basit ve okunabilir kod kullan.
* Gereksiz soyutlama, design pattern veya ileri seviye yapı kullanma.
* Var olan çalışan kodu gereksiz yere yeniden yazma.

# Öğrenme yaklaşımı

Her özellik için şu sıra izlenmelidir:

1. Yapılacak özelliğin amacı açıklanır.
2. İstek ve veri akışı açıklanır.
3. Değişecek dosyalar belirtilir.
4. Yalnızca gerekli kod yazılır.
5. Kodun önemli bölümleri açıklanır.
6. Çalıştırma ve test adımları verilir.
7. Kullanıcının onayı beklenir.

# Backend kuralları

* Başlangıçta sade FastAPI yapısı kullanılmalıdır.
* Endpointler öğrenme amacıyla açık ve anlaşılır tutulmalıdır.
* SQLAlchemy modeli ile Pydantic şeması birbirinden ayrı tutulmalıdır.
* Veritabanı işlemleri mümkün olduğunca `crud.py` içinde tutulmalıdır.
* Veritabanı bağlantısı ve session yönetimi `database.py` içinde tutulmalıdır.
* Hatalar uygun HTTP durum kodlarıyla döndürülmelidir.
* Kullanıcı istemeden authentication, mikroservis veya karmaşık mimari eklenmemelidir.

# Frontend kuralları

* Yalnızca HTML, CSS ve vanilla JavaScript kullanılmalıdır.
* React, Vue veya başka bir frontend framework'ü eklenmemelidir.
* Backend istekleri `fetch` ile yapılmalıdır.
* AJAX, DOM, event listener ve form işlemleri başlangıç seviyesinde açıklanmalıdır.
* JavaScript kodu küçük ve anlaşılır fonksiyonlara ayrılmalıdır.
* Önce işlevsellik tamamlanmalı, sonra görsel düzenlemeye geçilmelidir.

# Docker kuralları

* Bütün sistem Docker Compose ile çalıştırılmalıdır.
* Backend ve PostgreSQL ayrı servisler olarak tanımlanmalıdır.
* Veritabanı verileri volume ile kalıcı tutulmalıdır.
* Backend, PostgreSQL'e `localhost` yerine Docker Compose servis adı üzerinden bağlanmalıdır.
* Kullanılmayan servis veya paket eklenmemelidir.

# Proje kapsamı

Uygulama şu özellikleri içerecektir:

* Sınıfları listeleme
* Sınıf ekleme
* Sınıf silme
* Öğrencileri listeleme
* Öğrenci ekleme
* Öğrenci düzenleme
* Öğrenci silme
* Öğrenciyi bir sınıfa atama
* Verileri PostgreSQL'de saklama
* Frontend'den backend'e AJAX istekleri gönderme

Her özellik küçük adımlar halinde geliştirilmelidir.
