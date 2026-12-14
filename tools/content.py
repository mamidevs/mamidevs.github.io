"""Site content, English and Turkish side by side.

Claims come from each project's README or records. Employer work names no
customer, target site, host or commercial figure. Engineering figures cite a
record in the repo they describe, except the gateway's daily traffic, which
the owner stated.
"""


def T(en: str, tr: str) -> dict:
    return {"en": en, "tr": tr}


EMAIL = "dev.muhammed.korkmaz@gmail.com"
GITHUB = "https://github.com/mamidevs"
LINKEDIN = "https://www.linkedin.com/in/mamidevs/"

META = {
    "title": T("Muhammed Korkmaz · mamidevs", "Muhammed Korkmaz · mamidevs"),
    "description": T(
        "Backend and data-infrastructure engineer. Crawl engines, HTTP clients, egress networks, data pipelines and a protocol for coding agents.",
        "Backend ve veri altyapısı mühendisi. Crawl motorları, HTTP istemcileri, egress ağları, veri pipeline'ları ve kod ajanları için bir protokol.",
    ),
}

NAV = [
    ("systems", T("systems", "sistemler")),
    ("work", T("work", "iş")),
    ("experience", T("experience", "deneyim")),
    ("skills", T("skills", "yetenekler")),
    ("contact", T("contact", "iletişim")),
]

HERO = {
    "role": T(
        "Backend & Data Infrastructure Engineer · Distributed Crawling · Applied AI Systems",
        "Backend ve Veri Altyapısı Mühendisi · Dağıtık Crawling · Uygulamalı AI Sistemleri",
    ),
    "bio": T(
        "I build <b>data-intensive backends</b>, <b>distributed crawling platforms</b> and <b>agent tooling</b>, at work and on my own time. I stay at the infrastructure layer, and I state what is verified and what is not.",
        "<b>Veri yoğun backend'ler</b>, <b>dağıtık crawling platformları</b> ve <b>ajan araçları</b> kuruyorum; işte de, kendi zamanımda da. Altyapı katmanında çalışırım; neyin doğrulandığını, neyin doğrulanmadığını açıkça yazarım.",
    ),
    "location": T("Kocaeli, Turkey", "Kocaeli, Türkiye"),
    "open": T("Open to roles", "Tekliflere açık"),
    "route": T("A data path, and the protocol beside it", "Bir veri yolu ve yanındaki protokol"),
    "side": (T("protocol", "protokol"), "readback"),
    "nodes": [
        ("exitloom", T("egress", "egress"), "exitloom"),
        ("curlx", T("client", "istemci"), "curlx"),
        ("crawlkit", T("engine", "motor"), "crawlkit"),
        ("product-matcher", T("matching", "eşleştirme"), "product-matcher"),
    ],
}

STATUS = {
    "use": T("in use", "kullanımda"),
    "pilot": T("pilot", "pilot"),
    "early": T("early", "erken aşama"),
}

