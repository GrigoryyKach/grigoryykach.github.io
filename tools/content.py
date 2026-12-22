"""Texts of the site in English (binding), Russian and Ukrainian. Used by build.py."""
import html

LANGS = ["en", "ru", "uk"]
SITE = "https://grigoryykach.github.io"
REPO_NOTORA = "https://github.com/GrigoryyKach/notora"
ISSUES_NOTORA = "https://github.com/GrigoryyKach/notora/issues"
RELEASES_NOTORA = "https://github.com/GrigoryyKach/notora/releases/latest"
DONATE = "https://donatello.to/MicsGame"
LAUNCHER_REPO = "GrigoryyKach/nimvoro"

# shortcut: site-side addition while chronex-app's nimvoro.json lacks it; drop once the manifest lists Steam launch.
EXTRA_FEATURES = {"chronex": {
    "en": {"title": "Launch through Steam", "text": "Steam games are started through Steam, so they do not open twice. A switch runs the chosen file itself instead, for mod loaders."},
    "ru": {"title": "Запуск через Steam", "text": "Игры Steam запускаются через Steam и не открываются дважды. Переключатель позволяет вместо этого запускать сам выбранный файл, для мод-лоадеров."},
    "uk": {"title": "Запуск через Steam", "text": "Ігри Steam запускаються через Steam і не відкриваються двічі. Перемикач дає змогу натомість запускати сам вибраний файл, для мод-лоадерів."},
}}
GOOGLE_POLICY = "https://developers.google.com/terms/api-services-user-data-policy"
GOOGLE_PERMS = "https://myaccount.google.com/permissions"
DRIVE = "https://drive.google.com/"
GITHUB_PRIVACY = "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"


def esc(s):
    return html.escape(s, quote=True)


