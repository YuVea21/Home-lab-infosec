[README.txt](https://github.com/user-attachments/files/35900005/README.txt)


### Каркас итогового отчёта по домашней SOC-лаборатории

#### 1. Архитектура стенда и состав узлов

* **Общее описание стенда и схема:** `scheme Readme.txt`, `Screenshots/все вм.png`
* **Роли виртуальных машин и сетевых сегментов:**
* `pfSense` — периметр, маршрутизация между внешним сегментом (`em0`, WAN) и внутренней сетью (`em1`, LAN `192.168.10.1/24`), проброс портов и отправка syslog в SIEM
* `DC01` (`192.168.10.10`) — контроллер домена `lab.internal`, источник событий безопасности AD и Kerberos
* `Client01` — рабочая станция Windows 11 IoT Enterprise LTSC в домене `lab.internal` с установленными VirtualBox Guest Additions и подключённой общей папкой (`Z:`)
* `Debian-serv` — менеджер Wazuh, приёмник syslog (`514`) и телеметрии агентов, движок декодеров и правил
* `Termux` — узел имитации сетевых воздействий и проверок (сканирование, перебор SSH, тестовые скрипты)





#### 2. Настройка периметра и фильтрации (`Pfsense`)

* **Актуальная конфигурация и история изменений:** `Pfsense/config-pfSense.home.arpa-20261204202932.xml` и архивные копии в `Pfsense/old backups PFSENSE/` (`config-pfSense.home.arpa-20261130090007.xml`, `config-pfSense.home.arpa-20261201111029fw-ports.xml`)
* **Интерфейсы, связность и правила:** `Pfsense/interfaces pfsense.png`, `Pfsense/pfsense-interfaces.png`, `Pfsense/pfsense-wan-ping.png`, `Pfsense/ping dc01 and pfSense.png`, `Pfsense/Firewall rules Pfsense.png`, `Pfsense/настройка firewall-pfsense проброс портов 88, 398, 22.png`, `Pfsense/web pfsense.png`
* **Пересылка логов в SIEM:** `Pfsense/web-pfsense, syslogs to wazuh.png`



#### 3. Инфраструктура Active Directory (`dc01` и `Screenshots/DC01`)

* **Диагностика контроллера домена:** `dc01/dcdiag_full.txt`, `dc01/ipconfig_all.txt`, `dc01/nltest_dc.txt`, `dc01/services.txt`, `dc01/sysinfo.txt`, `dc01/dc01_diag.zip`
* **Журналы событий безопасности AD и Kerberos:** `dc01/ad_events/ad_computer_client01.txt`, `dc01/ad_events/event_4624_logon_type3.txt`, `dc01/ad_events/event_4741_computer_created.txt`, `dc01/ad_events/event_4768_4769_kerberos.txt`, `dc01/dc01_ad_events.zip`
* **Скриншоты развёртывания домена и аудита:** `Screenshots/DC01/Domain DC01 after i renamed lab.internal.png`, `Screenshots/DC01/dc01 перед join clien01.png`, `Screenshots/DC01/audit-DC01.png`, `Screenshots/DC01/user lab-local DC01.png`, `Screenshots/DC01/Snapshot - AD-ready-before-wazuh.png`, `Screenshots/DC01/Target Kerb.png`

#### 4. Рабочая станция в домене (`client01` и `Screenshots/client01`)

* **Контекст учётной записи, политик и входов:** `client01/whoami_fqdn.txt`, `client01/whoami_groups.txt`, `client01/logon_4624_type2.txt`, `client01/gpudate.txt`, `client01/report.html`
* **Ввод узла в домен `lab.internal`:** `Screenshots/client01/client01 into lab.internal dc01.png`, `Screenshots/DC01/client01 join into dc.png`, `Screenshots/DC01/Dc01 and client01 join.png`, `Screenshots/DC01/join intolab.png`



#### 5. Агрегация телеметрии и детектирование в Wazuh (`debian_serv_artifacts`)

* **Конфигурация менеджера, декодеры и правила:** `debian_serv_artifacts/lab_artifacts_debian/ossec.conf`, `debian_serv_artifacts/lab_artifacts_debian/decoders/local_decoder.xml`, `debian_serv_artifacts/lab_artifacts_debian/rules/local_rules.xml` (а также архив `debian_serv_artifacts.tar.gz`)
* **Состояние узла и сетевые параметры:** `debian_serv_artifacts/lab_artifacts_debian/wazuh_manager_status.txt`, `debian_serv_artifacts/lab_artifacts_debian/ip_addr.txt`, `debian_serv_artifacts/lab_artifacts_debian/ip_route.txt`, `debian_serv_artifacts/lab_artifacts_debian/auth_tail50.log`
* **Алерты и сценарии срабатываний:**
* События блокировок `pfSense` и корреляция с MITRE ATT&CK (`100103`, `100105` / `T1046`): `debian_serv_artifacts/lab_artifacts_debian/alerts_filtered100103 100105.json`, `debian_serv_artifacts/lab_artifacts_debian/alerts_100102.txt`
* События Kerberos (`4769`) с `DC01` через `EventChannel`: `debian_serv_artifacts/lab_artifacts_debian/alerts_4769.json`
* Дополнительные проверки и алерты: `debian_serv_artifacts/lab_artifacts_debian/alert 100201 kerberoasting.txt`, `debian_serv_artifacts/lab_artifacts_debian/alerts100102.100103 bruteforce after termux block and pass traffic/...`, `Screenshots/Debian-serv/custom rule block and pass traffic.png`



#### 6. Проверка правил и имитация воздействий (`Termux`)

* **Скрипты и команды:** `Termux/termux comand.txt`, `Termux/ssh_test.py`, `Termux/test_pass.txt`
* **Результаты проверок (сканирование, блокировка/пропуск трафика, перебор SSH):** `Termux/logs, real alerts 100102 and 100103 after termux scan.txt`, `Termux/real alerts after ssh bruteforce — копия.txt` (и соответствующие логи внутри `debian_serv_artifacts/lab_artifacts_debian/alerts100102.100103 bruteforce after termux block and pass traffic/`)

---