SYSTEMS = {
    "summary": T(
        "Nine systems in four layers. Open one to read what it does and where it stops.",
        "Dört katmanda dokuz sistem. Ne yaptığını ve nerede durduğunu okumak için birini aç.",
    ),
    "public": T("public", "public"),
    "private": T("private", "private"),
    "source": T("source", "source"),
    "private_note": T(
        "Private repository. Write to me for a technical walk-through.",
        "Private repo. Teknik anlatım için bana yaz.",
    ),
    "groups": [
        {
            "dir": "agents",
            "label": T("Agents", "Ajanlar"),
            "note": T("how the work gets built", "işin nasıl kurulduğu"),
            "items": [
                {
                    "name": "readback", "stack": "Python · Swift", "status": "use",
                    "url": "https://github.com/mamidevs/readback",
                    "desc": T(
                        "A <b>verification protocol</b> for coding agents: every claim in a handoff is VERIFIED, FAILED or UNVERIFIED, <b>with its evidence</b>. Runs on Claude Code and Codex.",
                        "Kod ajanları için <b>doğrulama protokolü</b>: teslimdeki her iddia <b>kanıtıyla birlikte</b> VERIFIED, FAILED ya da UNVERIFIED olur. Claude Code ve Codex'te çalışır.",
                    ),
                    "facts": [
                        ("protocol", T("CONTRACT in, HANDOFF out; every check carries its evidence and a status", "CONTRACT girer, HANDOFF çıkar; her kontrol kanıtını ve durumunu taşır")),
                        ("judge", T("the other provider's model judges at each gate; no judge available means no verdict", "her kapıda işi diğer sağlayıcının modeli yargılar; hakem yoksa hüküm de yok")),
                        ("records", T("sessions resume from local records without chat history", "yeni oturum sohbet geçmişine ihtiyaç duymadan yerel kayıtlardan devam eder")),
                        ("app", T("per-project judge model and effort settings in the macOS menu bar", "macOS menü çubuğunda projeye göre hakem modeli ve efor ayarı")),
                        ("tests", T("1,643 test functions in 45 modules; 8 tagged releases", "45 modülde 1.643 test fonksiyonu; 8 etiketli sürüm")),
                        ("usage", T("built with itself: 156 handoffs and 102 contracts on record", "kendisiyle geliştirildi: kayıtta 156 teslim ve 102 sözleşme")),
                    ],
                },
                {
                    "name": "everbaton", "stack": "Rust · SQLite", "status": "early", "url": None,
                    "desc": T(
                        "A local memory for AI work that moves between clients. It keeps <b>what was decided, what was verified and what is still open</b>.",
                        "İstemciler arasında taşınan AI işi için yerel bellek. <b>Neye karar verildiğini, neyin doğrulandığını, neyin açık kaldığını</b> tutar.",
                    ),
                    "facts": [
                        ("state", T("early implementation, synthetic inputs only", "erken aşamada, yalnızca sentetik veriyle çalışır")),
                        ("brief", T("rebuilds a planning brief from recorded decisions, checks and open items", "kayıtlı kararlardan, kontrollerden ve açık konulardan planlama özeti kurar")),
                        ("store", T("Rust CLI over SQLite with FTS5 full-text search", "SQLite üzerinde Rust CLI, FTS5 tam metin aramayla")),
                        ("tests", T("293 tests pass offline", "293 test ağ bağlantısı olmadan geçiyor")),
                        ("lineage", T("tieback came first: a separate Git inspection prototype that leaves refs, index and working tree alone", "öncesinde tieback vardı: ref, index ve çalışma ağacına dokunmayan ayrı bir Git inceleme prototipi")),
                    ],
                },
            ],
        },
        {
            "dir": "crawl",
            "label": T("Crawl", "Crawl"),
            "note": T("from a request to a row", "istekten satıra"),
            "items": [
                {
                    "name": "crawlkit", "stack": "Python", "status": "use",
                    "url": "https://github.com/mamidevs/crawlkit",
                    "desc": T(
                        "The <b>shared half of a crawler</b>: queue, workers, retries, resume, storage, export. A site is <b>one small module</b>.",
                        "Bir crawler'ın <b>her sitede aynı kalan yarısı</b>: kuyruk, worker, retry, kaldığı yerden devam, depolama, export. Site başına <b>tek küçük modül</b>.",
                    ),
                    "facts": [
                        ("resume", T("the queue is the ledger: rerun the same command on SQLite or Postgres and it continues", "kuyruk aynı zamanda defter: SQLite ya da Postgres'te aynı komut kaldığı yerden sürer")),
                        ("repair", T("reparse repairs tables from stored bodies: zero requests, against 2.86M to refetch the source crawl", "reparse tabloyu saklanan yanıtlardan onarır: sıfır istek; kaynak crawl'ı yeniden çekmek 2,86 milyon istekti")),
                        ("flow", T("continuous flow measured 29.2 req/s at p95 3.5 s, against 6.1 req/s and 27.3 s in batches", "sürekli akış 29,2 istek/sn ve p95 3,5 sn ölçüldü; batch'lerde 6,1 istek/sn ve 27,3 sn")),
                        ("export", T("row counts reconciled in one snapshot before XLSX or CSV is written; verify checks the columns", "XLSX ya da CSV yazılmadan önce satır sayıları tek snapshot'ta karşılaştırılır; sütunları verify denetler")),
                        ("scope", T("nothing enters unless it repeated in two independent crawlers", "pakete yalnızca iki bağımsız crawler'da tekrarlanan şey girer")),
                        ("tests", T("188 tests pass without a database; the same six store invariants are tested on memory, SQLite and Postgres", "188 test veritabanı olmadan geçiyor; aynı altı depo kuralı bellek, SQLite ve Postgres'te sınanır")),
                    ],
                },
                {
                    "name": "curlx", "stack": "Python · curl_cffi", "status": "use",
                    "url": "https://github.com/mamidevs/curlx",
                    "desc": T(
                        "HTTP client SDK and CLI with <b>browser TLS impersonation</b> and <b>bounded concurrency</b>.",
                        "HTTP istemci SDK'sı ve CLI. <b>Tarayıcıların TLS profillerini</b> taklit eder, <b>eşzamanlı istek sayısını</b> sınırlar.",
                    ),
                    "facts": [
                        ("transport", T("TLS and JA3 impersonation across 37 browser targets: chrome, safari, firefox, edge, tor", "37 tarayıcı hedefinde TLS ve JA3 taklidi: chrome, safari, firefox, edge, tor")),
                        ("runtime", T("sync and async clients, concurrency cap, token-bucket rate limit", "sync ve async istemciler, eşzamanlı istek sınırı, token-bucket rate limit")),
                        ("ops", T("per-request proxy rotation, jittered retries, circuit breaker", "her istekte proxy rotasyonu, jitter'lı retry, circuit breaker")),
                        ("safety", T("redirects default to curl_cffi's SSRF-safe mode; typed exceptions; mypy-checked type hints", "redirect'ler curl_cffi'nin SSRF korumalı modunda; tipli exception'lar; mypy denetimli tipler")),
                        ("tests", T("142 unit tests pass offline at 80% branch coverage; ruff and mypy clean", "142 birim testi ağ olmadan geçiyor, dal kapsamı %80; ruff ve mypy temiz")),
                    ],
                },
                {
                    "name": "product-matcher", "stack": "Python", "status": "pilot", "url": None,
                    "desc": T(
                        "Takes a product URL, finds the same product on another site with a <b>browser agent</b>, and returns a <b>scored verdict</b> with its cost.",
                        "Ürün URL'sini alır, aynı ürünü başka bir sitede <b>tarayıcı ajanıyla</b> arar ve maliyetiyle birlikte <b>puanlı bir hüküm</b> döndürür.",
                    ),
                    "facts": [
                        ("modes", T("content requires the same variant; variant accepts any variant of that model", "content aynı varyantı arar; variant için aynı modelin herhangi bir varyantı yeterlidir")),
                        ("output", T("matched, variant_only, not_found or blocked, plus a list of mismatches", "matched, variant_only, not_found veya blocked ile birlikte uyuşmazlık listesi")),
                        ("scoring", T("a small judgment model ranks and verifies candidates; an equal GTIN forces the same-product verdict", "adayları küçük bir yargı modeli sıralar ve doğrular; eşit GTIN aynı ürün hükmünü zorlar")),
                        ("runs", T("25 recorded runs on 5 sites: 13 matched, 9 not_found, 3 blocked; about $0.0013 each", "5 sitede 25 kayıtlı koşu: 13 matched, 9 not_found, 3 blocked; koşu başına yaklaşık 0,0013 USD")),
                        ("limits", T("reports bot walls as blocked and never tries to bypass them", "bot engelini blocked olarak bildirir, aşmayı denemez")),
                    ],
                },
            ],
        },
        {
            "dir": "egress",
            "label": T("Egress", "Egress"),
            "note": T("where the traffic leaves", "trafiğin çıktığı yer"),
            "items": [
                {
                    "name": "exitloom", "stack": "Go · gRPC · WireGuard", "status": "pilot", "url": None,
                    "desc": T(
                        "A <b>managed egress network</b> built from machines you control. <b>Traffic without a lease</b> is refused.",
                        "Kontrolündeki makinelerden kurulan <b>yönetilen egress ağı</b>. <b>Lease'i olmayan trafik</b> reddedilir.",
                    ),
                    "facts": [
                        ("control", T("gRPC and Protobuf carry enrollment, health and the lease verification key, never payloads", "gRPC ve Protobuf kayıt, sağlık ve lease doğrulama anahtarını taşır; payload taşımaz")),
                        ("data", T("Worker accepts HTTP CONNECT only on its WireGuard address and verifies a signed lease each time", "Worker HTTP CONNECT'i yalnızca WireGuard adresinde kabul eder ve her seferinde imzalı lease'i doğrular")),
                        ("state", T("control state in PostgreSQL, flow telemetry in ClickHouse", "kontrol durumu PostgreSQL'de, akış telemetrisi ClickHouse'ta")),
                        ("load", T("100 concurrent for 5 minutes: 1.8M requests, 100% success, 5,998 rps, p95 33 ms", "5 dakika 100 eşzamanlı bağlantı: 1,8 milyon istek, %100 başarı, 5.998 istek/sn, p95 33 ms")),
                        ("evidence", T("script-built evidence per lab run; full-pool matrix 21 PASS, 0 FAIL, 1 NOT RUN, and NOT RUN is not a pass", "her lab koşusuna script'le üretilen kanıt; tam havuz matrisi 21 PASS, 0 FAIL, 1 NOT RUN; NOT RUN geçti sayılmaz")),
                    ],
                },
                {
                    "name": "flotilla", "stack": "Go · tsnet", "status": "pilot",
                    "url": "https://github.com/mamidevs/flotilla",
                    "desc": T(
                        "Pools <b>Tailscale exit nodes</b> behind one SOCKS5 port and one HTTP CONNECT port. Fork of tailsocks.",
                        "Tailscale exit node'larını <b>tek SOCKS5</b> ve <b>tek HTTP CONNECT</b> portunda toplar. tailsocks fork'u.",
                    ),
                    "facts": [
                        ("pool", T("one process runs independent tsnet workers, each pinned to its own exit node", "tek süreçte çalışan bağımsız tsnet worker'larının her biri kendi exit node'una bağlıdır")),
                        ("routing", T("round robin, random, sticky, least active, tagged", "round robin, random, sticky, least active, tagged")),
                        ("ops", T("health checks, 6 Prometheus metric families, YAML config", "sağlık kontrolleri, 6 Prometheus metrik ailesi, YAML ayarları")),
                        ("fork", T("pool, routing, health and metrics are this fork's work: 5 commits, about 3,200 lines over upstream", "havuz, yönlendirme, sağlık ve metrikler bu fork'un işi: upstream üzerine 5 commit, yaklaşık 3.200 satır")),
                    ],
                },
            ],
        },
        {
            "dir": "lab",
            "label": T("Lab", "Lab"),
            "note": T("side projects", "yan projeler"),
            "items": [
                {
                    "name": "ak820-studio", "stack": "C (QMK) · Python", "status": "use",
                    "url": "https://github.com/mamidevs/ak820-studio",
                    "desc": T(
                        "Custom <b>QMK firmware</b> pairs a 128 × 128 keyboard LCD with a macOS app.",
                        "macOS uygulaması klavyenin 128 × 128 LCD'sini <b>özel QMK firmware'i</b> ile yönetir.",
                    ),
                    "facts": [
                        ("screen", T("dashboard, quota rings, clock and menus rendered in C on a GC9107 panel in RGB565", "panel, kota halkaları, saat ve menüler GC9107 ekranda RGB565 olarak C ile çizilir")),
                        ("data", T("Codex and Claude Code usage over USB Raw HID in 32-byte packets", "Codex ve Claude Code kullanımı USB Raw HID üzerinden 32 baytlık paketlerle gelir")),
                        ("tests", T("81 Python tests; 106,755 firmware menu assertions pass under ASan and UBSan", "81 Python testi; 106.755 firmware menü doğrulaması ASan ve UBSan altında geçiyor")),
                        ("limits", T("tested on one keyboard with macOS", "macOS'ta tek klavyeyle test edildi")),
                    ],
                },
                {
                    "name": "high-council", "stack": "Next.js · Prisma", "status": "early",
                    "url": "https://github.com/mamidevs/high-council",
                    "desc": T(
                        "A moderator directs <b>role-based LLM agents</b> as they debate a thesis.",
                        "Moderatör, <b>farklı rollerdeki LLM ajanlarının</b> bir tez üzerindeki tartışmasını yönetir.",
                    ),
                    "facts": [
                        ("moderator", T("directs claims and objections, groups risks, records the consensus state", "iddia ve itirazları yönlendirir, riskleri gruplar, uzlaşı durumunu kaydeder")),
                        ("roles", T("17 roles in 5 presets", "5 hazır kurulda 17 rol")),
                        ("providers", T("OpenAI, Anthropic, Gemini, OpenRouter, Ollama, LM Studio", "OpenAI, Anthropic, Gemini, OpenRouter, Ollama, LM Studio")),
                        ("telemetry", T("latency, retries, abstentions, provider errors", "gecikme, retry, çekimser yanıtlar, sağlayıcı hataları")),
                        ("state", T("early prototype without a test suite", "erken prototip; test paketi yok")),
                    ],
                },
            ],
        },
    ],
}