T = {
    "en": {
        "name": "English", "skip": "Skip to content", "brand_sub": "apps", "lang_label": "Language",
        "footer_left": "No cookies, no trackers, no external fonts.", "support_link": "Support the author",
        "home_title": "Apps by Grigoryy Kach", "home_desc": "Small, fast desktop apps for Windows and Linux: Notora, the NIMVORO launcher and more.",
        "home_h1": "Apps by Grigoryy Kach",
        "home_lead": "Small, fast desktop apps for Windows and Linux. No accounts and no telemetry.",
        "launcher_h": "Launcher", "launcher_p": "NIMVORO installs, updates and launches all the apps below from one place.",
        "launcher_btn": "Download NIMVORO", "source": "Source code",
        "apps_h": "Apps", "tag_page": "Project page", "tag_github": "On GitHub",
        "support_h": "Support", "support_p": "The apps are free. If one of them is useful to you, you can support the author:",
        "crumb_home": "Home",
        "n_title": "Notora, a fast Markdown workspace", "n_download": "Download for Windows and Linux", "n_privacy": "Privacy policy",
        "n_terms": "Terms of use", "n_source": "Source code on GitHub", "n_issues": "Report an issue or ask a question",
        "n_platforms": "Windows 10/11 x64 and Linux x86_64. Free and open source.",
        "n_why": "What it does", "n_links_h": "Links",
        "n_obs_h": "Works with Obsidian vaults",
        "n_obs_p": "Notora opens an existing Obsidian vault as it is: it reads your notes and settings and never changes the <code>.obsidian</code> folder.",
        "shot1_h": 'Live preview editor', "shot1_p": 'Syntax hides except on the line you are editing. Callouts, tables, task lists, math and code render inline.', "shot1_alt": "Notora's live preview editor with a file tree, a callout, a checklist and a table",
        "shot2_h": 'Dataview queries', "shot2_p": 'Write a TABLE, LIST or TASK query in a code block and see the results in the note, updated as your notes change. No scripts are ever run.', "shot2_alt": 'A note with a Dataview TABLE query drawn as a results table',
        "shot3_h": 'Bases', "shot3_p": 'Browse notes as a table or cards, filter the rows and edit properties in place.', "shot3_alt": 'A base shown as a table of notes with status, priority and due date',
        "shot4_h": 'Boards and canvas', "shot4_p": 'Arrange notes, images and links on an infinite JSON Canvas, with groups and labelled arrows.', "shot4_alt": 'A canvas with two colour groups, linked cards and labelled arrows',
        "p_title": "Notora privacy policy", "t_title": "Notora terms of use",
        "nf_h": "Page not found", "nf_p": "This page does not exist. It may have moved.",
    },
    "ru": {
        "name": "Русский", "skip": "Перейти к содержимому", "brand_sub": "приложения", "lang_label": "Язык",
        "footer_left": "Без cookie, трекеров и внешних шрифтов.", "support_link": "Поддержать автора",
        "home_title": "Приложения Grigoryy Kach", "home_desc": "Небольшие быстрые приложения для Windows и Linux: Notora, лаунчер NIMVORO и другие.",
        "home_h1": "Приложения Grigoryy Kach",
        "home_lead": "Небольшие быстрые приложения для Windows и Linux. Без аккаунтов и без телеметрии.",
        "launcher_h": "Лаунчер", "launcher_p": "NIMVORO устанавливает, обновляет и запускает все приложения ниже из одного места.",
        "launcher_btn": "Скачать NIMVORO", "source": "Исходный код",
        "apps_h": "Приложения", "tag_page": "Страница проекта", "tag_github": "На GitHub",
        "support_h": "Поддержка", "support_p": "Приложения бесплатны. Если одно из них вам полезно, можно поддержать автора:",
        "crumb_home": "Главная",
        "n_title": "Notora, быстрое рабочее место для заметок в Markdown", "n_download": "Скачать для Windows и Linux", "n_privacy": "Политика конфиденциальности",
        "n_terms": "Условия использования", "n_source": "Исходный код на GitHub", "n_issues": "Сообщить о проблеме или задать вопрос",
        "n_platforms": "Windows 10/11 x64 и Linux x86_64. Бесплатно, с открытым исходным кодом.",
        "n_why": "Что умеет", "n_links_h": "Ссылки",
        "n_obs_h": "Работает с хранилищами Obsidian",
        "n_obs_p": "Notora открывает готовое хранилище Obsidian как есть: читает ваши заметки и настройки и никогда не меняет папку <code>.obsidian</code>.",
        "shot1_h": 'Редактор с живым просмотром', "shot1_p": 'Разметка скрывается везде, кроме строки, которую вы правите. Выноски, таблицы, списки задач, формулы и код рисуются прямо в тексте.', "shot1_alt": 'Редактор Notora с живым просмотром: дерево файлов, выноска, список задач и таблица',
        "shot2_h": 'Запросы Dataview', "shot2_p": 'Напишите запрос TABLE, LIST или TASK в блоке кода и увидите результат в самой заметке; он обновляется при изменении заметок. Скрипты не выполняются никогда.', "shot2_alt": 'Заметка с запросом Dataview TABLE, показанным как таблица результатов',
        "shot3_h": 'Базы', "shot3_p": 'Просматривайте заметки таблицей или карточками, фильтруйте строки и правьте свойства на месте.', "shot3_alt": 'База в виде таблицы заметок со статусом, приоритетом и сроком',
        "shot4_h": 'Доски и холст', "shot4_p": 'Расставляйте заметки, изображения и ссылки на бесконечном холсте JSON Canvas, с группами и подписанными стрелками.', "shot4_alt": 'Холст с двумя цветными группами, связанными карточками и подписанными стрелками',
        "p_title": "Политика конфиденциальности Notora", "t_title": "Условия использования Notora",
        "nf_h": "Страница не найдена", "nf_p": "Такой страницы нет. Возможно, она переехала.",
    },
    "uk": {
        "name": "Українська", "skip": "Перейти до вмісту", "brand_sub": "застосунки", "lang_label": "Мова",
        "footer_left": "Без cookie, трекерів і зовнішніх шрифтів.", "support_link": "Підтримати автора",
        "home_title": "Застосунки Grigoryy Kach", "home_desc": "Невеликі швидкі застосунки для Windows і Linux: Notora, лаунчер NIMVORO та інші.",
        "home_h1": "Застосунки Grigoryy Kach",
        "home_lead": "Невеликі швидкі застосунки для Windows і Linux. Без акаунтів і без телеметрії.",
        "launcher_h": "Лаунчер", "launcher_p": "NIMVORO встановлює, оновлює та запускає всі застосунки нижче з одного місця.",
        "launcher_btn": "Завантажити NIMVORO", "source": "Вихідний код",
        "apps_h": "Застосунки", "tag_page": "Сторінка проєкту", "tag_github": "На GitHub",
        "support_h": "Підтримка", "support_p": "Застосунки безкоштовні. Якщо один із них вам корисний, можна підтримати автора:",
        "crumb_home": "Головна",
        "n_title": "Notora, швидке робоче місце для нотаток у Markdown", "n_download": "Завантажити для Windows і Linux", "n_privacy": "Політика конфіденційності",
        "n_terms": "Умови використання", "n_source": "Вихідний код на GitHub", "n_issues": "Повідомити про проблему або поставити запитання",
        "n_platforms": "Windows 10/11 x64 і Linux x86_64. Безкоштовно, з відкритим вихідним кодом.",
        "n_why": "Що вміє", "n_links_h": "Посилання",
        "n_obs_h": "Працює зі сховищами Obsidian",
        "n_obs_p": "Notora відкриває готове сховище Obsidian як є: читає ваші нотатки та налаштування й ніколи не змінює теку <code>.obsidian</code>.",
        "shot1_h": 'Редактор із живим переглядом', "shot1_p": 'Розмітка ховається скрізь, окрім рядка, який ви правите. Виноски, таблиці, списки завдань, формули та код малюються просто в тексті.', "shot1_alt": 'Редактор Notora з живим переглядом: дерево файлів, виноска, список завдань і таблиця',
        "shot2_h": 'Запити Dataview', "shot2_p": 'Напишіть запит TABLE, LIST або TASK у блоці коду й побачите результат у самій нотатці; він оновлюється, коли змінюються нотатки. Скрипти не виконуються ніколи.', "shot2_alt": 'Нотатка із запитом Dataview TABLE, показаним як таблиця результатів',
        "shot3_h": 'Бази', "shot3_p": 'Переглядайте нотатки таблицею або картками, фільтруйте рядки й правте властивості на місці.', "shot3_alt": 'База у вигляді таблиці нотаток зі статусом, пріоритетом і строком',
        "shot4_h": 'Дошки та полотно', "shot4_p": 'Розставляйте нотатки, зображення й посилання на нескінченному полотні JSON Canvas, з групами та підписаними стрілками.', "shot4_alt": 'Полотно з двома кольоровими групами, пов’язаними картками та підписаними стрілками',
        "p_title": "Політика конфіденційності Notora", "t_title": "Умови використання Notora",
        "nf_h": "Сторінку не знайдено", "nf_p": "Такої сторінки немає. Можливо, її перенесли.",
    },
}

