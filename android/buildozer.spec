[app]

# Окно бота Overkings для Android: те же 7 разделов, что у panel.py на ПК, бот - probe_login.py.
# Исходники бота в android/ кладёт sync_bot.py (перед сборкой запускать его, иначе APK соберётся
# с прошлой копией). Сборка: buildozer -v android debug
title = Overkings
package.name = overkings
package.domain = org.overkings

source.dir = .
source.include_exts = py,png,jpg,jpeg,atlas,kv,pem,json,txt,ico,xml
source.exclude_dirs = bin,.buildozer,__pycache__,icon_src,tests,dist
source.exclude_patterns = *.pyc,*.pyo,*.zip,*.exe,probe_log.txt,status.json,stop.flag,accounts.json,panel_settings.json

version = 1.0.0

# Стабильный релиз python-for-android (май 2026, Python 3.14). Без пина buildozer тянет
# свежий master, который может ломаться в любой момент.
p4a.branch = v2026.05.09

# Kivy - окно; certifi/openssl - HTTPS сайта игры (ovk/site_auth.py); pyjnius - «не гасить экран».
# charset-normalizer==3.4.3 (зависимость requests, которую тянет Kivy): в 3.5.3 появились бинарные
# колёса под Android, p4a 2026.05.09 выбирает такое колесо, а ставит хост-pip'ом без --platform
# и падает («not a supported wheel on this platform»). В 3.4.3 колесо универсальное py3-none-any.
requirements = python3,kivy==2.3.1,charset-normalizer==3.4.3,certifi,openssl,pyjnius

orientation = portrait
fullscreen = 0
# экран не гаснет, пока окно открыто (бот в дочернем процессе работает и при погашенном экране,
# но Android может усыпить всё приложение - так надёжнее)
android.wakelock = True

# Фоновая служба «keeper»: пока бот запущен, приложение остаётся foreground-service (видно в шторке)
# и держит PARTIAL_WAKE_LOCK - бот продолжает фармить при свёрнутом окне и заблокированном экране.
services = keeper:service.py:foreground:foregroundServiceType=dataSync

icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/icon.png

android.permissions = INTERNET,ACCESS_NETWORK_STATE,WAKE_LOCK,FOREGROUND_SERVICE,FOREGROUND_SERVICE_DATA_SYNC,POST_NOTIFICATIONS
android.api = 34
android.minapi = 24
android.ndk_api = 24
android.archs = arm64-v8a
android.allow_backup = True
android.accept_sdk_license = True
android.private_storage = True
# android.debug_artifact / android.release_artifact НЕ задавать именами файлов: в buildozer 1.6
# это формат сборки p4a (apk/aab/aar), а не имя APK. По умолчанию: debug = apk, release = aab.
# Имя готового файла и так получается overkings-1.0.0-arm64-v8a-debug.apk.

[buildozer]
log_level = 2
warn_on_root = 1
