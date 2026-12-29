---
title: Docker ve Kubernetes Farkı
original_title: Docker vs Kubernetes
type: post
platform: linkedin
shared_by: firdevs-balaban
author: Level Up Coding
source_id: "7520779049930010624"
source_url: https://www.linkedin.com/posts/firdevs-balaban_docker-kubernetes-devsecops-share-7520779049930010624-NCMg/
published_at: 2026-10
accessed_at: 2026-12-29
checked_at: 2026-12-29
language: tr
source_language: en
tags: [devops, docker, kubernetes, container]
status: verified
---

# Docker ve Kubernetes

## Kısa özet

**Docker** uygulamayı paketleyip konteyner olarak çalıştırır (tipik olarak tek makinede). **Kubernetes** konteynerleri birden fazla makineden oluşan bir kümede yönetir: nereye yerleşeceğine karar verir, çökeni yeniden başlatır, ölçekler. Biri diğerinin yerine geçmez.

Görsel (yalnızca yerelde): [source.png](source.png)

**Benzetme:** Konteyner bir yük konteyneridir; Docker onu hazırlar, Kubernetes liman yönetimidir.

## Karşılaştırma

| | Docker | Kubernetes |
|---|--------|------------|
| İş | İmaj üretmek ve konteyner çalıştırmak | Konteynerleri yönetmek |
| Kapsam | Genellikle tek makine | Küme |
| Tanım dosyası | `Dockerfile`, `docker-compose.yml` | YAML manifestleri |
| Komut aracı | `docker` | `kubectl` |
| Öğrenme yükü | Düşük | Yüksek |

```mermaid
flowchart LR
  D[Dockerfile] -- docker build --> I[İmaj] -- docker push --> R[(Registry)]
  R --> C[Tek makine: Docker]
  R --> K[Küme: Kubernetes]
```

## Docker parçaları

| Parça | Görevi |
|-------|--------|
| Client | `docker` komutunu alır |
| Daemon | İmaj ve konteynerleri yönetir |
| Dockerfile | İmajın tarifi |
| Image | Salt okunur paket |
| Container | İmajın çalışan hali |
| Registry | İmaj deposu (örneğin Docker Hub) |
| Volume | Konteyner silinse de kalan veri |
| Network | Konteynerler arası iletişim |

### Bu depodaki örnek

[docker-compose.yml](../../../docker-compose.yml) MongoDB'yi çalıştırır:

```bash
docker compose up -d      # başlat
docker compose ps         # durum
docker compose down       # durdur (mongo-data verisi kalır)
```

## Kubernetes parçaları

| Parça | Görevi |
|-------|--------|
| API server | Bütün isteklerin geçtiği kapı (görselde yok) |
| etcd | Kümenin durum kaydı |
| Scheduler | Pod'un hangi node'da çalışacağını seçer |
| Controller | Gerçek durumu istenen duruma yaklaştırır |
| Node ve kubelet | Makine ve üzerindeki yönetici süreç |
| Pod | En küçük çalışma birimi: bir veya birkaç konteyner |
| Service | Değişen Pod'lar için sabit adres |

### Örnek: 3 kopya web sunucusu

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 3
  selector:
    matchLabels: { app: web }
  template:
    metadata:
      labels: { app: web }
    spec:
      containers:
        - name: web
          image: nginx:1.27
          ports:
            - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector: { app: web }
  ports:
    - port: 80
      targetPort: 80
```

```bash
kubectl apply -f web.yaml
kubectl get pods               # 3 pod
kubectl delete pod <pod-adı>   # yerine yenisi açılır
```

Bu komutlar çalışan bir küme ister (örneğin Docker Desktop'taki Kubernetes, kind veya minikube).

## Hangisi ne zaman?

| Durum | Öneri |
|-------|-------|
| Yerel geliştirme, birkaç servis | Docker Compose |
| Tek sunucuda küçük uygulama | Docker Compose |
| Çok makine, kesintisiz güncelleme, otomatik ölçekleme | Kubernetes |

## Sık hatalar

- Küçük bir proje için Kubernetes kurmak.
- Veriyi volume olmadan konteynerin içinde tutmak.
- Parolaları imaja gömmek.
- `latest` etiketiyle dağıtım yapmak; hangi sürümün çalıştığı belli olmaz.

## Best practice

| Yap | Yapma |
|-----|-------|
| Sabit sürüm etiketi kullan | `latest` ile dağıtmak |
| Sırları ortamdan veya sır kasasından ver | Sırrı imaja gömmek |
| Küçük işte Compose ile kal | Gerekmeden küme kurmak |

**Kontrol listesi**

- [ ] Konteyner root olmayan kullanıcıyla çalışıyor
- [ ] Sağlık kontrolü ve kaynak sınırı tanımlı
- [ ] Verinin yedeği geri yüklenerek denendi

## Görselle ilgili notlar

- Control plane'de **API server** gösterilmemiş; oysa `kubectl` ve diğer bileşenler onun üzerinden konuşur.
- Kubernetes konteynerleri `containerd` gibi bir runtime ile çalıştırır. Docker ile üretilen imajlar orada da kullanılır.

## Kendini dene

1. Bir Pod'u sildiğinde neden yenisi açılır?
2. Service olmadan Pod'lara IP ile bağlanmak neden sorunlu?

## Güncellik

Kontrol tarihi: 2026-12-29. Dayanak: **M** makale (arXiv), **D** GitHub deposunun açılış tarihi (ilk sürüm yılı olmayabilir), **R** resmi sayfa, **W** Wikipedia, **T** çalıştırılan test, **K** görseldeki kodun okunması, **G** genel bilgi, bu turda kontrol edilmedi.

| Teknoloji veya iddia | Yıl | Dayanak | Durum | Not |
|---|---|---|---|---|
| Docker | 2013 | W | ✅ güncel |  |
| Kubernetes | 2014 | R | ✅ güncel | İlk commit yılı |
| `nginx:1.27` etiketi (örnek manifest) | 2024 | G | ⚠️ eski veya değişti | Güncel kararlı etiketi Docker Hub'dan seç |

**Bugün için best practice:** Sabit ve güncel imaj etiketi kullan; Kubernetes'i ihtiyaç çıkınca kur.

## Kaynaklar

**Doğrulama (2026-12-29):** Daemon, imaj, registry, volume, control plane ve node bileşenleri, Pod, Service ve containerd desteği resmi kaynaklarla karşılaştırıldı. Seçim önerileri ve best practice maddeleri editoryaldir. Manifest bir kümede denenmedi. LinkedIn sayfası açılmadı.

- [Orijinal paylaşım](https://www.linkedin.com/posts/firdevs-balaban_docker-kubernetes-devsecops-share-7520779049930010624-NCMg/)
- [Docker belgeleri](https://docs.docker.com/get-started/), [Kubernetes kavramları](https://kubernetes.io/docs/concepts/)
- [Kubernetes bileşenleri](https://kubernetes.io/docs/concepts/overview/components/)
- [Docker Engine](https://docs.docker.com/engine/)
- [Volumes](https://docs.docker.com/engine/storage/volumes/)