GOOGLE_SENTENCE = ("Notora's use and transfer of information received from Google APIs will adhere to the "
                   f'<a href="{GOOGLE_POLICY}" rel="noopener">Google API Services User Data Policy</a>, including the Limited Use requirements.')

PRIVACY = {}

PRIVACY["en"] = f"""<div class="doc">
<h1>Notora privacy policy</h1>
<p class="muted">Last updated: 4 December 2026. Applies to Notora 1.0.0 and later.</p>

<h2>Summary</h2>
<ul>
<li>Notora has no server, no account system, no telemetry and no analytics. Nothing about you or your notes is sent to the developer.</li>
<li>Your notes stay in the folder you choose, as plain files on your computer.</li>
<li>The app connects to the internet only to check for and download updates from GitHub, and, if you turn it on, to sync your vault with your own Google Drive.</li>
</ul>

<h2>Data on your device</h2>
<p>Notora reads and writes the files in the vault folder you choose, and keeps its own settings and caches in that vault's <code>.notora</code> folder and in the app's settings folder on your computer. This data is never uploaded by the app, except for the Google Drive sync described below, which you control.</p>

<h2>Network connections</h2>
<p>This is the complete list of what the app connects to.</p>
<div class="tablewrap"><table class="net">
<tr><th>When</th><th>Where</th><th>What is sent and received</th></tr>
<tr><td>Update check (on by default, can be turned off in Settings) and a manual update</td><td><code>api.github.com</code> and <code>github.com</code> (release downloads)</td><td>A request for the latest release of the Notora repository, and the download of the release file. Like any web request, it reveals your IP address to GitHub. No identifier, vault data or note content is sent. See the <a href="{GITHUB_PRIVACY}" rel="noopener">GitHub privacy statement</a>.</td></tr>
<tr><td>Google Drive sync, only after you connect an account</td><td><code>accounts.google.com</code> (sign-in, in your browser), <code>oauth2.googleapis.com</code> (tokens, revoking access), <code>www.googleapis.com</code> (Google Drive)</td><td>Sign-in, and the transfer of your vault's files between your computer and your own Google Drive. Details are in the next section.</td></tr>
</table></div>
<p>When you click a link in Notora (for example the project page or the support page), it is opened in your default browser. That is a request made by your browser, not by Notora. The app itself makes no other network requests, loads no remote fonts, scripts or images, and contains no advertising.</p>

<h2>Google user data</h2>
<p>Google Drive sync is optional and off until you sign in with your Google account.</p>
<h3>What access Notora asks for</h3>
<p>Only the <code>https://www.googleapis.com/auth/drive.file</code> scope. It lets the app see and manage only the files and folders it creates itself, in a folder named <code>Notora</code> in your Google Drive. It cannot see the rest of your Drive.</p>
<h3>How the data is used</h3>
<ul>
<li>The app uploads the files of the vault you choose (notes, attachments and the vault's settings files, except local caches and the trash) to your own Google Drive, and downloads them back to your computers, so that your devices stay in sync. The transfer is direct, between your computer and Google.</li>
<li>The app reads the e-mail address of the signed-in account from Google, to show you which account is connected and to name the saved sign-in. It is stored only on your computer.</li>
<li>The data is used for nothing else: no advertising, no analysis, no profiling, no training of any model.</li>
</ul>
<h3>Storage and sharing</h3>
<ul>
<li>Sign-in tokens are stored in your operating system's keychain on your device (Windows Credential Manager; on Linux, the Secret Service). They are never written to your vault or to a settings file.</li>
<li>Nothing is sent to the developer or to any third party. The developer cannot see your Google account, your tokens or your files.</li>
<li>Your files on Drive are held by Google under your account and Google's own terms and privacy policy.</li>
</ul>
<div class="quote"><p>{GOOGLE_SENTENCE}</p></div>

<h2>Disconnecting and deleting your data</h2>
<ul>
<li><strong>Disconnect.</strong> In Settings, Sync, choose Disconnect. Notora asks Google to revoke the access token and deletes the saved sign-in from the keychain. You can also remove Notora's access at any time on <a href="{GOOGLE_PERMS}" rel="noopener">your Google account permissions page</a>.</li>
<li><strong>Delete the Drive copy.</strong> Disconnecting does not delete your files on Google Drive. To remove them, open <a href="{DRIVE}" rel="noopener">Google Drive</a> and delete the <code>Notora</code> folder (and empty the trash if you want it gone for good).</li>
<li><strong>Delete local data.</strong> Delete the vault folder, or its <code>.notora</code> folder, and Notora's settings folder on your computer. Uninstalling the app removes the program.</li>
</ul>

<h2>This website</h2>
<p>This website is static. It has no cookies, no analytics, no trackers and loads no external resources. It is hosted on GitHub Pages, and GitHub may keep technical logs of visits under its own policy.</p>

<h2>Children</h2>
<p>Notora is not directed at children under 13, and the developer does not knowingly collect any information from anyone.</p>

<h2>Changes to this policy</h2>
<p>If the policy changes, the new version is published on this page with a new date at the top. Changes to what the app sends over the network are made only in a new app version, and the list above is updated with it.</p>

<h2>Contact</h2>
<p>For questions about this policy, open an issue in the <a href="{ISSUES_NOTORA}" rel="noopener">Notora repository on GitHub</a>. Please do not post private data in a public issue.</p>
</div>"""