WORK = {
    "intro": T(
        "Systems I designed and built at Brandzone since November 2024. Customers and targets are omitted.",
        "Kasım 2024'ten beri Brandzone'da tasarlayıp kurduğum sistemler. Müşteri ve hedef adı yok.",
    ),
    "items": [
        {
            "title": T("Scraping gateway", "Scraping gateway"),
            "stack": "Go · Redis · ClickHouse · Prometheus · AKS",
            "body": T(
                "Built the gateway in front of the Airflow crawlers. <b>Deterministic routing</b> picks the provider and account; a Redis-leased semaphore <b>caps concurrency across pods</b>; throttled, blocked, failed and empty responses are never cached. Each call becomes a 48-field ClickHouse event. It carries <b>close to 25M requests a day</b>.",
                "Airflow crawler'larının önündeki gateway'i kurdum. <b>Deterministik yönlendirme</b> sağlayıcıyı ve hesabı seçer; Redis'te tutulan bir semafor <b>eşzamanlılığı pod'lar arasında sınırlar</b>; sınırlanmış, engellenmiş, hatalı ve boş yanıtlar cache'e yazılmaz. Her çağrı ClickHouse'a 48 alanlı bir event olarak düşer. Günde <b>25 milyona yakın istek</b> taşıyor.",
            ),
        },
        {
            "title": T("Retail-promotion intelligence platform", "Perakende promosyon analitiği platformu"),
            "stack": "PostgreSQL · Next.js · Fastify · Node.js workers",
            "body": T(
                "Rebuilt a legacy system on PostgreSQL. Each editorial write refreshes the <b>read model in the same transaction</b>, so reports no longer wait for a daily ETL. A <b>three-way comparison</b> of old baseline, new source and current target guards each sync. In rehearsal the new loader reproduced the retired one on 600 of 600 record trees. An admin app, a customer panel, a read-only keyed API and an AI commentary worker run on it.",
                "Eski sistemi PostgreSQL üzerinde yeniden kurdum. Editör her kayıt girdiğinde <b>read model aynı transaction'da</b> yenilenir; raporlar günlük ETL'yi beklemez. Her aktarımı eski taban, yeni kaynak ve mevcut hedef arasındaki <b>üç yönlü karşılaştırma</b> korur. Provada yeni yükleyici, 600 kayıt ağacının 600'ünde eskisiyle aynı sonucu verdi. Yönetim uygulaması, müşteri paneli, salt okunur API ve AI yorum servisi bu modelin üzerinde çalışır.",
            ),
        },
        {
            "title": T("Restaurant entity resolution", "Restoran varlık çözümleme"),
            "stack": "Python · PostgreSQL · Next.js · MapLibre",
            "body": T(
                "Links the same restaurant across delivery platforms. Missing coordinates are <b>trilaterated from three or more distance readings</b>; a KDTree narrows the candidates and editors settle the rest in <b>review queues on a map</b>. The successor engine adds <b>global one-to-one assignment</b>; its auto-accept tier scores 0.995 precision at 0.50 recall on 17,427 human-labelled pairs.",
                "Aynı restoranı teslimat platformları arasında eşleştirir. Koordinatı olmayan restoranın konumu <b>en az üç mesafe ölçümünden trilaterasyonla</b> bulunur; KDTree adayları daraltır, kalanını editörler <b>haritalı inceleme kuyruklarında</b> karara bağlar. Yeni motor <b>global bire bir atama</b> ekliyor; otomatik kabul katmanı insan etiketli 17.427 çiftte 0,50 recall'da 0,995 precision veriyor.",
            ),
        },
        {
            "title": T("Crawlers on Kubernetes", "Kubernetes üzerinde crawler'lar"),
            "stack": "Airflow · KubernetesExecutor · Playwright · Parquet",
            "body": T(
                "Wrote site crawlers and DAGs for the team's Airflow platform, where every task runs in <b>its own pod</b>. A resumable one-shot crawl of 152,000 products made <b>2.86M requests</b>, kept every raw response for reparse and delivered Parquet. Acceptance gates fail a run that comes back empty, and a weekly run <b>under 70% of the previous one</b>.",
                "Ekibin Airflow platformu için site crawler'ları ve DAG'ler yazdım; her görev <b>kendi pod'unda</b> çalışır. Kaldığı yerden sürebilen tek seferlik bir crawl 152 bin ürün için <b>2,86 milyon istek</b> attı, ham yanıtları reparse için sakladı ve Parquet teslim etti. Kabul kuralları boş dönen koşuyu ve <b>bir öncekinin %70'inin altında kalan</b> haftalık koşuyu başarısız sayar.",
            ),
        },
        {
            "title": T("Infrastructure diagnosis", "Altyapı teşhisi"),
            "stack": "Azure AKS · load balancer SNAT · PostgreSQL",
            "body": T(
                "Traced silently dropped requests to <b>SNAT port exhaustion</b>: up to 148,000 failed outbound connections an hour, and one node at 4,096 of 4,096 ports. Proposed the fix: NAT gateway, topology spread, connection reuse. Then measured whether a private database endpoint would save money: <b>cost would rise 1.6 times</b>, so the case for it became security.",
                "Sessizce düşen isteklerin kaynağını <b>SNAT port tükenmesi</b> olarak buldum: saatte 148 bine varan başarısız giden bağlantı ve 4.096 portunun 4.096'sı dolu bir node. Çözümü önerdim: NAT gateway, topology spread, bağlantıların yeniden kullanımı. Private veritabanı endpoint'inin tasarruf sağlayıp sağlamayacağını da ölçtüm: <b>maliyet 1,6 katına çıkıyordu</b>; gerekçe güvenliğe döndü.",
            ),
        },
        {
            "title": T("Alerting and a cluster cockpit", "Uyarı sistemi ve cluster kokpiti"),
            "stack": "Python · Azure Container Apps · Rust · kube-rs · Tauri",
            "body": T(
                "Built an alerting job that runs <b>outside the orchestrator</b> it watches, because a dead task pod cannot raise its own alarm. Its 14 checks form a dependency graph, and failures are grouped under the <b>first failing upstream</b>. Also built a <b>read-only Kubernetes cockpit</b> in Rust and Tauri behind an allow-list of 28 commands.",
                "İzlediği <b>orkestratörün dışında</b> çalışan bir uyarı işi kurdum; ölen bir görev pod'u kendi alarmını veremez. 14 kontrol bir bağımlılık grafiği oluşturur ve hatalar <b>ilk bozulan üst kontrolün</b> altında gruplanır. Ayrıca Rust ve Tauri ile, 28 komutluk bir izin listesinin arkasında çalışan <b>salt okunur bir Kubernetes kokpiti</b> yazdım.",
            ),
        },
    ],
}

