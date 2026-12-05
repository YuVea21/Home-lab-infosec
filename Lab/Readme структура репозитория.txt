ИТОГОВЫЙ ОТЧЁТ ПО SOC-ЛАБОРАТОРИИ (СТРУКТУРА ПО ТЕКУЩИМ ФАЙЛАМ)
│
├── 1. Архитектура стенда и обзор узлов
│   ├── scheme Readme.txt
│   └── Screenshots/все вм.png
│
├── 2. Периметр и сетевая фильтрация (pfSense)
│   ├── Pfsense/config-pfSense.home.arpa-20261204202932.xml  (актуальный конфиг)
│   ├── Pfsense/old backups PFSENSE/                         (архивные XML: 20261130, 20261201)
│   ├── Pfsense/interfaces pfsense.png
│   ├── Pfsense/pfsense-interfaces.png
│   ├── Pfsense/pfsense-wan-ping.png
│   ├── Pfsense/ping dc01 and pfSense.png
│   ├── Pfsense/Firewall rules Pfsense.png
│   ├── Pfsense/настройка firewall-pfsense проброс портов 88, 398, 22.png
│   ├── Pfsense/web pfsense.png
│   └── Pfsense/web-pfsense, syslogs to wazuh.png
│
├── 3. Active Directory (DC01)
│   ├── Диагностика узла
│   │   ├── dc01/dcdiag_full.txt
│   │   ├── dc01/ipconfig_all.txt
│   │   ├── dc01/nltest_dc.txt
│   │   ├── dc01/services.txt
│   │   ├── dc01/sysinfo.txt
│   │   └── dc01/dc01_diag.zip
│   ├── События AD и Kerberos
│   │   ├── dc01/ad_events/ad_computer_client01.txt
│   │   ├── dc01/ad_events/event_4624_logon_type3.txt
│   │   ├── dc01/ad_events/event_4741_computer_created.txt
│   │   ├── dc01/ad_events/event_4768_4769_kerberos.txt
│   │   └── dc01/dc01_ad_events.zip
│   └── Скриншоты настройки и аудита
│       ├── Screenshots/DC01/Domain DC01 after i renamed lab.internal.png
│       ├── Screenshots/DC01/dc01 перед join clien01.png
│       ├── Screenshots/DC01/audit-DC01.png
│       ├── Screenshots/DC01/user lab-local DC01.png
│       ├── Screenshots/DC01/Snapshot - AD-ready-before-wazuh.png
│       └── Screenshots/DC01/Target Kerb.png
│
├── 4. Рабочая станция в домене (Client01)
│   ├── Диагностика и входы
│   │   ├── client01/whoami_fqdn.txt
│   │   ├── client01/whoami_groups.txt
│   │   ├── client01/logon_4624_type2.txt
│   │   ├── client01/gpudate.txt
│   │   └── client01/report.html
│   └── Ввод в домен lab.internal
│       ├── Screenshots/client01/client01 into lab.internal dc01.png
│       ├── Screenshots/DC01/client01 join into dc.png
│       ├── Screenshots/DC01/Dc01 and client01 join.png
│       └── Screenshots/DC01/join intolab.png
│
├── 5. SIEM-агрегация и правила детекта (Debian-serv / Wazuh)
│   ├── Конфиги, декодеры, правила
│   │   ├── debian_serv_artifacts/lab_artifacts_debian/ossec.conf
│   │   ├── debian_serv_artifacts/lab_artifacts_debian/decoders/local_decoder.xml
│   │   ├── debian_serv_artifacts/lab_artifacts_debian/rules/local_rules.xml
│   │   └── debian_serv_artifacts.tar.gz
│   ├── Состояние сервера и сеть
│   │   ├── debian_serv_artifacts/lab_artifacts_debian/wazuh_manager_status.txt
│   │   ├── debian_serv_artifacts/lab_artifacts_debian/ip_addr.txt
│   │   ├── debian_serv_artifacts/lab_artifacts_debian/ip_route.txt
│   │   └── debian_serv_artifacts/lab_artifacts_debian/auth_tail50.log
│   └── Алерты и маппинг MITRE ATT&CK
│       ├── debian_serv_artifacts/lab_artifacts_debian/alerts_filtered100103 100105.json  (100103, 100105 / T1046)
│       ├── debian_serv_artifacts/lab_artifacts_debian/alerts_100102.txt
│       ├── debian_serv_artifacts/lab_artifacts_debian/alerts_4769.json                  (EventID 4769 / EventChannel)
│       ├── debian_serv_artifacts/lab_artifacts_debian/alert 100201 kerberoasting.txt
│       ├── debian_serv_artifacts/lab_artifacts_debian/alerts100102.100103 bruteforce after termux block and pass traffic/...
│       └── Screenshots/Debian-serv/custom rule block and pass traffic.png
│
└── 6. Имитация воздействий и проверка детекта (Termux)
    ├── Termux/termux comand.txt
    ├── Termux/ssh_test.py
    ├── Termux/test_pass.txt
    ├── Termux/logs, real alerts 100102 and 100103 after termux scan.txt
    └── Termux/real alerts after ssh bruteforce — копия.txt