PRIVACY["ru"] = f"""<div class="doc">
<h1>Политика конфиденциальности Notora</h1>
<p class="muted">Обновлено: 4 декабря 2026. Действует для Notora 1.0.0 и новее.</p>
<div class="notice">Это перевод. Обязательной считается <a href="/notora/privacy/" hreflang="en">английская версия</a>; при расхождениях действует она.</div>

<h2>Кратко</h2>
<ul>
<li>У Notora нет сервера, системы аккаунтов, телеметрии и аналитики. Разработчику не отправляется ничего ни о вас, ни о ваших заметках.</li>
<li>Заметки остаются в выбранной вами папке, в виде обычных файлов на вашем компьютере.</li>
<li>Приложение выходит в интернет только чтобы проверить и скачать обновления с GitHub и, если вы это включите, чтобы синхронизировать хранилище с вашим собственным Google Диском.</li>
</ul>

<h2>Данные на вашем устройстве</h2>
<p>Notora читает и записывает файлы в выбранной вами папке хранилища, а свои настройки и кэши хранит в папке <code>.notora</code> этого хранилища и в папке настроек приложения на вашем компьютере. Приложение эти данные не загружает никуда, кроме синхронизации с Google Диском, описанной ниже и находящейся под вашим контролем.</p>

<h2>Сетевые подключения</h2>
<p>Это полный список того, к чему подключается приложение.</p>
<div class="tablewrap"><table class="net">
<tr><th>Когда</th><th>Куда</th><th>Что отправляется и принимается</th></tr>
<tr><td>Проверка обновлений (включена по умолчанию, отключается в настройках) и ручное обновление</td><td><code>api.github.com</code> и <code>github.com</code> (скачивание релизов)</td><td>Запрос последнего релиза репозитория Notora и скачивание файла релиза. Как и любой веб-запрос, он раскрывает GitHub ваш IP-адрес. Никакие идентификаторы, данные хранилища и содержимое заметок не отправляются. См. <a href="{GITHUB_PRIVACY}" rel="noopener">заявление GitHub о конфиденциальности</a>.</td></tr>
<tr><td>Синхронизация с Google Диском, только после подключения аккаунта</td><td><code>accounts.google.com</code> (вход, в вашем браузере), <code>oauth2.googleapis.com</code> (токены, отзыв доступа), <code>www.googleapis.com</code> (Google Диск)</td><td>Вход и передача файлов вашего хранилища между вашим компьютером и вашим собственным Google Диском. Подробности в следующем разделе.</td></tr>
</table></div>
<p>Когда вы нажимаете ссылку в Notora (например, страницу проекта или страницу поддержки), она открывается в браузере по умолчанию. Этот запрос делает ваш браузер, а не Notora. Других сетевых запросов приложение не делает, не загружает удалённые шрифты, скрипты и изображения и не содержит рекламы.</p>

<h2>Пользовательские данные Google</h2>
<p>Синхронизация с Google Диском необязательна и выключена, пока вы не войдёте в свой аккаунт Google.</p>
<h3>Какой доступ запрашивает Notora</h3>
<p>Только разрешение <code>https://www.googleapis.com/auth/drive.file</code>. Оно позволяет приложению видеть и изменять только те файлы и папки, которые создало само, в папке <code>Notora</code> на вашем Google Диске. Остальной ваш Диск приложению недоступен.</p>
<h3>Как используются данные</h3>
<ul>
<li>Приложение загружает файлы выбранного вами хранилища (заметки, вложения и файлы настроек хранилища, кроме локальных кэшей и корзины) на ваш собственный Google Диск и скачивает их обратно на ваши компьютеры, чтобы устройства оставались синхронными. Передача идёт напрямую между вашим компьютером и Google.</li>
<li>Приложение получает от Google адрес электронной почты вошедшего аккаунта, чтобы показать, какой аккаунт подключён, и назвать сохранённый вход. Он хранится только на вашем компьютере.</li>
<li>Для другого эти данные не используются: ни для рекламы, ни для анализа, ни для составления профилей, ни для обучения каких-либо моделей.</li>
</ul>
<h3>Хранение и передача</h3>
<ul>
<li>Токены входа хранятся в хранилище ключей вашей операционной системы на вашем устройстве (Диспетчер учётных данных Windows; в Linux, Secret Service). В хранилище заметок и в файлы настроек они не записываются.</li>
<li>Ничего не отправляется разработчику или третьим лицам. Разработчик не видит ваш аккаунт Google, ваши токены и ваши файлы.</li>
<li>Ваши файлы на Диске хранит Google в вашем аккаунте, по собственным условиям и политике конфиденциальности Google.</li>
</ul>
<div class="quote"><p>Использование и передача информации, полученной из API Google, в Notora соответствуют <a href="{GOOGLE_POLICY}" rel="noopener">Политике использования пользовательских данных в службах API Google</a>, включая требования об ограниченном использовании.</p>
<p lang="en" class="muted">{GOOGLE_SENTENCE}</p></div>

<h2>Отключение и удаление данных</h2>
<ul>
<li><strong>Отключение.</strong> В настройках, в разделе синхронизации, выберите «Отключить». Notora попросит Google отозвать токен доступа и удалит сохранённый вход из хранилища ключей. Доступ Notora можно в любой момент убрать и на <a href="{GOOGLE_PERMS}" rel="noopener">странице разрешений вашего аккаунта Google</a>.</li>
<li><strong>Удаление копии на Диске.</strong> Отключение не удаляет ваши файлы на Google Диске. Чтобы убрать их, откройте <a href="{DRIVE}" rel="noopener">Google Диск</a> и удалите папку <code>Notora</code> (и очистите корзину, если нужно удалить насовсем).</li>
<li><strong>Удаление локальных данных.</strong> Удалите папку хранилища или её папку <code>.notora</code> и папку настроек Notora на компьютере. Удаление приложения убирает саму программу.</li>
</ul>

<h2>Этот сайт</h2>
<p>Сайт статический. В нём нет cookie, аналитики и трекеров, и он не загружает внешних ресурсов. Он размещён на GitHub Pages, и GitHub может вести технические журналы посещений по собственной политике.</p>

<h2>Дети</h2>
<p>Notora не предназначена для детей младше 13 лет, и разработчик заведомо не собирает информацию ни о ком.</p>

<h2>Изменения политики</h2>
<p>Если политика изменится, новая версия будет опубликована на этой странице с новой датой вверху. Изменения того, что приложение отправляет по сети, делаются только в новой версии приложения, и список выше обновляется вместе с ней.</p>

<h2>Контакты</h2>
<p>По вопросам об этой политике откройте обращение в <a href="{ISSUES_NOTORA}" rel="noopener">репозитории Notora на GitHub</a>. Не публикуйте личные данные в открытом обращении.</p>
</div>"""