EXPERIENCE = [
    {
        "from": T("Nov 2024", "Kas 2024"), "to": T("present", "bugün"), "org": "Brandzone", "start": (2024, 11), "end": None,
        "role": T("Software Developer · Backend & Data Engineering", "Yazılım Geliştirici · Backend ve Veri Mühendisliği"),
        "what": T(
            "Full ownership of multiple B2B data intelligence products: architecture, backend, Azure deployment, and client delivery. Pipelines process tens of millions of records weekly across food delivery and e-commerce verticals. Built authenticated mobile-app crawling on AKS with OTP automation, a geospatial entity-resolution engine (trilateration + DBSCAN + KDTree), and multilingual global e-commerce intelligence pipelines.",
            "Birden çok B2B veri analitiği ürününün uçtan uca sorumluluğu: mimari, backend, Azure dağıtımı ve müşteri teslimi. Pipeline'lar yemek teslimatı ve e-ticaret dikeylerinde haftada on milyonlarca kaydı işliyor. AKS üzerinde OTP otomasyonlu, kimlik doğrulamalı mobil uygulama crawling'i, coğrafi bir varlık çözümleme motoru (trilaterasyon + DBSCAN + KDTree) ve çok dilli küresel e-ticaret analitiği pipeline'ları kurdum.",
        ),
    },
    {
        "from": T("Sep 2023", "Eyl 2023"), "to": T("Nov 2024", "Kas 2024"), "org": "Smartmaple", "start": (2023, 9), "end": (2024, 11),
        "role": T("Software Developer", "Yazılım Geliştirici"),
        "what": T(
            "High-throughput async/multithreaded scraping infrastructure (60% latency reduction). Redis-backed real-time data processing, AWS ECS deployments with Terraform/Terragrunt, Grafana-based production monitoring.",
            "Yüksek hacimli async/çok iş parçacıklı scraping altyapısı (%60 gecikme azalması). Redis tabanlı gerçek zamanlı veri işleme, Terraform/Terragrunt ile AWS ECS dağıtımları, Grafana tabanlı üretim izlemesi.",
        ),
    },
    {
        "from": T("Oct 2021", "Eki 2021"), "to": T("Aug 2024", "Ağu 2024"), "org": "KOUSTECH", "start": (2021, 10), "end": (2024, 8),
        "role": T("Software Developer · Autonomous Systems", "Yazılım Geliştirici · Otonom Sistemler"),
        "what": T(
            "UAV dogfight algorithm with GPS/IMU sensor fusion (90% accuracy improvement). Multi-aircraft SITL simulation with Docker Compose. TÜBİTAK 2209A Battery Management System in MATLAB/Simulink.",
            "GPS/IMU sensör füzyonlu İHA it dalaşı algoritması (%90 doğruluk artışı). Docker Compose ile çok uçaklı SITL simülasyonu. MATLAB/Simulink ile TÜBİTAK 2209A Batarya Yönetim Sistemi.",
        ),
    },
]

SKILLS = [
    (T("languages", "diller"), "Python · Go · TypeScript · Rust · Swift · C/C++ · MATLAB"),
    (T("backend & systems", "backend ve sistemler"), "FastAPI · gRPC · Node.js · Fastify · REST · Celery · async · multithreading"),
    (T("data platforms", "veri platformları"), "PostgreSQL · ClickHouse · MongoDB · Kafka · Airflow · Redis · Parquet"),
    (T("web surfaces", "web yüzeyleri"), "Next.js · React · Tailwind · MapLibre · Playwright · Tauri"),
    (T("cloud / infra", "bulut / altyapı"), "Azure AKS · AWS ECS · Kubernetes · Docker · Terraform · GitHub Actions"),
    (T("applied AI", "uygulamalı AI"), "Claude Code · Codex · MCP · Ollama · llama.cpp · vLLM · LLM orchestration"),
    (T("security / ops", "güvenlik / operasyon"), "mTLS · WireGuard · SSRF protection · Grafana · Prometheus · structured logging"),
]

CONTACT = {
    "echo": T(
        "Open to backend, data infrastructure and applied AI systems roles.",
        "Backend, veri altyapısı ve uygulamalı AI sistemleri rollerine açığım.",
    ),
    "note": T(
        "Send me the problem. I answer with how I would build it.",
        "Problemi yaz. Nasıl kuracağımı anlatarak yanıtlarım.",
    ),
}