PRIVACY["uk"] = f"""<div class="doc">
<h1>Політика конфіденційності Notora</h1>
<p class="muted">Оновлено: 4 грудня 2026. Діє для Notora 1.0.0 і новіших.</p>
<div class="notice">Це переклад. Обов’язковою вважається <a href="/notora/privacy/" hreflang="en">англійська версія</a>; у разі розбіжностей діє вона.</div>

<h2>Коротко</h2>
<ul>
<li>У Notora немає сервера, системи акаунтів, телеметрії та аналітики. Розробнику не надсилається нічого ні про вас, ні про ваші нотатки.</li>
<li>Нотатки лишаються у вибраній вами теці, у вигляді звичайних файлів на вашому комп’ютері.</li>
<li>Застосунок виходить в інтернет лише щоб перевірити й завантажити оновлення з GitHub та, якщо ви це ввімкнете, щоб синхронізувати сховище з вашим власним Google Диском.</li>
</ul>

<h2>Дані на вашому пристрої</h2>
<p>Notora читає й записує файли у вибраній вами теці сховища, а свої налаштування й кеші зберігає в теці <code>.notora</code> цього сховища та в теці налаштувань застосунку на вашому комп’ютері. Застосунок ці дані нікуди не завантажує, окрім синхронізації з Google Диском, описаної нижче й підконтрольної вам.</p>

<h2>Мережеві підключення</h2>
<p>Це повний перелік того, до чого підключається застосунок.</p>
<div class="tablewrap"><table class="net">
<tr><th>Коли</th><th>Куди</th><th>Що надсилається й приймається</th></tr>
<tr><td>Перевірка оновлень (увімкнена типово, вимикається в налаштуваннях) і ручне оновлення</td><td><code>api.github.com</code> і <code>github.com</code> (завантаження релізів)</td><td>Запит останнього релізу репозиторію Notora та завантаження файлу релізу. Як і будь-який вебзапит, він розкриває GitHub вашу IP-адресу. Жодні ідентифікатори, дані сховища й вміст нотаток не надсилаються. Див. <a href="{GITHUB_PRIVACY}" rel="noopener">заяву GitHub про конфіденційність</a>.</td></tr>
<tr><td>Синхронізація з Google Диском, лише після підключення акаунта</td><td><code>accounts.google.com</code> (вхід, у вашому браузері), <code>oauth2.googleapis.com</code> (токени, відкликання доступу), <code>www.googleapis.com</code> (Google Диск)</td><td>Вхід і передача файлів вашого сховища між вашим комп’ютером і вашим власним Google Диском. Подробиці в наступному розділі.</td></tr>
</table></div>
<p>Коли ви натискаєте посилання в Notora (наприклад, сторінку проєкту чи сторінку підтримки), воно відкривається в браузері за замовчуванням. Цей запит робить ваш браузер, а не Notora. Інших мережевих запитів застосунок не робить, не завантажує віддалені шрифти, скрипти й зображення та не містить реклами.</p>

<h2>Користувацькі дані Google</h2>
<p>Синхронізація з Google Диском необов’язкова й вимкнена, доки ви не увійдете у свій акаунт Google.</p>
<h3>Який доступ запитує Notora</h3>
<p>Лише дозвіл <code>https://www.googleapis.com/auth/drive.file</code>. Він дає застосунку змогу бачити й змінювати лише ті файли й теки, які він створив сам, у теці <code>Notora</code> на вашому Google Диску. Решта вашого Диска застосунку недоступна.</p>
<h3>Як використовуються дані</h3>
<ul>
<li>Застосунок завантажує файли вибраного вами сховища (нотатки, вкладення та файли налаштувань сховища, окрім локальних кешів і кошика) на ваш власний Google Диск і завантажує їх назад на ваші комп’ютери, щоб пристрої лишалися синхронними. Передача йде напряму між вашим комп’ютером і Google.</li>
<li>Застосунок отримує від Google адресу електронної пошти акаунта, в який ви увійшли, щоб показати, який акаунт підключено, і назвати збережений вхід. Вона зберігається лише на вашому комп’ютері.</li>
<li>Для іншого ці дані не використовуються: ні для реклами, ні для аналізу, ні для створення профілів, ні для навчання будь-яких моделей.</li>
</ul>
<h3>Зберігання та передача</h3>
<ul>
<li>Токени входу зберігаються в сховищі ключів вашої операційної системи на вашому пристрої (Диспетчер облікових даних Windows; у Linux, Secret Service). У сховище нотаток і у файли налаштувань вони не записуються.</li>
<li>Нічого не надсилається розробнику чи третім особам. Розробник не бачить ваш акаунт Google, ваші токени та ваші файли.</li>
<li>Ваші файли на Диску зберігає Google у вашому акаунті, за власними умовами та політикою конфіденційності Google.</li>
</ul>
<div class="quote"><p>Використання та передача інформації, отриманої з API Google, у Notora відповідають <a href="{GOOGLE_POLICY}" rel="noopener">Політиці використання даних користувачів у службах API Google</a>, зокрема вимогам щодо обмеженого використання.</p>
<p lang="en" class="muted">{GOOGLE_SENTENCE}</p></div>

<h2>Відключення та видалення даних</h2>
<ul>
<li><strong>Відключення.</strong> У налаштуваннях, у розділі синхронізації, оберіть «Відключити». Notora попросить Google відкликати токен доступу та видалить збережений вхід зі сховища ключів. Доступ Notora можна будь-коли прибрати й на <a href="{GOOGLE_PERMS}" rel="noopener">сторінці дозволів вашого акаунта Google</a>.</li>
<li><strong>Видалення копії на Диску.</strong> Відключення не видаляє ваші файли на Google Диску. Щоб прибрати їх, відкрийте <a href="{DRIVE}" rel="noopener">Google Диск</a> і видаліть теку <code>Notora</code> (та очистьте кошик, якщо потрібно видалити остаточно).</li>
<li><strong>Видалення локальних даних.</strong> Видаліть теку сховища або її теку <code>.notora</code> і теку налаштувань Notora на комп’ютері. Видалення застосунку прибирає саму програму.</li>
</ul>

<h2>Цей сайт</h2>
<p>Сайт статичний. У ньому немає cookie, аналітики й трекерів, і він не завантажує зовнішніх ресурсів. Його розміщено на GitHub Pages, і GitHub може вести технічні журнали відвідувань за власною політикою.</p>

<h2>Діти</h2>
<p>Notora не призначена для дітей віком до 13 років, і розробник свідомо не збирає інформацію ні про кого.</p>

<h2>Зміни політики</h2>
<p>Якщо політика зміниться, нову версію буде опубліковано на цій сторінці з новою датою вгорі. Зміни того, що застосунок надсилає мережею, робляться лише в новій версії застосунку, і перелік вище оновлюється разом із нею.</p>

<h2>Контакти</h2>
<p>З питань щодо цієї політики відкрийте звернення в <a href="{ISSUES_NOTORA}" rel="noopener">репозиторії Notora на GitHub</a>. Не публікуйте особисті дані у відкритому зверненні.</p>
</div>"""