UI = {
    "skip": T("Skip to systems", "Sistemlere geç"),
    "home": T("Top of page", "Sayfa başı"),
    "more": T("Details", "Ayrıntılar"),
    "nav": T("Sections", "Bölümler"),
    "lang": T("Language", "Dil"),
    "ext": T("opens in a new tab", "yeni sekmede açılır"),
}

SECTIONS = {
    "systems": T("Systems", "Sistemler"),
    "work": T("Built at Brandzone", "Brandzone'da kurulanlar"),
    "experience": T("Experience", "Deneyim"),
    "skills": T("Skills", "Yetenekler"),
    "contact": T("Contact", "İletişim"),
}

TIMELINE = {
    "label": T("Timeline of roles, 2021 to today", "Rollerin zaman çizelgesi, 2021'den bugüne"),
    "today": T("today", "bugün"),
}

# Diagrams shown inside an opened card. Protocol words (CONTRACT, HANDOFF, reparse, CONNECT) stay as written.
DIAGRAMS = {
    "readback": {
        "label": T("The working loop: a task becomes a contract, a handoff and a verdict", "Çalışma döngüsü: görev sözleşmeye, teslime ve hükme dönüşür"),
        "nodes": [T("owner", "sahip"), T("lead", "lead"), T("worker", "worker"), T("judge", "hakem"), T("logbook", "kayıt defteri")],
        "edges": [T("task", "görev"), T("CONTRACT", "CONTRACT"), T("HANDOFF", "HANDOFF"), T("verdict", "hüküm")],
        "arc": None,
    },
    "crawlkit": {
        "label": T("One domain through the engine; the dashed loop is reparse", "Bir alanın motordan geçişi; kesikli döngü reparse"),
        "nodes": [T("seed", "seed"), T("queue", "kuyruk"), T("workers", "worker'lar"), T("raw bodies", "ham yanıtlar"), T("parse", "parse"), T("export", "export")],
        "edges": [T("", ""), T("claim", "kapma"), T("store", "saklama"), T("", ""), T("check", "denetim")],
        "arc": (3, 4, T("reparse · 0 requests", "reparse · 0 istek")),
    },
    "exitloom": {
        "label": T("Payload travels the solid line; control travels the dashed one", "Yük düz çizgiden, kontrol kesikli çizgiden gider"),
        "nodes": [T("client", "istemci"), T("mastermind", "mastermind"), T("worker", "worker"), T("target", "hedef")],
        "edges": [T("HTTP proxy", "HTTP proxy"), T("CONNECT over WireGuard", "WireGuard üzerinden CONNECT"), T("TCP", "TCP")],
        "arc": (1, 2, T("gRPC · control only", "gRPC · yalnız kontrol")),
    },
}