TERMS = {}

TERMS["en"] = f"""<div class="doc">
<h1>Notora terms of use</h1>
<p class="muted">Last updated: 4 December 2026.</p>
<h2>The software</h2>
<p>Notora is free, open-source software. Its source code is in the <a href="{REPO_NOTORA}" rel="noopener">GitHub repository</a>, and you may use, copy and modify it under the <a href="{REPO_NOTORA}/blob/main/LICENSE" rel="noopener">MIT licence</a>.</p>
<h2>No warranty</h2>
<p>Notora is provided &ldquo;as is&rdquo;, without warranty of any kind. The author is not liable for any loss or damage arising from its use, including loss of notes or other data. Keep backups of your vault, and check the sync result before deleting anything you cannot recreate.</p>
<h2>Your content</h2>
<p>Your notes belong to you. Notora does not claim any rights to them and does not receive them. If you use Google Drive sync, your files are stored in your own Google Drive under Google's terms.</p>
<h2>Third-party services</h2>
<p>Google Drive sync uses your Google account and is subject to Google's terms. Updates are downloaded from GitHub. See the <a href="/notora/privacy/">privacy policy</a> for details.</p>
<h2>Changes</h2>
<p>These terms may change. The current version is always on this page, with its date at the top.</p>
<h2>Contact</h2>
<p>Questions: open an issue in the <a href="{ISSUES_NOTORA}" rel="noopener">Notora repository</a>.</p>
</div>"""

TERMS["ru"] = f"""<div class="doc">
<h1>Условия использования Notora</h1>
<p class="muted">Обновлено: 4 декабря 2026.</p>
<div class="notice">Это перевод. Обязательной считается <a href="/notora/terms/" hreflang="en">английская версия</a>; при расхождениях действует она.</div>
<h2>Программа</h2>
<p>Notora это бесплатная программа с открытым исходным кодом. Исходный код находится в <a href="{REPO_NOTORA}" rel="noopener">репозитории на GitHub</a>; вы можете использовать, копировать и изменять программу на условиях <a href="{REPO_NOTORA}/blob/main/LICENSE" rel="noopener">лицензии MIT</a>.</p>
<h2>Без гарантий</h2>
<p>Notora предоставляется «как есть», без каких-либо гарантий. Автор не отвечает за потери и ущерб, возникшие при использовании программы, включая потерю заметок и других данных. Делайте резервные копии хранилища и проверяйте результат синхронизации, прежде чем удалять то, что нельзя восстановить.</p>
<h2>Ваше содержимое</h2>
<p>Ваши заметки принадлежат вам. Notora не претендует на права на них и не получает их. Если вы используете синхронизацию с Google Диском, ваши файлы хранятся на вашем собственном Google Диске по условиям Google.</p>
<h2>Сторонние сервисы</h2>
<p>Синхронизация с Google Диском использует ваш аккаунт Google и подчиняется условиям Google. Обновления скачиваются с GitHub. Подробности в <a href="/ru/notora/privacy/">политике конфиденциальности</a>.</p>
<h2>Изменения</h2>
<p>Эти условия могут меняться. Актуальная версия всегда на этой странице, с датой вверху.</p>
<h2>Контакты</h2>
<p>Вопросы: откройте обращение в <a href="{ISSUES_NOTORA}" rel="noopener">репозитории Notora</a>.</p>
</div>"""

TERMS["uk"] = f"""<div class="doc">
<h1>Умови використання Notora</h1>
<p class="muted">Оновлено: 4 грудня 2026.</p>
<div class="notice">Це переклад. Обов’язковою вважається <a href="/notora/terms/" hreflang="en">англійська версія</a>; у разі розбіжностей діє вона.</div>
<h2>Програма</h2>
<p>Notora це безкоштовна програма з відкритим вихідним кодом. Вихідний код міститься в <a href="{REPO_NOTORA}" rel="noopener">репозиторії на GitHub</a>; ви можете використовувати, копіювати й змінювати програму на умовах <a href="{REPO_NOTORA}/blob/main/LICENSE" rel="noopener">ліцензії MIT</a>.</p>
<h2>Без гарантій</h2>
<p>Notora надається «як є», без жодних гарантій. Автор не відповідає за втрати й шкоду, що виникли під час використання програми, зокрема втрату нотаток та інших даних. Робіть резервні копії сховища та перевіряйте результат синхронізації, перш ніж видаляти те, що не можна відновити.</p>
<h2>Ваш вміст</h2>
<p>Ваші нотатки належать вам. Notora не претендує на права на них і не отримує їх. Якщо ви користуєтеся синхронізацією з Google Диском, ваші файли зберігаються на вашому власному Google Диску за умовами Google.</p>
<h2>Сторонні сервіси</h2>
<p>Синхронізація з Google Диском використовує ваш акаунт Google і підпорядковується умовам Google. Оновлення завантажуються з GitHub. Подробиці в <a href="/uk/notora/privacy/">політиці конфіденційності</a>.</p>
<h2>Зміни</h2>
<p>Ці умови можуть змінюватися. Актуальна версія завжди на цій сторінці, з датою вгорі.</p>
<h2>Контакти</h2>
<p>Запитання: відкрийте звернення в <a href="{ISSUES_NOTORA}" rel="noopener">репозиторії Notora</a>.</p>
</div>"""
